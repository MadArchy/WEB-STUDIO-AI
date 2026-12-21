import base64
import datetime
import os
import re
from typing import Any, Dict, List, Optional

import httpx

from ai_editor import _save_new_version, ensure_initial_version, list_project_versions
from db import GENERATED_DIR, get_conn, init_db

DEFAULT_PROVIDERS = [
    {
        "provider_id": "gemini",
        "display_name": "Google Gemini API",
        "supports_code": 1,
        "supports_images": 1,
        "base_url": "https://generativelanguage.googleapis.com/v1beta",
        "code_model": "gemini-2.5-pro",
        "image_model": "imagen-3.0-generate-002",
        "code_models": ["gemini-2.5-pro", "gemini-2.5-flash", "gemini-2.0-flash"],
        "image_models": ["imagen-3.0-generate-002", "gemini-2.5-flash-image"],
    },
    {
        "provider_id": "claude",
        "display_name": "Anthropic Claude API",
        "supports_code": 1,
        "supports_images": 0,
        "base_url": "https://api.anthropic.com/v1",
        "code_model": "claude-sonnet-4-20250514",
        "image_model": "",
        "code_models": ["claude-sonnet-4-20250514", "claude-3-7-sonnet-latest", "claude-3-5-haiku-latest"],
        "image_models": [],
    },
    {
        "provider_id": "openai",
        "display_name": "OpenAI API",
        "supports_code": 1,
        "supports_images": 1,
        "base_url": "https://api.openai.com/v1",
        "code_model": "gpt-4.1",
        "image_model": "gpt-image-1",
        "code_models": ["gpt-4.1", "gpt-4o", "gpt-4.1-mini"],
        "image_models": ["gpt-image-1", "dall-e-3"],
    },
    {
        "provider_id": "openrouter",
        "display_name": "OpenRouter (Multi-Modelo)",
        "supports_code": 1,
        "supports_images": 0,
        "base_url": "https://openrouter.ai/api/v1",
        "code_model": "anthropic/claude-sonnet-4",
        "image_model": "",
        "code_models": [
            "anthropic/claude-sonnet-4",
            "google/gemini-2.5-pro",
            "openai/gpt-4.1",
            "qwen/qwen-2.5-coder-32b-instruct",
            "deepseek/deepseek-chat-v3-0324",
        ],
        "image_models": [],
    },
    {
        "provider_id": "deepseek",
        "display_name": "DeepSeek API",
        "supports_code": 1,
        "supports_images": 0,
        "base_url": "https://api.deepseek.com",
        "code_model": "deepseek-chat",
        "image_model": "",
        "code_models": ["deepseek-chat", "deepseek-reasoner"],
        "image_models": [],
    },
]

_META_MAP = {p["provider_id"]: p for p in DEFAULT_PROVIDERS}


def _now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def _mask_key(key: str) -> str:
    k = (key or "").strip()
    if not k:
        return ""
    if len(k) <= 8:
        return "*" * len(k)
    return f"{k[:4]}...{k[-4:]}"


def seed_default_providers() -> None:
    init_db()
    conn = get_conn()
    now = _now()
    for p in DEFAULT_PROVIDERS:
        conn.execute(
            """
            INSERT OR IGNORE INTO ai_provider_configs (
                provider_id, display_name, supports_code, supports_images,
                base_url, code_model, image_model, api_key, enabled, updated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, '', 0, ?)
            """,
            (
                p["provider_id"],
                p["display_name"],
                p["supports_code"],
                p["supports_images"],
                p["base_url"],
                p["code_model"],
                p["image_model"],
                now,
            ),
        )
    conn.commit()
    conn.close()


def list_providers() -> List[Dict[str, Any]]:
    seed_default_providers()
    conn = get_conn()
    rows = conn.execute("SELECT * FROM ai_provider_configs ORDER BY provider_id ASC").fetchall()
    conn.close()
    out = []
    for r in rows:
        meta = _META_MAP.get(r["provider_id"], {})
        stored_key = (r["api_key"] or "").strip()
        portal_key = ""
        if not stored_key:
            try:
                from portal_config import portal_key_for_provider

                portal_key = portal_key_for_provider(r["provider_id"])
            except Exception:
                portal_key = ""
        has_key = bool(stored_key or portal_key)
        out.append(
            {
                "provider_id": r["provider_id"],
                "display_name": r["display_name"],
                "supports_code": bool(r["supports_code"]),
                "supports_images": bool(r["supports_images"]),
                "base_url": r["base_url"],
                "code_model": r["code_model"],
                "image_model": r["image_model"],
                "has_key": has_key,
                "masked_key": _mask_key(stored_key or portal_key),
                "enabled": (bool(r["enabled"]) or bool(portal_key)) and has_key,
                "code_models": meta.get("code_models", [r["code_model"]]),
                "image_models": meta.get("image_models", [r["image_model"]] if r["image_model"] else []),
                "updated_at": r["updated_at"],
            }
        )
    return out


