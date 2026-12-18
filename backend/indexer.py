import datetime
import glob
import hashlib
import json
import os
import re
from db import PROMPTS_ROOT, get_conn, init_db

TECH_PATTERNS = [
    ("React", r"\breact\b"),
    ("TypeScript", r"\btypescript\b|\.tsx\b"),
    ("Tailwind CSS", r"\btailwind\b"),
    ("Three.js / WebGL", r"three\.js|webgl|glsl|shader|PerspectiveCamera"),
    ("HTML5 Canvas", r"<canvas|\bcanvas\b|getContext\(['\"]2d"),
    ("Framer Motion", r"framer-motion|motion/react|AnimatePresence"),
    ("Vite", r"\bvite\b"),
    ("Lenis Smooth Scroll", r"\blenis\b"),
    ("GSAP", r"\bgsap\b|ScrollTrigger"),
    ("Lucide Icons", r"lucide-react|lucide"),
    ("Vanilla HTML/CSS/JS", r"plain html|single html file|single `index\.html`|no framework"),
]

COMPONENT_PATTERNS = [
    ("Navbar", r"\bnavbar\b|<header|<nav\b|navigation bar"),
    ("Hero", r"\bhero\b|<h1\b"),
    ("Bento / Feature Grid", r"\bbento\b|feature[s]? grid|3 columns|grid-cols-3"),
    ("Modal / Dialog", r"\bmodal\b|role=\"dialog\"|drawer"),
    ("Carousel / Slider", r"\bcarousel\b|\bslider\b|marquee"),
    ("Pricing", r"\bpricing\b|plan[s]?\b|tier"),
    ("FAQ Accordion", r"\bfaq\b|accordion"),
    ("Testimonials", r"testimonial|review"),
    ("Form / Auth", r"<form\b|\blogin\b|sign up|waitlist|contact"),
    ("Footer", r"\bfooter\b|<footer"),
    ("Dashboard / Metrics", r"\bdashboard\b|telemetry|chart|dial|widget"),
    ("3D / Product Configurator", r"configurator|360°|turntable|dollhouse|try-on"),
]

TYPOGRAPHY_PATTERNS = [
    ("Inter Tight", r"Inter Tight"),
    ("Inter", r"\bInter\b"),
    ("Plus Jakarta Sans", r"Plus Jakarta Sans"),
    ("JetBrains Mono", r"JetBrains Mono"),
    ("Space Grotesk", r"Space Grotesk"),
    ("Helvetica Neue", r"Helvetica"),
    ("Playfair Display", r"Playfair Display"),
    ("Syne", r"\bSyne\b"),
    ("Nunito", r"\bNunito\b"),
    ("Figtree", r"\bFigtree\b"),
    ("Editorial Serif", r"\bserif\b|Georgia|Cormorant|Instrument Serif"),
]

STYLE_PATTERNS = [
    ("Liquid Glass", r"liquid-glass|backdrop-filter|backdrop-blur|frosted"),
    ("Dark Luxury", r"#0[0-9a-f]{5}|near-black|dark mode|obsidian|bg-black"),
    ("3D Interactive", r"three\.js|webgl|3d|turntable|dollhouse|orbit"),
    ("Editorial", r"editorial|magazine|serif|lookbook"),
    ("Minimalist", r"minimal|clean|whitespace|monochrome"),
    ("Futuristic / AI", r"cyber|quantum|neural|glow|neon|futurist"),
    ("Clean Light", r"#fff|#ffffff|bg-white|cream|paper"),
]

ANIMATION_PATTERNS = [
    ("Scroll-Scrubbing", r"scroll-scrub|scrubbed by|scrollYProgress|useScroll|mp4box"),
    ("Cursor-Tracking", r"mousemove|cursor-track|pointermove|parallax"),
    ("3D / WebGL Motion", r"three\.js|webgl|requestAnimationFrame|shader"),
    ("Stagger Reveal", r"stagger|IntersectionObserver|fade-up|fade in"),
    ("Typewriter", r"typewriter|blink"),
    ("Hover Micro-interactions", r"hover:|transition-transform|scale\("),
]

