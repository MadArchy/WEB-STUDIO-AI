"""Biblioteca local organizada por tipos: páginas completas, paneles, secciones, escenas 3D, fondos de video y degradados."""
from __future__ import annotations

import re
import unicodedata
from typing import Any, Dict, List

from . import vitrina
from .almacen import leer_json
from .rutas import PROMPTS, PROYECTOS

TIPOS = {
    "paginas": "Páginas completas",
    "paneles": "Paneles y aplicaciones",
    "secciones": "Secciones",
    "escenas3d": "Escenas 3D",
    "videos": "Fondos de video",
    "degradados": "Degradados",
    "academia": "Academia",
}
OMITIDAS = {"prod-introvue", "prod-pixelpop"}
DEGRADADOS = [
    ("Amanecer cálido", "linear-gradient(135deg, #f6dcc4 0%, #e8a07a 45%, #7b2d55 100%)"),
    ("Noche cobalto", "radial-gradient(circle at 20% 20%, #4f8cff 0%, #0f1f45 45%, #040b1c 100%)"),
    ("Bosque profundo", "linear-gradient(160deg, #c8e07a 0%, #183328 40%, #0a1812 100%)"),
    ("Aurora suave", "conic-gradient(from 200deg at 50% 50%, #e8eef2, #1f6f8b, #c8e07a, #f6dcc4, #e8eef2)"),
    ("Coral y carbón", "radial-gradient(ellipse at 80% 10%, #ff7a59 0%, #26242c 50%, #121116 100%)"),
    ("Lino dorado", "linear-gradient(120deg, #fff8ef 0%, #efe6d8 50%, #a4512b 140%)"),
]


def _plegar(texto: str) -> str:
    return unicodedata.normalize("NFKD", texto or "").encode("ascii", "ignore").decode("ascii").lower()


def _titulo(archivo) -> str:
    try:
        for linea in archivo.read_text(encoding="utf-8", errors="ignore").splitlines()[:5]:
            if linea.startswith("# "):
                return re.sub(r"\s*—\s*Copy Prompt.*$", "", linea[2:]).strip()
    except OSError:
        pass
    return archivo.stem


def _prompts(carpeta: str, tipo: str) -> List[Dict[str, Any]]:
    ruta = PROMPTS / carpeta
    if not ruta.is_dir():
        return []
    return [
        {
            "id": archivo.stem,
            "nombre": _titulo(archivo),
            "tipo": tipo,
            "tipo_nombre": TIPOS[tipo],
            "prompt_url": f"/biblioteca/prompts/{carpeta}/{archivo.name}",
            "formato": "instrucción",
        }
        for archivo in sorted(ruta.glob("*.md"))
    ]


def _paginas_construidas() -> List[Dict[str, Any]]:
    catalogo = {item["slug"]: item for item in vitrina.catalogo()}
    resultado = []
    for carpeta in sorted(PROYECTOS.iterdir()):
        indice = carpeta / "index.html"
        if not carpeta.is_dir() or not indice.is_file() or carpeta.name in OMITIDAS:
            continue
        if not carpeta.name.startswith(("prod-", "demo-")):
            continue
        html = indice.read_text(encoding="utf-8", errors="ignore")
        item = catalogo.get(carpeta.name, {})
        if not item:
            meta = leer_json(carpeta / "project.json", {})
            item = {
                "name": meta.get("name") or carpeta.name.removeprefix("prod-").removeprefix("demo-").replace("-", " ").title(),
                "cat": meta.get("industry", ""),
                "desc": meta.get("description", ""),
            }
        videos = [v for v in (carpeta / "assets").rglob("*") if v.suffix.lower() in (".mp4", ".webm")] if (carpeta / "assets").is_dir() else []
        modelos = list((carpeta / "assets").rglob("*.glb")) if (carpeta / "assets").is_dir() else []
        base = {
            "id": carpeta.name,
            "nombre": item.get("name") or carpeta.name,
            "descripcion": item.get("desc", ""),
            "categoria": item.get("cat", ""),
            "ola": item.get("wave", ""),
            "url": f"/vitrina/{carpeta.name}/index.html",
            "fuente_url": f"/vitrina/{carpeta.name}/index.html",
            "prompt_url": f"/vitrina/prompts/{carpeta.name}.md" if (PROYECTOS / "prompts" / f"{carpeta.name}.md").is_file() else "",
            "imagen": f"/vitrina/{carpeta.name}/assets/hero-poster.jpg" if (carpeta / "assets" / "hero-poster.jpg").is_file() else "",
            "formato": "archivo fuente HTML",
            "descarga_url": f"/api/pagina/descargar?slug={carpeta.name}&origen=vitrina",
            "en_catalogo": carpeta.name in catalogo,
        }
        resultado.append({**base, "tipo": "paginas", "tipo_nombre": TIPOS["paginas"]})
        if modelos or re.search(r"THREE\.|three\.module|getContext\(\s*['\"]webgl", html):
            resultado.append({**base, "tipo": "escenas3d", "tipo_nombre": TIPOS["escenas3d"], "modelos": len(modelos)})
        if videos and re.search(r"<video[^>]*(autoplay|loop)|background[^;]*video", html, re.IGNORECASE):
            resultado.append({
                **base,
                "tipo": "videos",
                "tipo_nombre": TIPOS["videos"],
                "video_url": "/vitrina/" + videos[0].relative_to(PROYECTOS).as_posix(),
            })
        if re.search(r"(linear|radial|conic)-gradient\([^)]*\)", html) and re.search(r"@keyframes|animation:", html) and re.search(r"gradient", html):
            if re.search(r"(mesh|aurora|gradient-bg|fondo-degradado|animated-gradient)", html, re.IGNORECASE):
                resultado.append({**base, "tipo": "degradados", "tipo_nombre": TIPOS["degradados"]})
    return resultado


