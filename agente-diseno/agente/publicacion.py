"""Publica en la vitrina una página creada por el agente, después de la aprobación del usuario."""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict

from PIL import Image

from .almacen import escribir_json, escribir_texto, leer_json
from .revision import navegador
from .rutas import PAGINAS, PROYECTOS, VITRINA

CATEGORIAS = {
    "mesa": ("Mesa", "Food"),
    "moda": ("Moda", "Fashion"),
    "tecnologia": ("Tecnología", "Technology"),
    "arquitectura": ("Arquitectura", "Architecture"),
    "bienestar": ("Cuidado", "Wellness"),
    "viajes": ("Viaje", "Travel"),
    "creativo": ("Estudio", "Studio"),
    "educacion": ("Educación", "Education"),
    "general": ("Estudio", "Studio"),
}


def _slug_vitrina(nombre: str) -> str:
    limpio = re.sub(r"[^a-z0-9-]+", "-", nombre.lower()).strip("-")
    return f"prod-{limpio}"


def _ola_actual(catalogo: str) -> str:
    numeros = [int(n) for n in re.findall(r'wave:\s*"Ola (\d+)"', catalogo)]
    return f"Ola {max(numeros) if numeros else 1}"


def _js(texto: str) -> str:
    return json.dumps(str(texto), ensure_ascii=False)


def _poster(origen: Path, destino: Path) -> bool:
    existente = origen / "assets" / "hero-poster.jpg"
    exe = navegador()
    if exe:
        with tempfile.TemporaryDirectory(prefix="poster-") as temporal:
            captura = Path(temporal) / "captura.png"
            perfil = Path(temporal) / "perfil"
            comando = [
                str(exe), "--headless=new", "--disable-gpu", "--no-first-run", "--hide-scrollbars",
                f"--user-data-dir={perfil}", "--window-size=1440,900", "--virtual-time-budget=4000",
                f"--screenshot={captura}", (origen / "index.html").resolve().as_uri(),
            ]
            try:
                subprocess.run(comando, capture_output=True, timeout=60, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
            except (subprocess.TimeoutExpired, OSError):
                pass
            if captura.is_file():
                with Image.open(captura) as imagen:
                    imagen = imagen.convert("RGB")
                    imagen = imagen.resize((1280, round(imagen.height * 1280 / imagen.width)), Image.LANCZOS)
                    imagen = imagen.crop((0, 0, 1280, min(720, imagen.height)))
                    destino.parent.mkdir(parents=True, exist_ok=True)
                    imagen.save(destino, "JPEG", quality=86)
                return True
    if existente.is_file():
        destino.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(existente, destino)
        return True
    return False


def publicar(slug: str, aprobado: bool) -> Dict[str, Any]:
    if not aprobado:
        return {"ok": False, "error": "La publicación necesita tu aprobación."}
    if not re.fullmatch(r"[a-z0-9-]+", slug or ""):
        return {"ok": False, "error": "Nombre de página no válido."}
    origen = PAGINAS / slug
    if not (origen / "index.html").is_file():
        return {"ok": False, "error": "No encuentro esa página del agente."}
    meta = leer_json(origen / "project.json", {})
    destino_slug = meta.get("vitrina_slug") or _slug_vitrina(slug)
    destino = PROYECTOS / destino_slug
    catalogo = VITRINA.read_text(encoding="utf-8")
    if meta.get("publicada") and f'slug: "{destino_slug}"' in catalogo:
        return {
            "ok": True,
            "ya_existia": True,
            "slug": destino_slug,
            "url": f"/vitrina/{destino_slug}/index.html",
            "mensaje": "Esta página ya está en la vitrina.",
        }
    if not meta.get("vitrina_slug"):
        base = destino_slug
        contador = 2
        while destino.exists() or f'slug: "{destino_slug}"' in catalogo or (PROYECTOS / "prompts" / f"{destino_slug}.md").exists():
            destino_slug = f"{base}-{contador}"
            destino = PROYECTOS / destino_slug
            contador += 1
    elif destino.exists():
        return {"ok": False, "error": f"Ya existe una carpeta {destino_slug} en la vitrina."}

    nombre = str(meta.get("name") or slug.replace("-", " ").title())
    propuesta = leer_json(PAGINAS.parent / "propuestas" / f"{meta.get('propuesta', '')}.json", {}) if meta.get("propuesta") else {}
    descripcion = str(propuesta.get("descripcion") or meta.get("idea") or f"Página de {nombre} creada por el agente de diseño.")
    descripcion = re.sub(r"\s+", " ", descripcion).strip()
    if len(descripcion) > 150:
        descripcion = descripcion[:147].rsplit(" ", 1)[0] + "..."
    categoria, categoria_en = CATEGORIAS.get(str(propuesta.get("tema") or "general"), CATEGORIAS["general"])
    ola = _ola_actual(catalogo)

    shutil.copytree(
        origen,
        destino,
        ignore=shutil.ignore_patterns("__pycache__", "_revision.html", "_revision_marco.html", "revision.json", "versiones"),
        dirs_exist_ok=False,
    )
    if not _poster(origen, destino / "assets" / "hero-poster.jpg"):
        shutil.rmtree(destino)
        return {"ok": False, "error": "No pude crear la imagen de portada para la tarjeta de la vitrina."}

    escribir_json(destino / "project.json", {
        "slug": destino_slug,
        "name": nombre,
        "project_type": "agente_diseno",
        "industry": categoria,
        "brand": str(meta.get("brand") or nombre),
        "source_prompt_id": destino_slug,
        "engine_used": "agente_diseno",
        "preview_url": f"/{destino_slug}/index.html",
        "origen_agente": slug,
    })

    prompt_origen = origen / "PROMPT.md"
    prompt = prompt_origen.read_text(encoding="utf-8") if prompt_origen.is_file() else (
        f"# {nombre}\n\nPágina local creada por el agente de diseño.\n\n{descripcion}\n"
    )
    (PROYECTOS / "prompts").mkdir(parents=True, exist_ok=True)
    escribir_texto(PROYECTOS / "prompts" / f"{destino_slug}.md", prompt)

    entrada = (
        f'      {{ slug: {_js(destino_slug)}, name: {_js(nombre)}, wave: {_js(ola)}, '
        f'cat: {_js(categoria)}, desc: {_js(descripcion)} }},\n'
    )
    primera = re.search(r'^\s*\{\s*slug:\s*"', catalogo, re.MULTILINE)
    if not primera:
        shutil.rmtree(destino)
        return {"ok": False, "error": "No encontré la lista de páginas del catálogo."}
    catalogo = catalogo[:primera.start()] + entrada + catalogo[primera.start():]
    traduccion = f'      {_js(destino_slug)}: {{ cat: {_js(categoria_en)}, desc: {_js(descripcion)} }},\n'
    marca_en = re.search(r"const ITEM_EN = \{\n", catalogo)
    if marca_en:
        catalogo = catalogo[:marca_en.end()] + traduccion + catalogo[marca_en.end():]
    escribir_texto(VITRINA, catalogo)

    meta["vitrina_slug"] = destino_slug
    meta["publicada"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
    escribir_json(origen / "project.json", meta)
    return {
        "ok": True,
        "slug": destino_slug,
        "ola": ola,
        "url": f"/vitrina/{destino_slug}/index.html",
        "mensaje": f"«{nombre}» se publicó en la vitrina dentro de {ola}.",
    }
