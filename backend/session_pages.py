"""Sesión local de páginas creadas por el usuario.

Las páginas nuevas se guardan en generated_projects/sesion y no se mezclan
con el catálogo original de la vitrina.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import unicodedata
from datetime import datetime, timezone
from html import escape
from typing import Any, Dict, List, Optional

from pathsafe import PathRejected, validate_slug
from visual_engine import _find_bin

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "generated_projects")
SESSION_DIR = os.path.join(ROOT, "sesion")
MANIFEST = os.path.join(SESSION_DIR, "manifest.json")
CATALOG = os.path.join(ROOT, "index.html")

IMAGE_EXT = {".jpg", ".jpeg", ".png", ".webp", ".gif"}
VIDEO_EXT = {".mp4", ".webm"}
LOGO_EXT = {".png", ".jpg", ".jpeg", ".webp", ".svg"}
MAX_LOGO = 1_500_000
MAX_BRAND = 60
MAX_IDEA = 280


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def catalog_items() -> Dict[str, Dict[str, str]]:
    text = open(CATALOG, encoding="utf-8").read()
    found = re.findall(
        r'\{ slug: "([^"]+)", name: "([^"]+)", wave: "([^"]+)", cat: "([^"]+)", desc: "([^"]*)" \}',
        text,
    )
    return {
        slug: {"slug": slug, "name": name, "wave": wave, "cat": cat, "desc": desc}
        for slug, name, wave, cat, desc in found
    }


def _ensure_session() -> None:
    os.makedirs(SESSION_DIR, exist_ok=True)
    if not os.path.isfile(MANIFEST):
        _write_manifest([])


def _read_manifest() -> List[Dict[str, Any]]:
    _ensure_session()
    with open(MANIFEST, encoding="utf-8") as handle:
        data = json.load(handle)
    return data if isinstance(data, list) else []


def _write_manifest(items: List[Dict[str, Any]]) -> None:
    os.makedirs(SESSION_DIR, exist_ok=True)
    tmp = MANIFEST + ".tmp"
    with open(tmp, "w", encoding="utf-8") as handle:
        json.dump(items, handle, ensure_ascii=False, indent=2)
    os.replace(tmp, MANIFEST)


def list_pages() -> Dict[str, Any]:
    return {"pages": _read_manifest()}


def _slugify(value: str) -> str:
    normalized = unicodedata.normalize("NFKD", value)
    ascii_text = normalized.encode("ascii", "ignore").decode("ascii").lower()
    slug = re.sub(r"[^a-z0-9]+", "-", ascii_text).strip("-")
    return slug[:28] or "pagina"


def _page_dir(page_id: str) -> str:
    safe = validate_slug(page_id)
    path = os.path.abspath(os.path.join(SESSION_DIR, safe))
    if not path.startswith(os.path.abspath(SESSION_DIR) + os.sep):
        raise PathRejected("La página de la sesión no es válida")
    return path


def _replace_brand(html: str, old_name: str, brand: str) -> str:
    variants = []
    for item in (old_name, old_name.upper(), old_name.lower(), old_name.title()):
        if item and item not in variants:
            variants.append(item)
    protected: List[str] = []

    def stash(match: re.Match[str]) -> str:
        protected.append(match.group(0))
        return f"___ASSET_{len(protected) - 1}___"

    updated = re.sub(r"""(?:src|href|poster)=["'][^"']+["']""", stash, html)
    updated = re.sub(r"""["'][^"']+\.(?:webp|jpg|jpeg|png|gif|mp4|webm|svg|woff2)["']""", stash, updated)
    for item in variants:
        updated = updated.replace(item, brand)
    for index, original in enumerate(protected):
        updated = updated.replace(f"___ASSET_{index}___", original)
    return updated


def _inject_adapt(html: str, brand: str, idea: str, logo_name: Optional[str]) -> str:
    logo_js = json.dumps(logo_name or "")
    script = f"""
