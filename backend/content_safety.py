"""Validación del editor visual: colores, fuentes, URLs, números e imágenes.

Una entrada malformada lanza ContentRejected. El llamador no debe escribir
el proyecto si esta validación falla.
"""

from __future__ import annotations

import base64
import io
import os
import re
from urllib.parse import urlparse
from xml.etree import ElementTree

from PIL import Image

class ContentRejected(ValueError):
    """El valor del editor no supera la validación."""


MAX_LOGO_BYTES = 1_500_000
MAX_IMAGE_PIXELS = int(os.environ.get("WEB_STUDIO_MAX_PIXELS", "8000000"))

_HEX = re.compile(r"^#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})$")
_CANVAS = re.compile(r"^[a-z0-9_]{1,32}$")
_ANCHOR = re.compile(r"^#[A-Za-z0-9_-]{1,40}$")
_RELATIVE = re.compile(r"^/[A-Za-z0-9_./-]{0,80}$")
_MAILTO = re.compile(r"^mailto:[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}$")
_TEL = re.compile(r"^tel:\+?[0-9][0-9 .\-]{5,18}$")

ALLOWED_FONTS = {
    "Inter",
    "Inter Tight",
    "system-ui",
    "sans-serif",
    "serif",
    "monospace",
    "ui-sans-serif",
    "ui-serif",
    "ui-monospace",
    "Georgia",
    "Palatino",
    "Garamond",
    "Segoe UI",
    "Arial",
    "Helvetica",
    "Playfair Display",
    "Times New Roman",
    "Cambria",
    "Consolas",
    "Courier New",
    "Verdana",
    "Tahoma",
    "cursive",
    "fantasy",
}

ALLOWED_MIME = {
    "image/png",
    "image/jpeg",
    "image/gif",
    "image/webp",
    "image/svg+xml",
}

COLOR_KEYS = ("bg", "surface", "accent", "text", "muted")
FONT_KEYS = ("heading_font", "body_font")
ALLOWED_ANIMATION = {"cinematic", "reduced", "none"}
ALLOWED_SECTIONS = ("hero", "services", "gallery", "references", "contact")

_SVG_TAGS = {
    "svg",
    "g",
    "path",
    "rect",
    "circle",
    "ellipse",
    "line",
    "polyline",
    "polygon",
    "title",
    "desc",
    "defs",
    "lineargradient",
    "radialgradient",
    "stop",
}
_SVG_ATTRS = {
    "fill",
    "stroke",
    "stroke-width",
    "stroke-linecap",
    "stroke-linejoin",
    "fill-opacity",
    "stroke-opacity",
    "d",
    "cx",
    "cy",
    "r",
    "rx",
    "ry",
    "x",
    "y",
    "x1",
    "y1",
    "x2",
    "y2",
    "width",
    "height",
    "viewbox",
    "points",
    "opacity",
    "transform",
    "offset",
    "stop-color",
    "stop-opacity",
    "id",
}


def sanitize_color(value: object) -> str:
    if not isinstance(value, str) or not _HEX.fullmatch(value.strip()):
        raise ContentRejected("Color hexadecimal no válido")
    return value.strip()


def coerce_color(value: object, fallback: str) -> str:
    try:
        return sanitize_color(value)
    except ContentRejected:
        return sanitize_color(fallback)


def sanitize_font_stack(value: object) -> str:
    if not isinstance(value, str) or not value.strip() or len(value) > 180:
        raise ContentRejected("Fuente no válida")
    if any(ch in value for ch in "{}();\\<>"):
        raise ContentRejected("Fuente no válida")
    families = []
    for raw in value.split(","):
        name = raw.strip().strip("'\"")
        if name not in ALLOWED_FONTS:
            raise ContentRejected("Fuente no autorizada")
        families.append(f"'{name}'" if " " in name else name)
    if not families:
        raise ContentRejected("Fuente no válida")
    return ", ".join(families)


def coerce_font(value: object, fallback: str = "Inter, system-ui, sans-serif") -> str:
    try:
        return sanitize_font_stack(value)
    except ContentRejected:
        return sanitize_font_stack(fallback)


