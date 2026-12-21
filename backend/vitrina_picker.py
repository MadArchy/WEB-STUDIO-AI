"""Pick five built vitrina pages from a short project brief."""
from __future__ import annotations

import os
import re
from typing import Any, Dict, List, Optional, Tuple

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "generated_projects")
INDEX_PATH = os.path.join(ROOT, "index.html")

ITEM_RE = re.compile(
    r'\{\s*slug:\s*"([^"]+)",\s*name:\s*"([^"]+)",\s*wave:\s*"([^"]+)",\s*cat:\s*"([^"]+)",\s*desc:\s*"([^"]+)"\s*\}'
)
ITEM_EN_RE = re.compile(
    r'"([^"]+)":\s*\{\s*cat:\s*"([^"]+)",\s*desc:\s*"([^"]+)"\s*\}'
)

STOP = {
    "the", "and", "for", "with", "from", "that", "this", "your", "una", "uno", "unos",
    "unas", "los", "las", "del", "por", "para", "con", "que", "como", "más", "mas",
    "sus", "sobre", "entre", "desde", "hasta", "este", "esta", "esto", "page", "pagina",
    "página", "proyecto", "project", "idea", "quiero", "hacer", "crear",
}

CATEGORY_KEYS = {
    "Mesa": [
        "comida", "food", "restaurante", "restaurant", "panaderia", "panadería", "bakery",
        "cafe", "café", "coffee", "te", "té", "tea", "matcha", "miel", "honey", "queso",
        "cheese", "salsa", "sauce", "burger", "hamburguesa", "coco", "coconut", "leche",
        "milk", "soda", "bebida", "drink", "cocina", "kitchen", "mesa", "sabor", "flavor",
        "pan", "bread", "croissant", "chocolate", "cereza", "cherry", "menu", "menú",
        "plato", "dish", "postre", "dessert", "jugo", "juice", "vino", "wine",
        "hamburguesas", "panaderias", "panaderías", "cena", "cenas", "desayuno",
    ],
    "Moda": [
        "moda", "fashion", "ropa", "clothing", "streetwear", "skate", "vestido", "dress",
        "lookbook", "pasarela", "runway", "parka", "impermeable", "gafas", "sunglasses",
        "costura", "couture", "drop", "outfit", "marca de ropa", "apparel", "sneaker",
        "zapatilla", "coleccion", "colección", "skaters", "skateboarding",
    ],
    "Viaje": [
        "viaje", "travel", "turismo", "tourism", "marte", "mars", "safari", "habana",
        "havana", "lodge", "portal", "destino", "destination", "hotel", "vuelo", "flight",
        "expedicion", "expedición", "aventura", "adventure", "reserva", "booking",
    ],
    "Agencia": [
        "agencia", "agency", "estudio creativo", "creative studio", "branding", "marca",
    ],
    "Estudio": [
        "estudio", "studio", "diseno", "diseño", "design", "3d studio", "taller",
    ],
    "Tienda": [
        "tienda", "shop", "store", "ecommerce", "e-commerce", "compra", "buy", "catalogo",
        "catálogo", "producto", "product",
    ],
    "Portafolio": [
        "portafolio", "portfolio", "fotografo", "fotógrafo", "photographer", "creador",
        "freelance", "trabajos", "works",
    ],
    "Arquitectura": [
        "arquitectura", "architecture", "casa", "house", "residencia", "residence",
        "edificio", "building", "inmobiliaria", "real estate",
    ],
    "Cuidado": [
        "cuidado", "care", "crema", "cream", "belleza", "beauty", "spa", "barberia",
        "barbería", "barber", "piel", "skin", "cosmetica", "cosmética",
    ],
    "Hogar": [
        "hogar", "home", "casa inteligente", "smart home", "vela", "candle", "aroma",
        "decoracion", "decoración",
    ],
    "Cine": ["cine", "film", "pelicula", "película", "documental", "documentary", "video"],
    "Educacion": ["educacion", "educación", "education", "idioma", "language", "curso", "course", "app de idiomas"],
    "Finanzas": ["finanzas", "finance", "banco", "bank", "dinero", "money", "inversion", "inversión"],
    "Motor": ["motor", "auto", "coche", "car", "moto", "motorcycle", "vehiculo", "vehículo", "electrico", "eléctrico"],
    "Energia": ["energia", "energía", "energy", "solar", "electrica", "eléctrica"],
    "Gimnasio": ["gimnasio", "gym", "fitness", "entrenamiento", "workout"],
    "Libros": ["libro", "libros", "book", "books", "libreria", "librería", "bookshop"],
    "Musica": ["musica", "música", "music", "disco", "album", "álbum"],
    "Arte": ["arte", "art", "galeria", "galería", "gallery", "pintura", "painting", "museo", "museum"],
    "Fotografia": ["fotografia", "fotografía", "photography", "retrato", "portrait"],
    "Jardín": ["jardin", "jardín", "garden", "flor", "flower", "planta", "plant"],
    "Ciencia": ["ciencia", "science", "laboratorio", "lab", "investigacion", "investigación"],
    "Industria": ["industria", "industry", "fabrica", "fábrica", "logistica", "logística"],
    "Logística": ["logistica", "logística", "logistics", "camion", "camión", "envio", "envío"],
    "Producto": ["producto", "product", "gadget", "dispositivo", "device", "app"],
    "3D": ["3d", "tridimensional", "webgl", "modelo 3d"],
    "Historia": ["historia", "history", "samurai", "armadura"],
    "Clima": ["clima", "weather", "tormenta", "storm", "meteorologia"],
    "Expedición": ["expedicion", "expedición", "oceano", "océano", "ocean", "abismo"],
    "Aves": ["ave", "aves", "bird", "birds", "pajaro", "pájaro"],
    "Galería": ["galeria", "galería", "gallery", "lamina", "lámina"],
    "Laboratorio": ["laboratorio", "laboratory", "lab", "particulas", "partículas"],
}