DEP_PATTERNS = [
    ("react", r"\breact\b"),
    ("tailwindcss", r"\btailwind"),
    ("framer-motion / motion", r"framer-motion|motion/react"),
    ("lucide-react", r"lucide-react"),
    ("three", r"three\.js|from ['\"]three['\"]"),
    ("lenis", r"\blenis\b"),
    ("mp4box.js", r"mp4box"),
    ("gsap", r"\bgsap\b"),
]

CATEGORY_NORMALIZE = [
    ("Restaurantes & Gastronomía", r"food|restaurant|drink|bakery|burger|matcha|tea|coffee|gelato"),
    ("E-Commerce & Moda", r"e-?commerce|stores|fashion|shop|clothing|eyewear|wearables|sneaker|toy|candle"),
    ("Inmobiliaria & Arquitectura", r"real estate|architecture|penthouse|homes|cliff|tower"),
    ("SaaS & Tecnología", r"saas|tech|software|security|creator|data|authentication|login|developer"),
    ("IA & Automatización", r"\bai\b|agent|llm|automation|neural|prompt"),
    ("Salud & Bienestar", r"health|wellness|dental|clinic|biotech|medical|mental"),
    ("Finanzas & Fintech", r"finance|fintech|crypto|trading|bank|usd|defi"),
    ("Portafolios & Creativos", r"portfolio|photography|typography|editorial|gallery"),
    ("Agencias & Estudios", r"agency|creative|studio|legal|consulting"),
    ("Viajes & Hospitalidad", r"travel|hotel|hospitality|safari|hiking|aviation"),
    ("3D & Experiencias Interactivas", r"3d|interactive|gaming|loader|entertainment"),
    ("Dashboards & Apps", r"dashboard|app"),
    ("Secciones UI", r"ui section|/sections"),
    ("Academy Tutorials", r"academy"),
]


def match_labels(patterns, text):
    found = []
    for label, rx in patterns:
        if re.search(rx, text, re.I):
            found.append(label)
    return found


def normalize_primary_category(raw_cat: str, collection: str) -> str:
    if collection == "02-dashboards-apps":
        return "Dashboards & Apps"
    if collection == "03-sections":
        return "Secciones UI"
    if collection == "04-academy":
        return "Academy Tutorials"
    for norm, rx in CATEGORY_NORMALIZE:
        if re.search(rx, raw_cat, re.I):
            return norm
    return "Websites & Landing Pages"


def classify_resource_type(collection: str, name: str, raw_cat: str, body: str) -> str:
    """Classify into one of the 7 canonical Phase 02 resource types."""
    combined = f"{name} {raw_cat}".lower()
    body_low = body[:2500].lower()

    if collection == "04-academy":
        return "Tutorial"

    if collection == "02-dashboards-apps":
        if re.search(r"dashboard|analytics|telemetry|metrics|admin|monitor|crm|finance|tracker", combined + " " + body_low):
            return "Dashboard"
        return "Aplicación"

    if collection == "03-sections":
        if re.search(r"\bhero\b|above the fold|hero section|hero header", combined + " " + body_low[:800]):
            return "Hero section"
        return "Componente UI"

    # 01-sites: distinguish Dashboard / Aplicación / Hero section / Landing page / Sitio completo
    if re.search(r"\bdashboard\b", combined):
        return "Dashboard"
    if re.search(r"\b(app|builder|editor|configurator|calculator|studio|terminal|chat|workspace)\b", combined):
        return "Aplicación"
    if re.search(r"\bhero\b", combined) and len(body) < 3500:
        return "Hero section"
    if re.search(r"landing|waitlist|launch|saas|startup|product|coming soon|single[- ]page", combined + " " + body_low[:900]):
        return "Landing page"
    return "Sitio completo"