def save_provider_config(
    provider_id: str,
    *,
    api_key: Optional[str] = None,
    clear_key: bool = False,
    code_model: Optional[str] = None,
    image_model: Optional[str] = None,
    base_url: Optional[str] = None,
    enabled: Optional[bool] = None,
) -> Dict[str, Any]:
    seed_default_providers()
    conn = get_conn()
    row = conn.execute("SELECT * FROM ai_provider_configs WHERE provider_id = ?", (provider_id,)).fetchone()
    if not row:
        conn.close()
        raise ValueError(f"Unknown provider: {provider_id}")

    new_key = "" if clear_key else (api_key.strip() if api_key is not None and api_key.strip() else row["api_key"])
    new_code_model = (code_model or row["code_model"]).strip()
    new_img_model = (image_model if image_model is not None else row["image_model"]).strip()
    new_base = (base_url or row["base_url"]).strip().rstrip("/")
    new_enabled = int(enabled) if enabled is not None else (1 if new_key else 0)
    if not new_key:
        new_enabled = 0

    conn.execute(
        """
        UPDATE ai_provider_configs
        SET api_key = ?, code_model = ?, image_model = ?, base_url = ?, enabled = ?, updated_at = ?
        WHERE provider_id = ?
        """,
        (new_key, new_code_model, new_img_model, new_base, new_enabled, _now(), provider_id),
    )
    conn.commit()
    conn.close()
    return next(p for p in list_providers() if p["provider_id"] == provider_id)


def _get_provider_raw(provider_id: str) -> Dict[str, Any]:
    seed_default_providers()
    conn = get_conn()
    row = conn.execute("SELECT * FROM ai_provider_configs WHERE provider_id = ?", (provider_id,)).fetchone()
    conn.close()
    if not row:
        raise ValueError(f"Unknown provider: {provider_id}")
    cfg = dict(row)
    if not str(cfg.get("api_key") or "").strip():
        try:
            from portal_config import portal_key_for_provider

            fallback = portal_key_for_provider(provider_id)
        except Exception:
            fallback = ""
        if fallback:
            cfg["api_key"] = fallback
            cfg["enabled"] = 1
    return cfg


def test_provider_connection(provider_id: str) -> Dict[str, Any]:
    cfg = _get_provider_raw(provider_id)
    key = (cfg["api_key"] or "").strip()
    if not key:
        return {"ok": False, "provider_id": provider_id, "message": "No hay API Key configurada para este proveedor."}

    try:
        with httpx.Client(timeout=12.0) as client:
            if provider_id == "gemini":
                r = client.get(f"{cfg['base_url']}/models", params={"key": key})
            elif provider_id == "claude":
                r = client.get(
                    f"{cfg['base_url']}/models",
                    headers={"x-api-key": key, "anthropic-version": "2023-06-01"},
                )
            else:
                # OpenAI & OpenRouter share /models with Bearer auth
                r = client.get(
                    f"{cfg['base_url']}/models",
                    headers={"Authorization": f"Bearer {key}"},
                )
            if r.status_code == 200:
                return {"ok": True, "provider_id": provider_id, "status_code": 200, "message": f"Conexión verificada correctamente con {cfg['display_name']}."}
            return {"ok": False, "provider_id": provider_id, "status_code": r.status_code, "message": f"El proveedor respondió HTTP {r.status_code}: {r.text[:160]}"}
    except Exception as exc:
        return {"ok": False, "provider_id": provider_id, "message": f"Error de red: {str(exc)[:180]}"}


