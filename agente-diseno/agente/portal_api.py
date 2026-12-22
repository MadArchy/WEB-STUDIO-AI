"""Atiende las rutas de la vitrina cuando se abre desde el servidor del agente.

La vitrina llama a /api/sesion, /api/proponer y /api/config en el mismo origen.
Este módulo usa las mismas funciones del estudio para que esas funciones
respondan también en el puerto del agente.
"""
from __future__ import annotations

import json
import sys
from typing import Any, Dict, Tuple

from .rutas import BACKEND

if str(BACKEND) not in sys.path:
    sys.path.insert(0, str(BACKEND))

MAX_SESION = 2_000_000
MAX_CONFIG = 4_096
RUTAS_GET = {"/api/sesion", "/api/config"}
RUTAS_POST = {
    "/api/config",
    "/api/config/clear",
    "/api/config/detect",
    "/api/proponer",
    "/api/sesion/crear",
}


def _json(cuerpo: bytes, limite: int) -> Dict[str, Any]:
    if not cuerpo or len(cuerpo) > limite:
        raise ValueError("La solicitud no es válida.")
    try:
        datos = json.loads(cuerpo.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        raise ValueError("Envía la solicitud en JSON.")
    if not isinstance(datos, dict):
        raise ValueError("La solicitud no es válida.")
    return datos


def get(ruta: str) -> Tuple[int, Dict[str, Any]] | None:
    if ruta == "/api/sesion":
        from session_pages import list_pages

        return 200, list_pages()
    if ruta == "/api/config":
        from portal_config import status

        return 200, status()
    return None


def post(ruta: str, tipo: str, cuerpo: bytes) -> Tuple[int, Dict[str, Any]] | None:
    if ruta not in RUTAS_POST:
        return None
    try:
        if ruta == "/api/sesion/crear":
            from pathsafe import PathRejected
            from serve_portal import _parse_multipart
            from session_pages import create_page

            if len(cuerpo) > MAX_SESION:
                raise ValueError("La solicitud es demasiado grande.")
            try:
                campos, logo, contenido = _parse_multipart(tipo, cuerpo)
                entrada = create_page(
                    campos.get("template", ""),
                    campos.get("brand", ""),
                    campos.get("idea", ""),
                    logo,
                    contenido,
                )
            except PathRejected as exc:
                raise ValueError(str(exc))
            return 201, entrada

        if ruta == "/api/config/clear":
            from portal_config import clear

            return 200, clear()

        datos = _json(cuerpo, MAX_CONFIG if ruta.startswith("/api/config") else 8_192)
        if ruta == "/api/config":
            from portal_config import save

            return 200, save(
                str(datos.get("api_key") or datos.get("key") or ""),
                str(datos.get("provider") or ""),
                str(datos.get("provider_id") or ""),
            )
        if ruta == "/api/config/detect":
            from portal_config import detect_provider

            clave = str(datos.get("api_key") or datos.get("key") or "").strip()
            if not clave:
                raise ValueError("Pega una clave de API.")
            return 200, detect_provider(clave)
        if ruta == "/api/proponer":
            from vitrina_picker import propose_pages

            resultado = propose_pages(
                str(datos.get("idea") or ""),
                str(datos.get("audience") or ""),
                str(datos.get("tone") or ""),
                str(datos.get("lang") or "es"),
            )
            return (200 if resultado.get("ok") else 400), resultado
    except ValueError as exc:
        return 400, {"ok": False, "error": str(exc)}
    except Exception:
        return 500, {"ok": False, "error": "No se pudo completar la solicitud de la vitrina."}
    return None