def sanitize_canvas_mode(value: object) -> str:
    if not isinstance(value, str) or not _CANVAS.fullmatch(value.strip()):
        raise ContentRejected("Modo visual no válido")
    return value.strip()


def sanitize_href(value: object) -> str:
    if not isinstance(value, str):
        raise ContentRejected("URL no válida")
    candidate = value.strip()
    if not candidate or len(candidate) > 160 or "\\" in candidate or any(c in candidate for c in " <>\"'"):
        raise ContentRejected("URL no válida")
    lowered = candidate.lower()
    if lowered.startswith(("javascript:", "data:", "vbscript:", "file:")):
        raise ContentRejected("URL no válida")
    if _ANCHOR.fullmatch(candidate) or _RELATIVE.fullmatch(candidate):
        if ".." in candidate:
            raise ContentRejected("URL no válida")
        return candidate
    if _MAILTO.fullmatch(candidate) or _TEL.fullmatch(candidate):
        return candidate
    parsed = urlparse(candidate)
    if (
        parsed.scheme == "https"
        and parsed.hostname
        and parsed.username is None
        and parsed.password is None
        and not parsed.hostname.startswith(".")
    ):
        return candidate
    raise ContentRejected("URL no válida")


def sanitize_bounded_number(value: object, *, minimum: float, maximum: float) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ContentRejected("Número no válido")
    number = float(value)
    if number != number or number in (float("inf"), float("-inf")):
        raise ContentRejected("Número no válido")
    if number < minimum or number > maximum:
        raise ContentRejected("Número fuera de rango")
    return number


def _local(tag: str) -> str:
    return tag.split("}")[-1].lower()


def sanitize_svg(raw: bytes) -> bytes:
    if len(raw) > MAX_LOGO_BYTES:
        raise ContentRejected("SVG demasiado grande")
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ContentRejected("SVG no válido") from exc
    lowered = text.lower()
    if "<!" in lowered or "<script" in lowered or "foreignobject" in lowered or "javascript:" in lowered or "&#" in text:
        raise ContentRejected("SVG no permitido")
    if re.search(r"&(?!amp;|lt;|gt;|quot;|apos;|#x?[0-9a-f]+;)", lowered):
        raise ContentRejected("SVG no permitido")
    try:
        root = ElementTree.fromstring(text)
    except ElementTree.ParseError as exc:
        raise ContentRejected("SVG no válido") from exc

    def clean(el: ElementTree.Element) -> None:
        if _local(el.tag) not in _SVG_TAGS:
            raise ContentRejected("Etiqueta SVG no permitida")
        kept = {}
        for key, val in list(el.attrib.items()):
            name = _local(key)
            if name.startswith("on") or name in {"href", "style"} or "href" in name:
                raise ContentRejected("Atributo SVG no permitido")
            if name not in _SVG_ATTRS:
                continue
            if any(token in val.lower() for token in ("url(", "javascript:", "data:")):
                raise ContentRejected("Valor SVG no permitido")
            kept[name] = val
        el.attrib.clear()
        el.attrib.update(kept)
        for child in list(el):
            clean(child)

    clean(root)
    if _local(root.tag) != "svg":
        raise ContentRejected("SVG no válido")
    root.set("xmlns", "http://www.w3.org/2000/svg")
    return ElementTree.tostring(root, encoding="utf-8", xml_declaration=False)


def sniff_image_mime(raw: bytes) -> str:
    if raw.startswith(b"\x89PNG\r\n\x1a\n"):
        return "image/png"
    if raw.startswith(b"\xff\xd8\xff"):
        return "image/jpeg"
    if raw.startswith((b"GIF87a", b"GIF89a")):
        return "image/gif"
    if len(raw) >= 12 and raw.startswith(b"RIFF") and raw[8:12] == b"WEBP":
        return "image/webp"
    head = raw.lstrip()[:400].lower()
    if head.startswith(b"<svg") or (head.startswith(b"<?xml") and b"<svg" in raw[:800].lower()):
        return "image/svg+xml"
    raise ContentRejected("Tipo de imagen no reconocido")