TONE_KEYS = {
    "oscuro": ["oscuro", "dark", "negro", "black", "noche", "night", "noir", "sombra"],
    "editorial": ["editorial", "revista", "magazine", "arte", "art", "galeria", "galería"],
    "tienda": ["tienda", "shop", "store", "compra", "buy", "producto", "product", "cesta"],
    "viaje": ["viaje", "travel", "destino", "lodge", "safari", "marte", "mars"],
    "estudio": ["estudio", "studio", "agencia", "agency", "portafolio", "portfolio"],
}

TONE_CATS = {
    "oscuro": {"Moda", "Agencia", "Estudio", "Cine", "Arte", "3D"},
    "editorial": {"Arte", "Cine", "Fotografía", "Portafolio", "Libros", "Historia"},
    "tienda": {"Tienda", "Mesa", "Moda", "Cuidado", "Hogar", "Producto"},
    "viaje": {"Viaje", "Expedición", "Arquitectura"},
    "estudio": {"Estudio", "Agencia", "Portafolio", "3D"},
}

KEY_EXPAND = {
    "panaderia": ["panaderia", "bakery", "croissant", "pan", "bread", "levain"],
    "bakery": ["panaderia", "bakery", "croissant", "bread", "levain"],
    "hamburguesa": ["hamburguesa", "hamburguesas", "burger", "bun"],
    "hamburguesas": ["hamburguesa", "hamburguesas", "burger", "bun"],
    "streetwear": ["streetwear", "skate", "drop", "skaters"],
    "skate": ["skate", "skaters", "streetwear", "drop"],
    "skaters": ["skate", "skaters", "streetwear", "drop"],
    "marte": ["marte", "mars"],
    "mars": ["marte", "mars"],
}

RELATED_CATS = {
    "Mesa": {"Tienda", "Cuidado", "Hogar"},
    "Moda": {"Tienda", "Cuidado", "Producto"},
    "Viaje": {"Arquitectura", "Expedicion", "Expedición", "Cine"},
    "Agencia": {"Estudio", "Portafolio"},
    "Estudio": {"Agencia", "Portafolio", "3D"},
    "Tienda": {"Mesa", "Moda", "Producto"},
}

SECTOR_FOR_CAT = {
    "Mesa": "food restaurant",
    "Moda": "fashion",
    "Viaje": "travel",
    "Agencia": "agency",
    "Estudio": "studio",
    "Tienda": "shop",
    "Portafolio": "portfolio",
    "Arquitectura": "architecture",
    "Cuidado": "care beauty",
}


def _fold(text: str) -> str:
    table = str.maketrans("áéíóúüñÁÉÍÓÚÜÑ", "aeiouunAEIOUUN")
    return (text or "").translate(table).lower()


def _tokens(text: str) -> List[str]:
    words = re.findall(r"[a-z0-9]+", _fold(text))
    return [w for w in words if len(w) > 2 and w not in STOP]


def _related(left: str, right: str) -> bool:
    if left == right:
        return True
    if len(left) < 4 or len(right) < 4:
        return False
    return left.startswith(right) or right.startswith(left)


def _overlap(needles: List[str], hay_tokens: List[str]) -> List[str]:
    found = []
    for needle in needles:
        if any(_related(needle, hay) for hay in hay_tokens):
            found.append(needle)
    return found


def brief_is_short(idea: str) -> bool:
    words = [w for w in re.findall(r"\S+", (idea or "").strip()) if w]
    return len((idea or "").strip()) < 12 or len(words) < 3


