"""Favoritos y estilos guardados del agente."""
from __future__ import annotations

import re
from datetime import datetime, timezone
from typing import Any, Dict, List

from .almacen import escribir_json, leer_json
from .rutas import CONOCIMIENTO, PAGINAS, PROPUESTAS, PROYECTOS

ARCHIVO = CONOCIMIENTO / "favoritos.json"


def _datos() -> Dict[str, Any]:
    datos = leer_json(ARCHIVO, {})
    if not isinstance(datos, dict):
        datos = {}
    datos.setdefault("paginas", [])
    datos.setdefault("estilos", [])
    return datos


def listar() -> Dict[str, Any]:
    return _datos()


def obtener(identificador: str) -> Dict[str, Any]:
    for estilo in _datos()["estilos"]:
        if estilo.get("id") == identificador:
            return estilo
    return {}


def _ahora() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def marcar_pagina(referencia: str, quitar: bool = False) -> Dict[str, Any]:
    referencia = (referencia or "").strip()
    if not re.fullmatch(r"[A-Za-z0-9-]+", referencia):
        return {"ok": False, "error": "Referencia no válida."}
    datos = _datos()
    if quitar:
        datos["paginas"] = [p for p in datos["paginas"] if p.get("referencia") != referencia]
        escribir_json(ARCHIVO, datos)
        return {"ok": True, "favoritos": datos}
    if any(p.get("referencia") == referencia for p in datos["paginas"]):
        return {"ok": True, "favoritos": datos, "ya_existia": True}
    if (PAGINAS / referencia / "index.html").is_file():
        meta = leer_json(PAGINAS / referencia / "project.json", {})
        entrada = {"referencia": referencia, "nombre": meta.get("name") or referencia, "tipo": "agente", "url": f"/paginas/{referencia}/index.html"}
    elif (PROYECTOS / referencia / "index.html").is_file():
        entrada = {"referencia": referencia, "nombre": referencia.removeprefix("prod-").replace("-", " ").title(), "tipo": "vitrina", "url": f"/vitrina/{referencia}/index.html"}
    else:
        propuesta = leer_json(PROPUESTAS / f"{referencia}.json", {})
        if not propuesta:
            return {"ok": False, "error": "No encuentro esa página o propuesta."}
        entrada = {"referencia": referencia, "nombre": propuesta.get("marca", referencia), "tipo": "propuesta", "url": f"/propuestas/{referencia}.md"}
    entrada["fecha"] = _ahora()
    datos["paginas"].insert(0, entrada)
    escribir_json(ARCHIVO, datos)
    return {"ok": True, "favoritos": datos}


def guardar_estilo(referencia: str, nombre: str = "") -> Dict[str, Any]:
    """Guarda la composición, la paleta y las técnicas de una propuesta o página como estilo reutilizable."""
    referencia = (referencia or "").strip()
    propuesta = leer_json(PROPUESTAS / f"{referencia}.json", {}) if re.fullmatch(r"[A-Za-z0-9-]+", referencia) else {}
    if not propuesta and re.fullmatch(r"[a-z0-9-]+", referencia):
        meta = leer_json(PAGINAS / referencia / "project.json", {})
        if meta.get("propuesta"):
            propuesta = leer_json(PROPUESTAS / f"{meta['propuesta']}.json", {})
    if not propuesta:
        return {"ok": False, "error": "Guarda el estilo desde una propuesta o una página creada por el agente."}
    datos = _datos()
    nombre = (nombre or f"Estilo de {propuesta.get('marca', referencia)}").strip()[:60]
    base = re.sub(r"[^a-z0-9]+", "-", nombre.lower()).strip("-") or "estilo"
    identificador = base
    contador = 2
    while any(e.get("id") == identificador for e in datos["estilos"]):
        identificador = f"{base}-{contador}"
        contador += 1
    estilo = {
        "id": identificador,
        "nombre": nombre,
        "origen": referencia,
        "layout": propuesta.get("layout", ""),
        "layout_nombre": propuesta.get("layout_nombre", ""),
        "paleta": propuesta.get("paleta", ""),
        "paleta_nombre": propuesta.get("paleta_nombre", ""),
        "colores": propuesta.get("colores", {}),
        "metodologia": propuesta.get("metodologia", ""),
        "tecnicas": propuesta.get("tecnicas", []),
        "fecha": _ahora(),
    }
    datos["estilos"].insert(0, estilo)
    escribir_json(ARCHIVO, datos)
    return {"ok": True, "estilo": estilo, "favoritos": datos}


def quitar_estilo(identificador: str) -> Dict[str, Any]:
    datos = _datos()
    datos["estilos"] = [e for e in datos["estilos"] if e.get("id") != identificador]
    escribir_json(ARCHIVO, datos)
    return {"ok": True, "favoritos": datos}
