"""Consulta las páginas construidas de la vitrina y propone cinco opciones."""
from __future__ import annotations

import sys
from typing import Any, Dict, List

from .rutas import BACKEND, PROYECTOS, VITRINA

if str(BACKEND) not in sys.path:
    sys.path.insert(0, str(BACKEND))


def catalogo() -> List[Dict[str, str]]:
    from vitrina_picker import load_catalog

    return load_catalog()


# Palabras que el selector de la vitrina no reconoce y la categoría que les corresponde.
PISTAS = {
    "Mesa": ["cafetería", "cafeteria", "cafeterías", "cafeterias", "comida", "gastronomía", "pizza", "pastel", "tarta", "helado", "café de especialidad"],
    "Moda": ["ropa urbana", "joyería", "joyeria", "boutique"],
    "Tecnología": ["software", "saas", "plataforma", "aplicación", "aplicacion", "reservas", "automatización", "inteligencia artificial"],
    "Viaje": ["hotel de montaña", "alojamiento"],
    "Cuidado": ["bienestar", "yoga", "clínica", "clinica", "salud"],
    "Arquitectura": ["interiores", "reforma"],
    "Musica": ["festival", "concierto"],
    "Arte": ["museo", "teatro"],
    "Estudio": ["consultoría", "consultoria", "branding"],
}
PALABRA_CATEGORIA = {
    "Mesa": "comida restaurante",
    "Moda": "moda ropa",
    "Tecnología": "producto app",
    "Viaje": "viaje",
    "Cuidado": "cuidado",
    "Arquitectura": "arquitectura",
    "Musica": "musica",
    "Arte": "arte",
    "Estudio": "estudio diseño",
}


def enriquecer(idea: str) -> str:
    from vitrina_picker import infer_categories

    texto = idea or ""
    if infer_categories(texto):
        return texto
    bajo = texto.lower()
    extras = [PALABRA_CATEGORIA[categoria] for categoria, claves in PISTAS.items() if any(clave in bajo for clave in claves)]
    return (texto + " " + " ".join(extras)).strip() if extras else texto


def proponer(idea: str, publico: str = "", tono: str = "") -> Dict[str, Any]:
    import vitrina_picker
    from vitrina_picker import propose_pages

    idea = enriquecer(idea)
    try:
        resultado = propose_pages(idea, publico, tono, "es")
    except IndexError:
        # El recomendador del estudio falla cuando la idea no coincide con una categoría.
        original = vitrina_picker._try_recommender
        vitrina_picker._try_recommender = lambda *args, **kwargs: []
        try:
            resultado = propose_pages(idea, publico, tono, "es")
        finally:
            vitrina_picker._try_recommender = original
    except Exception:
        return {"ok": True, "source": "catalogo", "picks": [], "vitrina_url": "/vitrina/index.html"}
    for opcion in resultado.get("picks", []):
        slug = opcion["slug"]
        opcion["url"] = f"/vitrina/{slug}/index.html"
        opcion["url_vitrina"] = f"http://127.0.0.1:8095/{slug}/index.html"
        prompt = PROYECTOS / "prompts" / f"{slug}.md"
        opcion["prompt_url"] = f"/vitrina/prompts/{slug}.md" if prompt.is_file() else ""
        poster = PROYECTOS / slug / "assets" / "hero-poster.jpg"
        opcion["imagen"] = f"/vitrina/{slug}/assets/hero-poster.jpg" if poster.is_file() else ""
    resultado["vitrina_url"] = "/vitrina/index.html"
    return resultado


def resumen() -> Dict[str, Any]:
    items = catalogo() if VITRINA.is_file() else []
    olas = sorted({item["wave"] for item in items})
    return {"paginas": len(items), "olas": olas, "url": "/vitrina/index.html"}
