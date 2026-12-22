"""Logo y colores de marca para las propuestas del agente."""
from __future__ import annotations

import base64
import binascii
import colorsys
import io
import re
from pathlib import Path
from typing import Any, Dict, Optional

from PIL import Image, UnidentifiedImageError

from .almacen import escribir_json, leer_json
from .rutas import PROPUESTAS

MAX_LOGO = 1_500_000
FORMATOS = {"PNG": ".png", "JPEG": ".jpg", "WEBP": ".webp"}
HEX = re.compile(r"^#?[0-9a-fA-F]{6}$")


def carpeta_logos() -> Path:
    carpeta = PROPUESTAS / "logos"
    carpeta.mkdir(parents=True, exist_ok=True)
    return carpeta


def _hex(valor: str) -> str:
    valor = (valor or "").strip()
    if not valor:
        return ""
    if not HEX.fullmatch(valor):
        raise ValueError("Usa colores en formato hexadecimal, por ejemplo #4aaea4.")
    return "#" + valor.lstrip("#").lower()


def _rgb(valor: str):
    valor = valor.lstrip("#")
    return tuple(int(valor[i:i + 2], 16) for i in (0, 2, 4))


def _a_hex(rgb) -> str:
    return "#{:02x}{:02x}{:02x}".format(*(max(0, min(255, int(round(c)))) for c in rgb))


def luminancia(valor: str) -> float:
    def canal(c):
        c = c / 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (_rgb(valor))
    return 0.2126 * canal(r) + 0.7152 * canal(g) + 0.0722 * canal(b)


def contraste(a: str, b: str) -> float:
    claro, oscuro = sorted((luminancia(a), luminancia(b)), reverse=True)
    return (claro + 0.05) / (oscuro + 0.05)


def mezclar(a: str, b: str, proporcion: float) -> str:
    ra, rb = _rgb(a), _rgb(b)
    return _a_hex(tuple(ra[i] * (1 - proporcion) + rb[i] * proporcion for i in range(3)))


def colores_del_logo(contenido: bytes) -> Dict[str, str]:
    imagen = Image.open(io.BytesIO(contenido)).convert("RGBA")
    imagen.thumbnail((160, 160))
    pixeles = list(imagen.getdata())
    opacos = [(r, g, b) for r, g, b, a in pixeles if a > 200]
    if not opacos:
        return {}
    esquinas = [pixeles[0], pixeles[imagen.width - 1], pixeles[-imagen.width], pixeles[-1]]
    fondo = None
    if all(p[3] > 200 for p in esquinas):
        fondo = tuple(sum(p[i] for p in esquinas) // 4 for i in range(3))

    reducida = Image.new("RGB", imagen.size)
    reducida.putdata([(r, g, b) for r, g, b, _ in pixeles])
    cuantizada = reducida.quantize(colors=8)
    paleta = cuantizada.getpalette()
    conteo = sorted(cuantizada.getcolors(), reverse=True)
    colores = []
    for cantidad, indice in conteo:
        rgb = tuple(paleta[indice * 3:indice * 3 + 3])
        colores.append((cantidad, rgb))

    def saturacion(rgb):
        return colorsys.rgb_to_hsv(*(c / 255 for c in rgb))[1]

    def brillo(rgb):
        return sum(rgb) / 3

    resultado: Dict[str, str] = {}
    if fondo and brillo(fondo) < 235:
        resultado["fondo"] = _a_hex(fondo)
    candidatos = [
        (cantidad, rgb) for cantidad, rgb in colores
        if not (fondo and sum(abs(rgb[i] - fondo[i]) for i in range(3)) < 60)
    ]
    vivos = [item for item in candidatos if saturacion(item[1]) > 0.25 and 35 < brillo(item[1]) < 235]
    if vivos:
        resultado["acento"] = _a_hex(max(vivos, key=lambda item: saturacion(item[1]) * (item[0] ** 0.3))[1])
    claros = [item for item in candidatos if brillo(item[1]) > 190]
    if claros:
        resultado["texto"] = _a_hex(max(claros, key=lambda item: item[0])[1])
    return resultado


def guardar_logo(nombre: str, contenido_base64: str, identificador: str) -> Dict[str, Any]:
    try:
        contenido = base64.b64decode(contenido_base64.split(",", 1)[-1], validate=True)
    except (binascii.Error, ValueError):
        raise ValueError("No pude leer el archivo del logo.")
    if not contenido:
        raise ValueError("El archivo del logo está vacío.")
    if len(contenido) > MAX_LOGO:
        raise ValueError("El logo pesa demasiado. Usa un archivo de menos de 1.5 MB.")
    try:
        with Image.open(io.BytesIO(contenido)) as imagen:
            formato = imagen.format
            imagen.verify()
    except (UnidentifiedImageError, OSError):
        raise ValueError("El logo debe ser una imagen PNG, JPG o WEBP.")
    if formato not in FORMATOS:
        raise ValueError("El logo debe ser una imagen PNG, JPG o WEBP.")
    if not re.fullmatch(r"[A-Za-z0-9-]+", identificador):
        raise ValueError("Identificador no válido.")
    archivo = carpeta_logos() / f"{identificador}{FORMATOS[formato]}"
    archivo.write_bytes(contenido)
    return {
        "archivo": archivo.name,
        "nombre_original": Path(nombre or archivo.name).name[:120],
        "colores": colores_del_logo(contenido),
    }


def paleta_de_marca(fondo: str = "", acento: str = "", texto: str = "", logo: Optional[Dict[str, Any]] = None) -> Dict[str, str]:
    del_logo = (logo or {}).get("colores", {})
    fondo = _hex(fondo) or del_logo.get("fondo", "") or "#0b1113"
    acento = _hex(acento) or del_logo.get("acento", "") or "#4aaea4"
    texto = _hex(texto) or del_logo.get("texto", "")
    if not texto or contraste(texto, fondo) < 4.5:
        texto = "#f4f6f5" if luminancia(fondo) < 0.4 else "#111416"
    if contraste(acento, fondo) < 2.2:
        acento = mezclar(acento, texto, 0.45)
    oscuro = luminancia(fondo) < 0.4
    return {
        "nombre": "Colores de la marca",
        "fondo": fondo,
        "superficie": mezclar(fondo, texto, 0.08),
        "texto": texto,
        "suave": mezclar(texto, fondo, 0.35),
        "acento": acento,
        "contraste": "#ffffff" if contraste(acento, "#ffffff") >= contraste(acento, "#0a0d0e") else "#0a0d0e",
        "oscuro": mezclar(fondo, "#000000", 0.35) if oscuro else mezclar(fondo, "#000000", 0.82),
    }


def leer_logo(nombre: str) -> Optional[Path]:
    if not nombre or not re.fullmatch(r"[A-Za-z0-9-]+\.(png|jpg|webp)", nombre):
        return None
    ruta = carpeta_logos() / nombre
    return ruta if ruta.is_file() else None


def guardar_datos_logo(identificador: str, datos: Dict[str, Any]) -> None:
    escribir_json(carpeta_logos() / f"{identificador}.json", datos)


def datos_logo(identificador: str) -> Dict[str, Any]:
    if not re.fullmatch(r"[A-Za-z0-9-]+", identificador or ""):
        return {}
    return leer_json(carpeta_logos() / f"{identificador}.json", {})
