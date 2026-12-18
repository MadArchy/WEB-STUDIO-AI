"""Sesión local del operador.

El secreto vive solo en WEB_STUDIO_OPERATOR_TOKEN o en data/operator.token.
La cookie de sesión es un identificador aleatorio httpOnly; el secreto no
viaja en URLs, en el frontend ni en las respuestas.
"""

from __future__ import annotations

import hashlib
import hmac
import os
import secrets
import time
from typing import Optional

from db import DATA_DIR

_COOKIE = "ws_session"
_SESSIONS: dict[str, float] = {}
_TTL_SECONDS = 12 * 60 * 60


def _token_path() -> str:
    return os.path.join(DATA_DIR, "operator.token")


def operator_token() -> str:
    env = os.environ.get("WEB_STUDIO_OPERATOR_TOKEN", "").strip()
    if env:
        return env
    path = _token_path()
    os.makedirs(DATA_DIR, exist_ok=True)
    if os.path.isfile(path):
        with open(path, "r", encoding="utf-8") as handle:
            stored = handle.read().strip()
        if stored:
            return stored
    generated = secrets.token_urlsafe(32)
    flags = os.O_CREAT | os.O_EXCL | os.O_WRONLY
    descriptor = os.open(path, flags)
    try:
        os.write(descriptor, generated.encode("utf-8"))
    finally:
        os.close(descriptor)
    return generated


def token_matches(presented: object) -> bool:
    if not isinstance(presented, str) or not presented:
        return False
    expected = operator_token()
    left = hashlib.sha256(presented.encode("utf-8")).digest()
    right = hashlib.sha256(expected.encode("utf-8")).digest()
    return hmac.compare_digest(left, right)


def open_session() -> str:
    now = time.time()
    expired = [key for key, exp in _SESSIONS.items() if exp < now]
    for key in expired:
        _SESSIONS.pop(key, None)
    session_id = secrets.token_urlsafe(32)
    _SESSIONS[session_id] = now + _TTL_SECONDS
    return session_id


def session_alive(session_id: Optional[str]) -> bool:
    if not session_id:
        return False
    expires = _SESSIONS.get(session_id)
    if not expires:
        return False
    if expires < time.time():
        _SESSIONS.pop(session_id, None)
        return False
    return True


def close_session(session_id: Optional[str]) -> None:
    if session_id:
        _SESSIONS.pop(session_id, None)


def cookie_name() -> str:
    return _COOKIE
