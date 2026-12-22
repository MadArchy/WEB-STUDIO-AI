"""Imágenes para las páginas del agente: las que sube el usuario o imágenes locales acordes al tema."""
from __future__ import annotations

import base64
import binascii
import io
import re
import shutil
from pathlib import Path
from typing import Any, Dict, List, Optional

from PIL import Image, ImageOps, UnidentifiedImageError

from .almacen import escribir_json, leer_json
from .rutas import PROPUESTAS, PROYECTOS

MAX_IMAGEN = 4_000_000
MAX_IMAGENES = 6
FORMATOS = {"PNG", "JPEG", "WEBP"}

# Imágenes locales de la biblioteca relacionadas con cada tema.
FUENTES_POR_TEMA = {
    "mesa": ["prod-oatember", "prod-bakery-tour", "prod-paris-bakery", "prod-wildroot", "prod-kalapa", "prod-noccio"],
    "moda": ["prod-kerbside", "prod-ravel", "prod-slhtte", "prod-vertexshops", "demo-novu-couture"],
    "tecnologia": ["prod-neuralyn", "prod-vektor", "prod-michael"],
    "viaje": ["prod-savarra", "prod-viva", "prod-marsgate", "demo-harborlux"],
    "estudio": ["prod-axion", "prod-renn", "prod-aurelia", "prod-vante"],
    "fotografia": ["prod-ombry", "prod-renn", "prod-valle", "prod-sonu"],
    "bienestar": ["prod-barbershop-walk-in", "prod-gym-flythrough", "prod-wick"],
    "arquitectura": ["prod-saltline", "prod-aeris", "prod-haven"],
    "cultura": ["prod-renaissance", "prod-bookshop", "prod-fiverooms", "prod-sonu"],
    "educacion": ["prod-lingokit", "prod-bookshop"],
    "general": ["prod-vektor", "prod-renaissance", "prod-axion"],
}
EXCLUIR = re.compile(r"poster|logo|favicon|icon|snapshot|mobile|texture|grain|avatar|label|og-", re.IGNORECASE)


def carpeta_imagenes() -> Path:
    carpeta = PROPUESTAS / "imagenes"
    carpeta.mkdir(parents=True, exist_ok=True)
    return carpeta


def guardar_imagen(nombre: str, contenido_base64: str, identificador: str) -> Dict[str, Any]:
    try:
        contenido = base64.b64decode((contenido_base64 or "").split(",", 1)[-1], validate=True)
    except (binascii.Error, ValueError):
        raise ValueError("No pude leer la imagen.")
    if not contenido:
        raise ValueError("La imagen está vacía.")
    if len(contenido) > MAX_IMAGEN:
        raise ValueError("La imagen pesa demasiado. Usa un archivo de menos de 4 MB.")
    try:
        with Image.open(io.BytesIO(contenido)) as imagen:
            formato = imagen.format
            imagen.verify()
        with Image.open(io.BytesIO(contenido)) as imagen:
            imagen = ImageOps.exif_transpose(imagen).convert("RGB")
            imagen.thumbnail((1800, 1800))
            archivo = carpeta_imagenes() / f"{identificador}.jpg"
            imagen.save(archivo, "JPEG", quality=86, optimize=True)
            ancho, alto = imagen.size
    except (UnidentifiedImageError, OSError):
        raise ValueError("La imagen debe ser PNG, JPG o WEBP.")
    if formato not in FORMATOS:
        archivo.unlink(missing_ok=True)
        raise ValueError("La imagen debe ser PNG, JPG o WEBP.")
    datos = {"archivo": archivo.name, "nombre_original": Path(nombre or archivo.name).name[:120], "ancho": ancho, "alto": alto}
    escribir_json(carpeta_imagenes() / f"{identificador}.json", datos)
    return datos


def leer_imagen(identificador: str) -> Optional[Path]:
    if not re.fullmatch(r"img-[a-f0-9]{12}", identificador or ""):
        return None
    ruta = carpeta_imagenes() / f"{identificador}.jpg"
    return ruta if ruta.is_file() else None


def _imagenes_de(slug: str) -> List[Path]:
    carpeta = PROYECTOS / slug
    if not carpeta.is_dir():
        return []
    resultado = []
    for archivo in sorted(carpeta.rglob("*")):
        if not archivo.is_file() or archivo.suffix.lower() not in (".jpg", ".jpeg", ".webp", ".png"):
            continue
        relativo = archivo.relative_to(carpeta).as_posix()
        if EXCLUIR.search(relativo) or "/fonts/" in relativo or archivo.stat().st_size < 40_000:
            continue
        resultado.append(archivo)
    return resultado


def imagenes_del_tema(tema: str, cantidad: int = 4) -> List[Path]:
    elegidas: List[Path] = []
    fuentes = FUENTES_POR_TEMA.get(tema, FUENTES_POR_TEMA["general"])
    por_fuente = [_imagenes_de(slug) for slug in fuentes]
    # Alterna entre páginas para que las imágenes no salgan todas del mismo lugar.
    indice = 0
    while len(elegidas) < cantidad and any(indice < len(lista) for lista in por_fuente):
        for lista in por_fuente:
            if indice < len(lista) and len(elegidas) < cantidad:
                elegidas.append(lista[indice])
        indice += 1
    return elegidas


def preparar(destino: Path, propuesta: Dict[str, Any], tema: str, gris: bool) -> Dict[str, Any]:
    """Copia a la página las imágenes subidas o, si no hay, imágenes locales del tema."""
    assets = destino / "assets" / "imagenes"
    assets.mkdir(parents=True, exist_ok=True)
    subidas = [leer_imagen(i) for i in propuesta.get("imagenes", [])[:MAX_IMAGENES]]
    subidas = [ruta for ruta in subidas if ruta]
    origen = "imágenes subidas"
    fuentes = subidas
    if not fuentes:
        fuentes = imagenes_del_tema(tema, 4)
        origen = "imágenes locales de la biblioteca relacionadas con el tema"
    rutas = []
    for indice, fuente in enumerate(fuentes, 1):
        nombre = f"imagen-{indice}.jpg"
        salida = assets / nombre
        try:
            with Image.open(fuente) as imagen:
                imagen = ImageOps.exif_transpose(imagen)
                if imagen.mode in ("RGBA", "LA", "P"):
                    fondo = Image.new("RGB", imagen.size, (235, 232, 226))
                    imagen = imagen.convert("RGBA")
                    fondo.paste(imagen, mask=imagen.split()[-1])
                    imagen = fondo
                else:
                    imagen = imagen.convert("RGB")
                if gris:
                    imagen = ImageOps.grayscale(imagen).convert("RGB")
                    imagen = ImageOps.autocontrast(imagen, cutoff=1)
                imagen.thumbnail((1800, 1800))
                imagen.save(salida, "JPEG", quality=84, optimize=True)
        except OSError:
            shutil.copy2(fuente, salida)
        rutas.append(f"assets/imagenes/{nombre}")
    while rutas and len(rutas) < 4:
        rutas.append(rutas[len(rutas) % len(rutas)])
    return {"rutas": rutas, "origen": origen if rutas else "sin imágenes", "cantidad": len(fuentes)}