def enhance_project_with_external_ai(
    slug: str,
    provider_id: str,
    instruction: str,
    model_override: Optional[str] = None,
) -> Dict[str, Any]:
    cfg = _get_provider_raw(provider_id)
    key = (cfg["api_key"] or "").strip()
    if not key:
        raise ValueError(f"Configura primero tu API Key de {cfg['display_name']} en la pestaña APIs IA.")

    index_path = os.path.join(GENERATED_DIR, slug, "index.html")
    if not os.path.exists(index_path):
        raise ValueError(f"Project not found: {slug}")

    current_html = open(index_path, "r", encoding="utf-8").read()
    ensure_initial_version(slug, current_html)
    model = (model_override or cfg["code_model"]).strip()

    sys_prompt = (
        "You are an award-winning creative director and senior frontend engineer. "
        "Enhance the provided standalone HTML5/CSS/JS website according to the user's instruction. "
        "Keep all existing local `assets/...` paths intact, do NOT add external unlicensed image URLs, "
        "and return ONLY the complete valid HTML document starting with <!DOCTYPE html> and ending with </html> without markdown fences."
    )
    user_prompt = f"INSTRUCTION: {instruction}\n\nCURRENT HTML:\n{current_html}"

    with httpx.Client(timeout=120.0) as client:
        if provider_id == "gemini":
            r = client.post(
                f"{cfg['base_url']}/models/{model}:generateContent",
                params={"key": key},
                json={
                    "system_instruction": {"parts": [{"text": sys_prompt}]},
                    "contents": [{"role": "user", "parts": [{"text": user_prompt}]}],
                    "generationConfig": {"temperature": 0.35, "maxOutputTokens": 8192},
                },
            )
            if r.status_code != 200:
                raise RuntimeError(f"Gemini HTTP {r.status_code}: {r.text[:220]}")
            text = r.json()["candidates"][0]["content"]["parts"][0]["text"]
        elif provider_id == "claude":
            r = client.post(
                f"{cfg['base_url']}/messages",
                headers={
                    "x-api-key": key,
                    "anthropic-version": "2023-06-01",
                    "content-type": "application/json",
                },
                json={
                    "model": model,
                    "max_tokens": 8192,
                    "system": sys_prompt,
                    "messages": [{"role": "user", "content": user_prompt}],
                },
            )
            if r.status_code != 200:
                raise RuntimeError(f"Claude HTTP {r.status_code}: {r.text[:220]}")
            text = r.json()["content"][0]["text"]
        else:
            r = client.post(
                f"{cfg['base_url']}/chat/completions",
                headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
                json={
                    "model": model,
                    "temperature": 0.35,
                    "messages": [
                        {"role": "system", "content": sys_prompt},
                        {"role": "user", "content": user_prompt},
                    ],
                },
            )
            if r.status_code != 200:
                raise RuntimeError(f"{cfg['display_name']} HTTP {r.status_code}: {r.text[:220]}")
            text = r.json()["choices"][0]["message"]["content"]

    cleaned = re.sub(r"^```html?\s*", "", text.strip(), flags=re.I)
    cleaned = re.sub(r"\s*```$", "", cleaned)
    if "</html>" not in cleaned.lower() or len(cleaned) < 400:
        raise RuntimeError("La respuesta del proveedor externo no devolvió un documento HTML completo válido.")

    engine_tag = f"external:{provider_id}:{model}"
    saved = _save_new_version(slug, cleaned, f"[{provider_id}/{model}] {instruction}", engine_tag)
    return {
        **saved,
        "html": cleaned,
        "versions": list_project_versions(slug),
    }


def generate_image_with_external_ai(
    slug: str,
    provider_id: str,
    prompt: str,
    filename: str = "ai-generated.png",
) -> Dict[str, Any]:
    cfg = _get_provider_raw(provider_id)
    key = (cfg["api_key"] or "").strip()
    if not key:
        raise ValueError(f"Configura primero tu API Key de {cfg['display_name']} en la pestaña APIs IA.")
    if not cfg["supports_images"]:
        raise ValueError(f"{cfg['display_name']} no soporta generación directa de imágenes.")

    safe_name = re.sub(r"[^a-zA-Z0-9._-]+", "-", filename).strip("-") or "ai-generated.png"
    if not safe_name.lower().endswith((".png", ".jpg", ".jpeg", ".webp")):
        safe_name += ".png"

    assets_dir = os.path.join(GENERATED_DIR, slug, "assets")
    os.makedirs(assets_dir, exist_ok=True)
    out_path = os.path.join(assets_dir, safe_name)

    with httpx.Client(timeout=90.0) as client:
        if provider_id == "openai":
            r = client.post(
                f"{cfg['base_url']}/images/generations",
                headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
                json={
                    "model": cfg["image_model"] or "gpt-image-1",
                    "prompt": prompt,
                    "size": "1536x1024",
                    "response_format": "b64_json",
                },
            )
            if r.status_code != 200:
                raise RuntimeError(f"OpenAI Images HTTP {r.status_code}: {r.text[:220]}")
            b64 = r.json()["data"][0]["b64_json"]
            img_bytes = base64.b64decode(b64)
        elif provider_id == "gemini":
            r = client.post(
                f"{cfg['base_url']}/models/{cfg['image_model'] or 'imagen-3.0-generate-002'}:predict",
                params={"key": key},
                json={
                    "instances": [{"prompt": prompt}],
                    "parameters": {"sampleCount": 1, "aspectRatio": "16:9"},
                },
            )
            if r.status_code != 200:
                raise RuntimeError(f"Gemini Imagen HTTP {r.status_code}: {r.text[:220]}")
            b64 = r.json()["predictions"][0]["bytesBase64Encoded"]
            img_bytes = base64.b64decode(b64)
        else:
            raise ValueError(f"Generación de imagen no implementada para {provider_id}")

    with open(out_path, "wb") as f:
        f.write(img_bytes)

    return {
        "ok": True,
        "slug": slug,
        "provider_id": provider_id,
        "filename": safe_name,
        "relative_asset_path": f"assets/{safe_name}",
        "preview_url": f"/previews/{slug}/assets/{safe_name}",
        "bytes": len(img_bytes),
    }
