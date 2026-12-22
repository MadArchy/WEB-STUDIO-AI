"""Empaqueta una página del agente o de la vitrina con sus archivos locales para descargarla."""
from __future__ import annotations

import io
import re
import zipfile
from typing import Optional, Tuple

from .rutas import PAGINAS, PROYECTOS

EXCLUIR = {"versiones", "__pycache__"}


def paquete(slug: str, origen: str = "agente") -> Optional[Tuple[str, bytes]]:
    if not re.fullmatch(r"[a-z0-9-]+", slug or ""):
        return None
    if origen == "vitrina":
        if slug in ("prod-introvue", "prod-pixelpop"):
            return None
        raiz = PROYECTOS
    else:
        raiz = PAGINAS
    carpeta = (raiz / slug).resolve()
    if not (carpeta / "index.html").is_file():
        return None
    memoria = io.BytesIO()
    with zipfile.ZipFile(memoria, "w", zipfile.ZIP_DEFLATED) as zip_archivo:
        for archivo in sorted(carpeta.rglob("*")):
            if not archivo.is_file():
                continue
            relativo = archivo.relative_to(carpeta)
            if relativo.parts[0] in EXCLUIR or archivo.name in ("revision.json", "_revision.html", "_revision_marco.html"):
                continue
            zip_archivo.write(archivo, f"{slug}/{relativo.as_posix()}")
        if origen == "vitrina":
            prompt = PROYECTOS / "prompts" / f"{slug}.md"
            if prompt.is_file() and not (carpeta / "PROMPT.md").is_file():
                zip_archivo.write(prompt, f"{slug}/PROMPT.md")
        zip_archivo.writestr(
            f"{slug}/LEEME.txt",
            "Código fuente de la página.\n\n"
            "- index.html: la página lista para abrir en el navegador.\n"
            "- PROMPT.md: el prompt de producción para adaptar la página con una IA.\n"
            "- assets: imágenes, videos, logo y fuentes locales.\n",
        )
    return f"{slug}.zip", memoria.getvalue()
