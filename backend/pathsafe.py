"""Validación centralizada de slugs y rutas del estudio.

Rechaza identificadores que puedan salir de generated_projects o thumbnails.
No abre archivos ajenos al directorio autorizado: solo resuelve y compara.
"""

from __future__ import annotations

import os
import re
from typing import Iterable

_SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
_MAX_SLUG = 48
_UNSAFE_CHARS = re.compile(r"[\\/\x00:\*\?\"<>\|]")

_RESERVED = {
    "CON",
    "PRN",
    "AUX",
    "NUL",
    *(f"COM{i}" for i in range(1, 10)),
    *(f"LPT{i}" for i in range(1, 10)),
}


class PathRejected(ValueError):
    """La ruta o el identificador no pueden usarse."""


def validate_slug(slug: str) -> str:
    if not isinstance(slug, str):
        raise PathRejected("El identificador del proyecto no es válido")
    candidate = slug.strip()
    if not candidate or len(candidate) > _MAX_SLUG or not _SLUG.fullmatch(candidate):
        raise PathRejected("El identificador del proyecto no es válido")
    if candidate.upper() in _RESERVED:
        raise PathRejected("El identificador usa un nombre reservado de Windows")
    return candidate


def _is_inside(root_real: str, candidate: str) -> bool:
    try:
        root_norm = os.path.normcase(os.path.realpath(root_real))
        cand_norm = os.path.normcase(os.path.realpath(candidate))
        return os.path.commonpath([root_norm, cand_norm]) == root_norm
    except (ValueError, OSError):
        return False


def _reject_segment(part: str) -> None:
    if not isinstance(part, str) or part in ("", ".", ".."):
        raise PathRejected("Segmento de ruta rechazado")
    if os.path.isabs(part) or _UNSAFE_CHARS.search(part):
        raise PathRejected("Ruta absoluta o separador rechazado")
    stem = part.split(".", 1)[0].upper()
    if stem in _RESERVED or part.upper() in _RESERVED:
        raise PathRejected("Nombre reservado de Windows")


def safe_join(root: str, *parts: str) -> str:
    """Resuelve root/parts y exige que el resultado canónico siga dentro de root."""
    if not parts:
        raise PathRejected("Ruta vacía")
    root_real = os.path.realpath(root)
    if not os.path.isdir(root_real):
        raise PathRejected("El directorio autorizado no existe")

    current = root_real
    for part in parts:
        _reject_segment(part)
        nxt = os.path.join(current, part)
        if os.path.islink(nxt):
            target = os.path.realpath(nxt)
            if not _is_inside(root_real, target):
                raise PathRejected("El enlace sale del directorio autorizado")
            current = target
            continue
        current = nxt

    final = os.path.realpath(current)
    if not _is_inside(root_real, final):
        raise PathRejected("La ruta sale del directorio autorizado")
    return final


def project_file(slug: str, *parts: str) -> str:
    from db import GENERATED_DIR

    return safe_join(GENERATED_DIR, validate_slug(slug), *parts)


def project_dir(slug: str, *, create: bool = False) -> str:
    from db import GENERATED_DIR

    slug = validate_slug(slug)
    if create:
        return ensure_dir(GENERATED_DIR, slug)
    return safe_join(GENERATED_DIR, slug)


def ensure_dir(root: str, *parts: str) -> str:
    path = safe_join(root, *parts) if parts else os.path.realpath(root)
    if parts and not _is_inside(os.path.realpath(root), path):
        raise PathRejected("La ruta sale del directorio autorizado")
    os.makedirs(path, exist_ok=True)
    if os.path.islink(path) and not _is_inside(os.path.realpath(root), os.path.realpath(path)):
        raise PathRejected("El enlace sale del directorio autorizado")
    return path


def contained_files(directory: str) -> Iterable[tuple[str, str]]:
    """Archivos reales bajo directory, sin seguir enlaces que escapen."""
    root_real = os.path.realpath(directory)
    for current, dirs, files in os.walk(root_real, followlinks=False):
        kept = []
        for name in dirs:
            full = os.path.join(current, name)
            if os.path.islink(full) and not _is_inside(root_real, os.path.realpath(full)):
                continue
            kept.append(name)
        dirs[:] = kept
        for name in files:
            full = os.path.join(current, name)
            if os.path.islink(full) and not _is_inside(root_real, os.path.realpath(full)):
                continue
            real = os.path.realpath(full)
            if not _is_inside(root_real, real) or not os.path.isfile(real):
                continue
            rel = os.path.relpath(real, root_real).replace("\\", "/")
            if rel.startswith("../") or rel == "..":
                continue
            yield rel, real