def listar() -> Dict[str, Any]:
    elementos: List[Dict[str, Any]] = []
    elementos += _paginas_construidas()
    for instruccion in _prompts("01-sites", "paginas"):
        instruccion["formato"] = "instrucción"
        elementos.append(instruccion)
    elementos += _prompts("02-dashboards-apps", "paneles")
    for seccion in _prompts("03-sections", "secciones"):
        if any(nombre in seccion["id"] for nombre in ("introvue", "pixelpop")):
            continue
        elementos.append(seccion)
    elementos += _prompts("04-academy", "academia")
    degradado = re.compile(r"gradient (background|backdrop)|background gradient|mesh gradient|animated gradient|gradient mesh|gradient orb", re.IGNORECASE)
    for carpeta in ("01-sites", "02-dashboards-apps", "03-sections", "04-academy"):
        ruta = PROMPTS / carpeta
        if not ruta.is_dir():
            continue
        for archivo in sorted(ruta.glob("*.md")):
            if any(nombre in archivo.stem for nombre in ("introvue", "pixelpop")):
                continue
            if degradado.search(archivo.read_text(encoding="utf-8", errors="ignore")):
                elementos.append({
                    "id": archivo.stem,
                    "nombre": _titulo(archivo),
                    "tipo": "degradados",
                    "tipo_nombre": TIPOS["degradados"],
                    "prompt_url": f"/biblioteca/prompts/{carpeta}/{archivo.name}",
                    "formato": "instrucción",
                })
    for indice, (nombre, css) in enumerate(DEGRADADOS, 1):
        elementos.append({
            "id": f"degradado-local-{indice}",
            "nombre": nombre,
            "tipo": "degradados",
            "tipo_nombre": TIPOS["degradados"],
            "degradado": css,
            "formato": "fondo CSS local",
            "descripcion": "Fondo de degradado listo para aplicar a una página creada.",
        })
    conteo = {tipo: sum(1 for e in elementos if e["tipo"] == tipo) for tipo in TIPOS}
    return {"tipos": TIPOS, "conteo": conteo, "elementos": elementos}


def buscar(texto: str = "", tipo: str = "", tono: str = "", categoria: str = "", ola: str = "", medio: str = "", desde: int = 0) -> Dict[str, Any]:
    datos = listar()
    palabras = [p for p in _plegar(texto).split() if len(p) > 1]
    catalogo = {item["slug"]: item for item in vitrina.catalogo()}
    resultado = []
    for elemento in datos["elementos"]:
        if tipo and elemento["tipo"] != tipo:
            continue
        if categoria and _plegar(elemento.get("categoria", "")) != _plegar(categoria):
            continue
        if ola and elemento.get("ola", "") != ola:
            continue
        if medio == "video" and elemento["tipo"] != "videos" and not elemento.get("video_url"):
            if elemento["id"] not in catalogo:
                continue
            carpeta = PROYECTOS / elemento["id"] / "assets"
            if not carpeta.is_dir() or not any(v.suffix.lower() in (".mp4", ".webm") for v in carpeta.rglob("*")):
                continue
        if tono in ("oscuro", "claro") and elemento.get("imagen"):
            if _tono_imagen(PROYECTOS / elemento["id"] / "assets" / "hero-poster.jpg") != tono:
                continue
        contenido = _plegar(" ".join(str(elemento.get(c, "")) for c in ("nombre", "descripcion", "categoria", "id", "ola")))
        if palabras and not all(p in contenido for p in palabras):
            continue
        resultado.append(elemento)
    total = len(resultado)
    if not tipo:
        # En «Todos», cada recurso aparece una vez con todos los tipos a los que pertenece.
        agrupados: Dict[str, Dict[str, Any]] = {}
        for elemento in resultado:
            clave = f"{elemento.get('formato')}|{elemento['id']}"
            if clave in agrupados:
                tipos = agrupados[clave]["tipos_elemento"]
                if elemento["tipo_nombre"] not in tipos:
                    tipos.append(elemento["tipo_nombre"])
                for campo in ("video_url", "degradado"):
                    if elemento.get(campo) and not agrupados[clave].get(campo):
                        agrupados[clave][campo] = elemento[campo]
            else:
                agrupados[clave] = {**elemento, "tipos_elemento": [elemento["tipo_nombre"]]}
        resultado = list(agrupados.values())
        total = len(resultado)
    resultado.sort(key=lambda e: (not e.get("en_catalogo", False), not bool(e.get("imagen")), e.get("nombre", "").lower()))
    categorias = sorted({e.get("categoria", "") for e in datos["elementos"] if e.get("categoria")})
    olas = sorted({item.get("wave", "") for item in catalogo.values() if item.get("wave")}, key=lambda o: (len(o), o))
    return {
        "tipos": TIPOS,
        "conteo": datos["conteo"],
        "categorias": categorias,
        "olas": olas,
        "total": total,
        "desde": max(0, desde),
        "elementos": resultado[max(0, desde):max(0, desde) + 60],
    }


def _tono_imagen(ruta) -> str:
    try:
        from PIL import Image, ImageStat

        with Image.open(ruta) as imagen:
            imagen = imagen.convert("L")
            imagen.thumbnail((64, 64))
            return "oscuro" if ImageStat.Stat(imagen).mean[0] < 110 else "claro"
    except Exception:
        return ""
