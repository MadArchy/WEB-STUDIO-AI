"""Opiniones sobre propuestas y páginas, usadas para ajustar preferencias."""
from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Dict, List

from .almacen import escribir_json, leer_json
from .rutas import OPINIONES, PAGINAS, PROPUESTAS, preparar_carpetas


def listar() -> List[Dict[str, Any]]:
    return leer_json(OPINIONES / "opiniones.json", [])


def registrar(referencia: str, valor: str, comentario: str = "") -> Dict[str, Any]:
    preparar_carpetas()
    referencia = (referencia or "").strip()
    if valor not in ("gusta", "no gusta"):
        return {"ok": False, "error": "La opinión debe ser «gusta» o «no gusta»."}
    datos = leer_json(PROPUESTAS / f"{referencia}.json", {})
    if not datos:
        pagina = leer_json(PAGINAS / referencia / "project.json", {})
        if pagina:
            datos = leer_json(PROPUESTAS / f"{pagina.get('propuesta', '')}.json", {})
            referencia = pagina.get("propuesta") or referencia
    if not datos:
        return {"ok": False, "error": "No encuentro esa propuesta o página."}
    opiniones = listar()
    opiniones.append({
        "referencia": referencia,
        "valor": valor,
        "comentario": (comentario or "").strip()[:600],
        "tecnicas": datos.get("tecnicas", []),
        "metodologia": datos.get("metodologia", ""),
        "layout": datos.get("layout", ""),
        "paleta": datos.get("paleta", ""),
        "fecha": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    })
    escribir_json(OPINIONES / "opiniones.json", opiniones)
    from .conocimiento import aprender

    aprender()
    return {"ok": True, "total": len(opiniones)}


def preferencias() -> Dict[str, Dict[str, float]]:
    resultado: Dict[str, Dict[str, float]] = {"metodologia": {}, "layout": {}, "paleta": {}}
    for opinion in listar():
        valor = 1.0 if opinion.get("valor") == "gusta" else -1.5
        for clave in resultado:
            nombre = opinion.get(clave)
            if nombre:
                resultado[clave][nombre] = resultado[clave].get(nombre, 0.0) + valor
    return resultado
