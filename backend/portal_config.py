"""Clave de API local del portal.

El archivo vive en backend/data, fuera de generated_projects.
Las respuestas HTTP nunca incluyen la clave completa.
"""

from __future__ import annotations

import json
import os
import tempfile
from typing import Any, Dict, List, Optional, Tuple

from db import DATA_DIR

CONFIG_PATH = os.path.join(DATA_DIR, "portal_api.json")
MAX_KEY = 512
MAX_PROVIDER = 80

PROVIDERS: Tuple[Dict[str, str], ...] = (
    {"id": "openai", "name": "OpenAI"},
    {"id": "gemini", "name": "Google Gemini"},
    {"id": "claude", "name": "Anthropic Claude"},
    {"id": "deepseek", "name": "DeepSeek"},
    {"id": "openrouter", "name": "OpenRouter"},
    {"id": "groq", "name": "Groq"},
    {"id": "xai", "name": "xAI"},
    {"id": "mistral", "name": "Mistral"},
    {"id": "huggingface", "name": "Hugging Face"},
    {"id": "replicate", "name": "Replicate"},
    {"id": "generic", "name": "Otra IA"},
)

_PROVIDER_NAMES = {item["id"]: item["name"] for item in PROVIDERS}

_PROVIDER_ALIASES = (
    ("openai", ("openai", "gpt", "chatgpt")),
    ("gemini", ("gemini", "google")),
    ("claude", ("claude", "anthropic")),
    ("openrouter", ("openrouter",)),
    ("groq", ("groq",)),
    ("xai", ("xai", "grok")),
    ("deepseek", ("deepseek",)),
    ("mistral", ("mistral",)),
    ("huggingface", ("hugging", "huggingface")),
    ("replicate", ("replicate",)),
)


def provider_name(provider_id: str) -> str:
    return _PROVIDER_NAMES.get(provider_id, "Otra IA")


def provider_id_from_label(label: str) -> str:
    text = (label or "").strip().lower()
    if not text:
        return "generic"
    if text in _PROVIDER_NAMES:
        return text
    for provider_id, aliases in _PROVIDER_ALIASES:
        if any(alias in text for alias in aliases):
            return provider_id
    return "generic"


def detect_provider(api_key: str) -> Dict[str, Any]:
    key = (api_key or "").strip()
    certain = ""
    candidates: List[str] = []
    if key.startswith("sk-ant-"):
        certain = "claude"
    elif key.startswith("sk-or-"):
        certain = "openrouter"
    elif key.startswith(("sk-proj-", "sk-svcacct-", "sk-admin-")):
        certain = "openai"
    elif key.startswith("AIza"):
        certain = "gemini"
    elif key.startswith("gsk_"):
        certain = "groq"
    elif key.startswith("xai-"):
        certain = "xai"
    elif key.startswith("hf_"):
        certain = "huggingface"
    elif key.startswith("r8_"):
        certain = "replicate"
    elif key.startswith("sk-"):
        candidates = ["deepseek", "openai", "generic"]
    else:
        candidates = [item["id"] for item in PROVIDERS]

    if certain:
        return {
            "provider_id": certain,
            "provider": provider_name(certain),
            "confidence": "certain",
            "needs_selection": False,
            "candidates": [certain],
        }
    if key.startswith("sk-"):
        return {
            "provider_id": "",
            "provider": "",
            "confidence": "ambiguous",
            "needs_selection": True,
            "candidates": candidates,
        }
    return {
        "provider_id": "",
        "provider": "",
        "confidence": "unknown",
        "needs_selection": bool(key),
        "candidates": candidates,
    }


def list_provider_choices() -> List[Dict[str, str]]:
    return [{"id": item["id"], "name": item["name"]} for item in PROVIDERS]


def _hint(key: str) -> str:
    value = (key or "").strip()
    if not value:
        return ""
    if len(value) <= 4:
        return "*" * len(value)
    return value[-4:]


def _read_raw() -> Dict[str, Any]:
    if not os.path.isfile(CONFIG_PATH):
        return {}
    try:
        with open(CONFIG_PATH, "r", encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, json.JSONDecodeError):
        return {}
    return data if isinstance(data, dict) else {}


def _saved_provider_id(data: Dict[str, Any]) -> str:
    stored = str(data.get("provider_id") or "").strip().lower()
    if stored in _PROVIDER_NAMES:
        return stored
    return provider_id_from_label(str(data.get("provider") or ""))


def status() -> Dict[str, Any]:
    data = _read_raw()
    key = str(data.get("api_key") or "").strip()
    configured = bool(key)
    provider_id = _saved_provider_id(data) if configured else ""
    provider = str(data.get("provider") or "").strip()
    if configured and not provider:
        provider = provider_name(provider_id)
    detected = detect_provider(key) if configured else {
        "confidence": "",
        "needs_selection": False,
    }
    return {
        "configured": configured,
        "hint": _hint(key) if configured else "",
        "provider": provider if configured else "",
        "provider_id": provider_id if configured else "",
        "recognized": bool(configured and detected.get("confidence") == "certain"),
        "needs_selection": False,
        "providers": list_provider_choices(),
    }


def save(api_key: str, provider: str = "", provider_id: str = "") -> Dict[str, Any]:
    key = (api_key or "").strip()
    if not key:
        raise ValueError("Pega una clave de API.")
    if len(key) > MAX_KEY:
        raise ValueError("La clave es demasiado larga.")
    if any(ch in key for ch in "\r\n\t "):
        raise ValueError("La clave no es válida.")

    detected = detect_provider(key)
    chosen = (provider_id or "").strip().lower() or provider_id_from_label(provider)
    if detected["needs_selection"]:
        if not chosen or chosen not in _PROVIDER_NAMES:
            raise ValueError("No reconocí la IA de esta clave. Elige la IA de preferencia.")
        final_id = chosen
    elif chosen and chosen in _PROVIDER_NAMES and chosen != "generic":
        final_id = chosen
    else:
        final_id = detected["provider_id"] or "generic"

    label = (provider or "").strip()[:MAX_PROVIDER]
    if not label or provider_id_from_label(label) != final_id:
        label = provider_name(final_id)

    payload = {"api_key": key, "provider": label, "provider_id": final_id}
    os.makedirs(DATA_DIR, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(prefix="portal_api_", suffix=".tmp", dir=DATA_DIR)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(payload, handle)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_path, CONFIG_PATH)
    except Exception:
        try:
            os.remove(tmp_path)
        except OSError:
            pass
        raise
    return status()


def clear() -> Dict[str, Any]:
    if os.path.isfile(CONFIG_PATH):
        os.remove(CONFIG_PATH)
    return status()


def load_saved_config() -> Optional[Dict[str, str]]:
    """Uso interno del backend local. No enviar este valor a HTTP ni a logs."""
    data = _read_raw()
    key = str(data.get("api_key") or "").strip()
    if not key:
        return None
    provider_id = _saved_provider_id(data)
    return {
        "api_key": key,
        "provider": str(data.get("provider") or provider_name(provider_id)).strip(),
        "provider_id": provider_id,
    }


def portal_key_for_provider(provider_id: str) -> str:
    saved = load_saved_config()
    if not saved:
        return ""
    mapped = saved.get("provider_id") or provider_id_from_label(saved.get("provider") or "")
    if mapped == "generic" or mapped == provider_id:
        return (saved.get("api_key") or "").strip()
    return ""