def load_catalog() -> List[Dict[str, str]]:
    with open(INDEX_PATH, "r", encoding="utf-8") as handle:
        html = handle.read()
    items = []
    for slug, name, wave, cat, desc in ITEM_RE.findall(html):
        items.append({"slug": slug, "name": name, "wave": wave, "cat": cat, "desc": desc})
    english = {slug: {"cat": cat, "desc": desc} for slug, cat, desc in ITEM_EN_RE.findall(html)}
    for item in items:
        extra = english.get(item["slug"]) or {}
        item["cat_en"] = extra.get("cat") or item["cat"]
        item["desc_en"] = extra.get("desc") or item["desc"]
    return items


def _has_key(folded: str, key: str) -> bool:
    needle = _fold(key).strip()
    if not needle:
        return False
    if " " in needle:
        return needle in folded
    return re.search(r"(^|[^a-z0-9])" + re.escape(needle) + r"([^a-z0-9]|$)", folded) is not None


def infer_categories(text: str) -> List[Tuple[str, int]]:
    folded = _fold(text)
    scored = []
    for cat, keys in CATEGORY_KEYS.items():
        hits = sum(1 for key in keys if _has_key(folded, key))
        if hits:
            scored.append((cat, hits))
    scored.sort(key=lambda pair: pair[1], reverse=True)
    return scored


def _haystack(item: Dict[str, str]) -> str:
    return _fold(" ".join([
        item["name"], item["cat"], item["desc"], item["wave"],
        item.get("cat_en", ""), item.get("desc_en", ""),
    ]))


def score_item(item: Dict[str, str], idea: str, audience: str, tone: str) -> Tuple[float, List[str]]:
    brief = " ".join(part for part in (idea, audience, tone) if part)
    hay = _haystack(item)
    reasons: List[str] = []
    score = 0.0

    hay_tokens = _tokens(hay)
    idea_tokens = _tokens(idea)
    overlap = _overlap(idea_tokens, hay_tokens)
    if overlap:
        score += 4.4 * len(set(overlap))
        reasons.append("coincide")

    expanded = []
    for tok in idea_tokens:
        expanded.extend(KEY_EXPAND.get(tok, []))
    expanded_hits = [key for key in expanded if _has_key(hay, key)]
    if expanded_hits:
        score += 5.5 * len(set(expanded_hits))
        reasons.append("coincide")

    item_cat = _fold(item["cat"])
    item_cat_en = _fold(item.get("cat_en", ""))
    inferred = infer_categories(brief)
    if inferred:
        top_cat, hits = inferred[0]
        top_fold = _fold(top_cat)
        if item_cat == top_fold or item_cat_en == top_fold:
            score += 12 + hits
            reasons.append("categoria")
        elif any(item_cat == _fold(cat) or item_cat_en == _fold(cat) for cat, _ in inferred[:3]):
            score += 5
            reasons.append("cercana")
        else:
            related = {_fold(cat) for cat in RELATED_CATS.get(top_cat, set())}
            if item_cat in related or item_cat_en in related:
                score += 2.4
                reasons.append("cercana")

    for cat, keys in CATEGORY_KEYS.items():
        cat_fold = _fold(cat)
        if item_cat != cat_fold and item_cat_en != cat_fold:
            continue
        if any(_has_key(_fold(brief), key) for key in keys):
            score += 8
            if "categoria" not in reasons:
                reasons.append("categoria")

    if audience:
        aud_overlap = _overlap(_tokens(audience), hay_tokens)
        if aud_overlap:
            score += 2.0 * len(set(aud_overlap))
            reasons.append("publico")

    tone_key = _fold(tone).strip()
    if tone_key in TONE_KEYS:
        if any(_has_key(hay, key) for key in TONE_KEYS[tone_key]):
            score += 4
            reasons.append("tono")
        tone_cats = {_fold(cat) for cat in TONE_CATS.get(tone_key, set())}
        if item_cat in tone_cats or item_cat_en in tone_cats:
            score += 3
            reasons.append("tono")

    return score, reasons


def _reason_text(item: Dict[str, str], reasons: List[str], lang: str, best: bool) -> str:
    cat = item["cat_en"] if lang == "en" else item["cat"]
    desc = item["desc_en"] if lang == "en" else item["desc"]
    if lang == "en":
        if best:
            lead = "Best fit for your idea."
        elif "categoria" in reasons:
            lead = f"Same kind of page: {cat}."
        elif "cercana" in reasons:
            lead = f"A nearby option in {cat}."
        elif "tono" in reasons:
            lead = "Matches the tone you asked for."
        else:
            lead = f"A close alternative in {cat}."
        return f"{lead} {desc}"
    if best:
        lead = "La más indicada para tu idea."
    elif "categoria" in reasons:
        lead = f"Misma clase de página: {cat}."
    elif "cercana" in reasons:
        lead = f"Una opción cercana en {cat}."
    elif "tono" in reasons:
        lead = "Encaja con el tono que pediste."
    else:
        lead = f"Una alternativa cercana en {cat}."
    return f"{lead} {desc}"