def extract_colors(text: str):
    raw = re.findall(r"#[0-9a-fA-F]{6}\b", text)
    seen = []
    for c in raw:
        cu = c.upper()
        if cu not in seen:
            seen.append(cu)
        if len(seen) >= 6:
            break
    return seen if seen else ["#05060A", "#0B0F1A", "#22D3EE", "#FFFFFF"]


def parse_prompt_file(abs_path: str) -> dict:
    rel_path = os.path.relpath(abs_path, PROMPTS_ROOT).replace("\\", "/")
    collection = rel_path.split("/")[0]
    base_name = os.path.splitext(os.path.basename(abs_path))[0]
    prompt_id = f"{collection}__{base_name}"

    with open(abs_path, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()

    m_name = re.search(r"\*\*Nombre\*\*\s*\|\s*(.+?)\s*\|", content)
    m_cat = re.search(r"\*\*Categoría / Tema\*\*\s*\|\s*(.+?)\s*\|", content)
    m_url = re.search(r"\*\*URL Original\*\*\s*\|\s*(.+?)\s*\|", content)
    m_len = re.search(r"\*\*Longitud del Prompt\*\*\s*\|\s*([\d,]+)", content)
    m_desc = re.search(r"## Descripción\s+(.+?)\s+---", content, re.S)

    name = m_name.group(1).strip() if m_name else base_name
    raw_cat = m_cat.group(1).strip() if m_cat else collection
    all_cats = [c.strip() for c in raw_cat.split(",") if c.strip()]
    primary_cat = normalize_primary_category(raw_cat, collection)
    source_url = m_url.group(1).strip() if m_url else "https://motionsites.ai/"
    prompt_len = int(m_len.group(1).replace(",", "")) if m_len else len(content)
    description = re.sub(r"\s+", " ", m_desc.group(1)).strip()[:320] if m_desc else f"Especificación indexada de {name}."

    body_idx = content.find("## Copy Prompt")
    body = content[body_idx:] if body_idx != -1 else content
    norm_body = re.sub(r"\s+", " ", body.strip().lower())
    content_hash = hashlib.sha256(norm_body.encode("utf-8", errors="ignore")).hexdigest()[:16]

    resource_type = classify_resource_type(collection, name, raw_cat, body)
    technologies = match_labels(TECH_PATTERNS, body) or ["HTML/CSS/JS"]
    visual_components = match_labels(COMPONENT_PATTERNS, body) or ["Hero", "Layout"]
    colors = extract_colors(body)
    typography = match_labels(TYPOGRAPHY_PATTERNS, body) or ["System Sans"]
    style = match_labels(STYLE_PATTERNS, body) or ["Modern Editorial"]
    animations = match_labels(ANIMATION_PATTERNS, body) or ["CSS Transitions"]
    dependencies = match_labels(DEP_PATTERNS, body) or ["Ninguna (standalone)"]

    has_external_media = bool(re.search(r"cloudfront\.net|images\.higgs\.ai|pexels\.com|figma\.site", body, re.I))
    provenance = (
        "Uso interno privado (MotionSites.ai). Autorizado para construir proyectos propios; "
        "prohibida la redistribución del texto original del prompt."
        + (" Contiene referencias a medios externos que NO deben reutilizarse sin licencia propia." if has_external_media else "")
    )

    return {
        "id": prompt_id,
        "name": name,
        "collection": collection,
        "category": primary_cat,
        "resource_type": resource_type,
        "content_hash": content_hash,
        "all_categories_json": json.dumps(all_cats, ensure_ascii=False),
        "source_file": rel_path,
        "source_url": source_url,
        "prompt_length": prompt_len,
        "description": description,
        "technologies_json": json.dumps(technologies, ensure_ascii=False),
        "visual_components_json": json.dumps(visual_components, ensure_ascii=False),
        "colors_json": json.dumps(colors, ensure_ascii=False),
        "typography_json": json.dumps(typography, ensure_ascii=False),
        "style_json": json.dumps(style, ensure_ascii=False),
        "animations_json": json.dumps(animations, ensure_ascii=False),
        "dependencies_json": json.dumps(dependencies, ensure_ascii=False),
        "provenance_and_rights": provenance,
    }


def index_all_prompts() -> dict:
    init_db()
    conn = get_conn()
    cur = conn.cursor()

    existing = {}
    for row in cur.execute("SELECT id, generation_status, preview_slug, thumbnail_url FROM prompts"):
        existing[row["id"]] = (row["generation_status"], row["preview_slug"], row["thumbnail_url"])

    md_files = sorted(glob.glob(os.path.join(PROMPTS_ROOT, "**", "*.md"), recursive=True))
    now = datetime.datetime.now(datetime.timezone.utc).isoformat()
    by_collection = {}
    by_category = {}
    by_resource_type = {}
    seen_hashes = {}
    seen_names = {}
    duplicates_found = 0

    for path in md_files:
        rec = parse_prompt_file(path)
        prev_status, prev_slug, prev_thumb = existing.get(rec["id"], ("indexed", None, None))

        # Duplicate detection by content_hash OR normalized (name + source_url)
        dup_of = None
        h = rec["content_hash"]
        name_key = re.sub(r"[^a-z0-9]+", "", rec["name"].lower())
        if h in seen_hashes:
            dup_of = seen_hashes[h]
            duplicates_found += 1
        elif name_key and name_key in seen_names and seen_names[name_key][1] == rec["source_url"]:
            dup_of = seen_names[name_key][0]
            duplicates_found += 1
        else:
            seen_hashes[h] = rec["id"]
            if name_key:
                seen_names[name_key] = (rec["id"], rec["source_url"])

        by_collection[rec["collection"]] = by_collection.get(rec["collection"], 0) + 1
        by_category[rec["category"]] = by_category.get(rec["category"], 0) + 1
        by_resource_type[rec["resource_type"]] = by_resource_type.get(rec["resource_type"], 0) + 1

        cur.execute(
            """
            INSERT INTO prompts (
                id, name, collection, category, resource_type, content_hash, duplicate_of,
                all_categories_json, source_file, source_url,
                prompt_length, description, technologies_json, visual_components_json, colors_json,
                typography_json, style_json, animations_json, dependencies_json,
                generation_status, provenance_and_rights, preview_slug, thumbnail_url, indexed_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(id) DO UPDATE SET
                name=excluded.name,
                collection=excluded.collection,
                category=excluded.category,
                resource_type=excluded.resource_type,
                content_hash=excluded.content_hash,
                duplicate_of=excluded.duplicate_of,
                all_categories_json=excluded.all_categories_json,
                source_file=excluded.source_file,
                source_url=excluded.source_url,
                prompt_length=excluded.prompt_length,
                description=excluded.description,
                technologies_json=excluded.technologies_json,
                visual_components_json=excluded.visual_components_json,
                colors_json=excluded.colors_json,
                typography_json=excluded.typography_json,
                style_json=excluded.style_json,
                animations_json=excluded.animations_json,
                dependencies_json=excluded.dependencies_json,
                provenance_and_rights=excluded.provenance_and_rights,
                indexed_at=excluded.indexed_at
            """,
            (
                rec["id"], rec["name"], rec["collection"], rec["category"],
                rec["resource_type"], rec["content_hash"], dup_of,
                rec["all_categories_json"], rec["source_file"], rec["source_url"],
                rec["prompt_length"], rec["description"], rec["technologies_json"],
                rec["visual_components_json"], rec["colors_json"], rec["typography_json"],
                rec["style_json"], rec["animations_json"], rec["dependencies_json"],
                prev_status, rec["provenance_and_rights"], prev_slug, prev_thumb, now,
            ),
        )

    conn.commit()
    conn.close()
    return {
        "total_indexed": len(md_files),
        "duplicates_found": duplicates_found,
        "by_collection": by_collection,
        "by_category": by_category,
        "by_resource_type": by_resource_type,
    }


if __name__ == "__main__":
    res = index_all_prompts()
    print(json.dumps(res, ensure_ascii=False, indent=2))