def _png_data_uri(raw: bytes) -> str:
    Image.MAX_IMAGE_PIXELS = MAX_IMAGE_PIXELS
    try:
        with Image.open(io.BytesIO(raw)) as image:
            image.load()
            width, height = image.size
            if width < 1 or height < 1:
                raise ContentRejected("Imagen vacía")
            sanitize_bounded_number(width * height, minimum=1, maximum=MAX_IMAGE_PIXELS)
            frame = image.convert("RGBA")
            buffer = io.BytesIO()
            frame.save(buffer, format="PNG")
    except ContentRejected:
        raise
    except Exception as exc:
        raise ContentRejected("Imagen no válida") from exc
    encoded = base64.b64encode(buffer.getvalue()).decode("ascii")
    return f"data:image/png;base64,{encoded}"


def sanitize_logo_data_uri(uri: object) -> str:
    if uri is None or uri == "":
        return ""
    if not isinstance(uri, str) or not uri.startswith("data:") or ";base64," not in uri:
        raise ContentRejected("Logotipo no válido")
    header, payload = uri.split(";base64,", 1)
    declared = header[5:].split(";")[0].lower().replace("image/jpg", "image/jpeg")
    if declared not in ALLOWED_MIME:
        raise ContentRejected("Tipo MIME no permitido")
    try:
        raw = base64.b64decode(payload, validate=True)
    except Exception as exc:
        raise ContentRejected("Logotipo no válido") from exc
    if len(raw) > MAX_LOGO_BYTES:
        raise ContentRejected("Logotipo demasiado grande")
    sniffed = sniff_image_mime(raw)
    if sniffed != declared:
        raise ContentRejected("El tipo MIME no coincide con el archivo")
    if sniffed == "image/svg+xml":
        clean = sanitize_svg(raw)
        encoded = base64.b64encode(clean).decode("ascii")
        return f"data:image/svg+xml;base64,{encoded}"
    return _png_data_uri(raw)


def normalize_tokens(tokens: dict, *, strict: bool) -> dict:
    """Devuelve tokens seguros. En modo estricto, un valor malo se rechaza."""
    if not isinstance(tokens, dict):
        raise ContentRejected("Tokens no válidos")
    cleaned = dict(tokens)
    fallbacks = {
        "bg": "#05060a",
        "surface": "#0b0f1a",
        "accent": "#22d3ee",
        "text": "#f8fafc",
        "muted": "#94a3b8",
    }
    for key in COLOR_KEYS:
        if key not in cleaned or cleaned[key] in (None, ""):
            cleaned[key] = fallbacks[key]
        if strict:
            cleaned[key] = sanitize_color(cleaned[key])
        else:
            cleaned[key] = coerce_color(cleaned[key], fallbacks[key])
    if strict:
        cleaned["heading_font"] = sanitize_font_stack(cleaned.get("heading_font") or "Inter, system-ui, sans-serif")
        cleaned["body_font"] = sanitize_font_stack(cleaned.get("body_font") or "Inter, system-ui, sans-serif")
        cleaned["canvas_mode"] = sanitize_canvas_mode(str(cleaned.get("canvas_mode") or "orbital"))
    else:
        cleaned["heading_font"] = coerce_font(cleaned.get("heading_font"))
        cleaned["body_font"] = coerce_font(cleaned.get("body_font"))
        try:
            cleaned["canvas_mode"] = sanitize_canvas_mode(str(cleaned.get("canvas_mode") or "orbital"))
        except ContentRejected:
            cleaned["canvas_mode"] = "orbital"
    if "is_light" in cleaned and not isinstance(cleaned["is_light"], bool):
        raise ContentRejected("Indicador de tema no válido")
    return cleaned


def sanitize_section_order(order: Iterable[object]) -> list[str]:
    if not isinstance(order, (list, tuple)) or not order:
        raise ContentRejected("Orden de secciones no válido")
    cleaned = []
    for item in order:
        if not isinstance(item, str) or item not in ALLOWED_SECTIONS or item in cleaned:
            raise ContentRejected("Orden de secciones no válido")
        cleaned.append(item)
    return cleaned
