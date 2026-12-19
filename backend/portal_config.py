"""Clave de API local del portal.

El archivo vive en backend/data, fuera de generated_projects.
Las respuestas HTTP nunca incluyen la clave completa.
"""

from __future__ import annotations

import json
import os
import tempfile
from typing import Any, Dict, Optional

from db import DATA_DIR

CONFIG_PATH = os.path.join(DATA_DIR, "portal_api.json")
MAX_KEY = 512
MAX_PROVIDER = 80

_PROVIDER_ALIASES = (
    ("openai", ("openai", "gpt", "chatgpt")),
    ("gemini", ("gemini", "google")),
    ("claude", ("claude", "anthropic")),
    ("openrouter", ("openrouter",)),
)


def provider_id_from_label(label: str) -> str:
    text = (label or "").strip().lower()
    if not text:
        return "generic"
    for provider_id, aliases in _PROVIDER_ALIASES:
        if any(alias in text for alias in aliases):
            return provider_id
    return "generic"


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


def status() -> Dict[str, Any]:
    data = _read_raw()
    key = str(data.get("api_key") or "").strip()
    provider = str(data.get("provider") or "").strip()
    configured = bool(key)
    return {
        "configured": configured,
        "hint": _hint(key) if configured else "",
        "provider": provider if configured else "",
    }


def save(api_key: str, provider: str = "") -> Dict[str, Any]:
    key = (api_key or "").strip()
    if not key:
        raise ValueError("Pega una clave de API.")
    if len(key) > MAX_KEY:
        raise ValueError("La clave es demasiado larga.")
    if any(ch in key for ch in "\r\n\t "):
        raise ValueError("La clave no es válida.")
    label = (provider or "").strip()[:MAX_PROVIDER] or "Clave de API"
    payload = {"api_key": key, "provider": label}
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
    return {
        "api_key": key,
        "provider": str(data.get("provider") or "").strip(),
    }


def portal_key_for_provider(provider_id: str) -> str:
    saved = load_saved_config()
    if not saved:
        return ""
    mapped = provider_id_from_label(saved.get("provider") or "")
    if mapped == "generic" or mapped == provider_id:
        return (saved.get("api_key") or "").strip()
    return ""