<script id="session-adapt">
(function () {{
  var brand = {json.dumps(brand)};
  var idea = {json.dumps(idea)};
  var logoName = {logo_js};
  document.title = brand;
  var meta = document.querySelector('meta[name="description"]');
  if (meta) meta.setAttribute("content", idea);
  if (!logoName) return;
  var logo = document.createElement("img");
  logo.src = "assets/" + logoName;
  logo.alt = brand;
  logo.setAttribute("data-session-logo", "1");
  logo.style.cssText = "height:28px;width:auto;max-width:96px;object-fit:contain;vertical-align:middle;margin-right:8px";
  var host = document.querySelector(".brand, [class*='logo'], header a, nav a, header, nav");
  if (host) host.insertBefore(logo, host.firstChild);
}})();
</script>
"""
    if "</body>" in html:
        return html.replace("</body>", script + "\n</body>", 1)
    return html + script


def _save_logo(page_dir: str, filename: str, payload: bytes) -> Optional[str]:
    if not payload:
        return None
    if len(payload) > MAX_LOGO:
        raise ValueError("El logo pesa demasiado. Usa un archivo de menos de 1.5 MB.")
    ext = os.path.splitext(filename or "")[1].lower()
    if ext not in LOGO_EXT:
        raise ValueError("El logo debe ser PNG, JPG, WEBP o SVG.")
    assets = os.path.join(page_dir, "assets")
    os.makedirs(assets, exist_ok=True)
    logo_name = "session-logo" + ext
    with open(os.path.join(assets, logo_name), "wb") as handle:
        handle.write(payload)
    return logo_name


def create_page(
    template: str,
    brand: str,
    idea: str,
    logo_name: str = "",
    logo_bytes: bytes = b"",
) -> Dict[str, Any]:
    catalog = catalog_items()
    template = validate_slug(template)
    if template not in catalog:
        raise ValueError("Esa plantilla no está en el catálogo.")
    brand = " ".join((brand or "").split())
    idea = " ".join((idea or "").split())
    if len(brand) < 2 or len(brand) > MAX_BRAND:
        raise ValueError("Escribe el nombre de tu marca.")
    if len(idea) < 8 or len(idea) > MAX_IDEA:
        raise ValueError("Cuenta tu idea en una frase.")

    source = os.path.join(ROOT, template)
    if not os.path.isfile(os.path.join(source, "index.html")):
        raise ValueError("La plantilla no tiene una página para copiar.")

    _ensure_session()
    page_id = validate_slug(f"{_slugify(brand)}-{datetime.now().strftime('%H%M%S')}")
    dest = _page_dir(page_id)
    if os.path.exists(dest):
        raise ValueError("No se pudo crear un nombre libre para la página.")
    shutil.copytree(source, dest)

    saved_logo = _save_logo(dest, logo_name, logo_bytes)
    index_path = os.path.join(dest, "index.html")
    html = open(index_path, encoding="utf-8").read()
    html = _replace_brand(html, catalog[template]["name"], escape(brand))
    html = re.sub(r"<title>.*?</title>", f"<title>{escape(brand)}</title>", html, count=1, flags=re.I | re.S)
    html = re.sub(
        r'(<meta\s+name=["\']description["\']\s+content=["\'])(.*?)(["\'])',
        lambda match: match.group(1) + escape(idea) + match.group(3),
        html,
        count=1,
        flags=re.I | re.S,
    )
    html = _inject_adapt(html, brand, idea, saved_logo)
    with open(index_path, "w", encoding="utf-8") as handle:
        handle.write(html)

    note = {
        "brand": brand,
        "idea": idea,
        "template": template,
        "templateName": catalog[template]["name"],
        "logo": saved_logo,
        "created": _now(),
        "media": "pendiente",
    }
    with open(os.path.join(dest, "sesion.json"), "w", encoding="utf-8") as handle:
        json.dump(note, handle, ensure_ascii=False, indent=2)

    entry = {
        "id": page_id,
        "name": brand,
        "idea": idea,
        "template": template,
        "templateName": catalog[template]["name"],
        "href": f"./sesion/{page_id}/index.html",
        "poster": f"./sesion/{page_id}/assets/hero-poster.jpg",
        "created": note["created"],
        "media": "pendiente",
    }
    pages = _read_manifest()
    pages.insert(0, entry)
    _write_manifest(pages)
    return entry


def _iter_media(page_dir: str) -> List[str]:
    found: List[str] = []
    for folder, _, files in os.walk(page_dir):
        for name in files:
            ext = os.path.splitext(name)[1].lower()
            if ext in IMAGE_EXT or ext in VIDEO_EXT:
                if name.startswith("session-logo"):
                    continue
                found.append(os.path.join(folder, name))
    return found


def mark_media_ready(page_id: str) -> Dict[str, Any]:
    page_dir = _page_dir(page_id)
    note_path = os.path.join(page_dir, "sesion.json")
    note = json.load(open(note_path, encoding="utf-8"))
    note["media"] = "listos"
    with open(note_path, "w", encoding="utf-8") as handle:
        json.dump(note, handle, ensure_ascii=False, indent=2)
    pages = _read_manifest()
    for item in pages:
        if item.get("id") == page_id:
            item["media"] = "listos"
    _write_manifest(pages)
    return note


def rebuild_videos_from_still(page_id: str, still_path: str) -> int:
    """Crea videos nuevos a partir de una imagen nueva, en los mismos nombres del efecto."""
    ffmpeg = _find_bin("ffmpeg")
    if not ffmpeg:
        raise RuntimeError("FFmpeg no está disponible para crear el video.")
    page_dir = _page_dir(page_id)
    count = 0
    for path in _iter_media(page_dir):
        if os.path.splitext(path)[1].lower() != ".mp4":
            continue
        cmd = [
            ffmpeg, "-y", "-loop", "1", "-i", still_path,
            "-vf", "scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,zoompan=z='min(1.08,1+0.0008*on)':d=144:s=1280x720:fps=24,format=yuv420p",
            "-t", "6", "-c:v", "libx264", "-preset", "medium", "-crf", "23",
            "-g", "1", "-keyint_min", "1", "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-an",
            path,
        ]
        subprocess.run(cmd, check=True, capture_output=True)
        count += 1
    return count


def media_inventory(page_id: str) -> Dict[str, Any]:
    page_dir = _page_dir(page_id)
    files = []
    for path in _iter_media(page_dir):
        files.append(os.path.relpath(path, page_dir).replace("\\", "/"))
    return {"id": page_id, "files": files}
