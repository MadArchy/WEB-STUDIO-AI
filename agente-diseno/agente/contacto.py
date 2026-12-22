"""Guarda localmente los mensajes enviados desde los formularios de las páginas."""
from __future__ import annotations

import re
from datetime import datetime, timezone
from typing import Any, Dict, List

from .almacen import escribir_json, leer_json
from .rutas import AGENTE

ARCHIVO = AGENTE / "mensajes" / "contacto.json"
CORREO = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def listar() -> List[Dict[str, Any]]:
    datos = leer_json(ARCHIVO, [])
    return datos if isinstance(datos, list) else []


def guardar(datos: Dict[str, Any]) -> Dict[str, Any]:
    pagina = re.sub(r"[^A-Za-z0-9-]", "", str(datos.get("pagina", "")))[:80]
    nombre = " ".join(str(datos.get("nombre", "")).split())[:120]
    correo = str(datos.get("correo", "")).strip()[:160]
    mensaje = str(datos.get("mensaje", "")).strip()[:2000]
    if not CORREO.fullmatch(correo):
        return {"ok": False, "error": "Escribe un correo válido."}
    if not mensaje:
        return {"ok": False, "error": "Escribe un mensaje."}
    mensajes = listar()
    mensajes.insert(0, {
        "pagina": pagina,
        "nombre": nombre,
        "correo": correo,
        "mensaje": mensaje,
        "fecha": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    })
    escribir_json(ARCHIVO, mensajes[:2000])
    return {"ok": True, "total": len(mensajes)}