def _diversify(ranked: List[Dict[str, Any]], limit: int = 5) -> List[Dict[str, Any]]:
    if not ranked:
        return []
    positive = [row for row in ranked if row["score"] > 0]
    pool = positive or ranked
    picked = [pool[0]]
    used = {pool[0]["item"]["cat"]}
    rest = pool[1:]
    while len(picked) < limit and rest:
        best_score = rest[0]["score"]
        choice = None
        for candidate in rest:
            if candidate["item"]["cat"] not in used and candidate["score"] >= best_score * 0.72:
                choice = candidate
                break
        if choice is None:
            choice = rest[0]
        picked.append(choice)
        used.add(choice["item"]["cat"])
        rest = [row for row in rest if row["item"]["slug"] != choice["item"]["slug"]]
    if len(picked) < limit:
        taken = {row["item"]["slug"] for row in picked}
        for row in ranked:
            if row["item"]["slug"] in taken:
                continue
            picked.append(row)
            if len(picked) >= limit:
                break
    return picked[:limit]


def _try_recommender(idea: str, audience: str, tone: str, catalog_slugs: set) -> List[str]:
    try:
        from recommender import recommend_designs
    except Exception:
        return []
    inferred = infer_categories(" ".join(part for part in (idea, audience, tone) if part))
    sector = SECTOR_FOR_CAT.get(inferred[0][0], inferred[0][0] if inferred else "")
    try:
        result = recommend_designs(
            description=idea,
            sector=sector,
            target_audience=audience,
            visual_identity=tone,
            scope="pages",
            top_k=40,
        )
    except Exception:
        return []
    slugs = []
    for row in (result.get("recommendations") or []) + (result.get("alternatives") or []):
        prompt = row.get("prompt") or {}
        slug = prompt.get("preview_slug") or ""
        if slug in catalog_slugs and slug not in slugs:
            slugs.append(slug)
        if len(slugs) >= 12:
            break
    return slugs


def propose_pages(idea: str, audience: str = "", tone: str = "", lang: str = "es") -> Dict[str, Any]:
    idea = (idea or "").strip()
    audience = (audience or "").strip()
    tone = (tone or "").strip()
    lang = "en" if lang == "en" else "es"
    if brief_is_short(idea):
        message = (
            "Tell a bit more: what the project sells or does, and who it is for."
            if lang == "en"
            else "Cuenta un poco más: qué vende o hace el proyecto, y para quién es."
        )
        return {"ok": False, "error": message, "picks": []}

    catalog = load_catalog()
    by_slug = {item["slug"]: item for item in catalog}
    ranked = []
    for item in catalog:
        score, reasons = score_item(item, idea, audience, tone)
        ranked.append({"item": item, "score": score, "reasons": reasons})
    ranked.sort(key=lambda row: (row["score"], len(row["reasons"]), row["item"]["name"]), reverse=True)

    source = "catalog"
    refined = _try_recommender(idea, audience, tone, set(by_slug))
    if refined:
        source = "recommender"
        inferred = infer_categories(" ".join(part for part in (idea, audience, tone) if part))
        top_fold = _fold(inferred[0][0]) if inferred else ""
        boost = 3.2
        for slug in refined:
            for row in ranked:
                item_fold = _fold(row["item"]["cat"])
                item_en = _fold(row["item"].get("cat_en", ""))
                same_kind = not top_fold or item_fold == top_fold or item_en == top_fold
                if row["item"]["slug"] == slug and row["score"] > 0 and same_kind:
                    row["score"] += boost
                    row["reasons"].append("recomendador")
                    break
            boost = max(1.0, boost - 0.3)
        ranked.sort(key=lambda row: (row["score"], len(row["reasons"]), row["item"]["name"]), reverse=True)

    chosen = _diversify(ranked, 5)
    picks = []
    for index, row in enumerate(chosen):
        item = row["item"]
        picks.append({
            "slug": item["slug"],
            "name": item["name"],
            "wave": item["wave"],
            "cat": item["cat_en"] if lang == "en" else item["cat"],
            "desc": item["desc_en"] if lang == "en" else item["desc"],
            "reason": _reason_text(item, row["reasons"], lang, index == 0),
            "best": index == 0,
            "score": round(row["score"], 2),
        })
    return {"ok": True, "source": source, "picks": picks}
