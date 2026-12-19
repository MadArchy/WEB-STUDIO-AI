import copy
import datetime
import html as html_lib
import json
import os
import re
import time
from typing import Any, Dict, List, Optional, Tuple

from ai_editor import _save_new_version, ensure_initial_version, list_project_versions
from content_safety import (
    ALLOWED_ANIMATION,
    ContentRejected,
    normalize_tokens,
    sanitize_color,
    sanitize_font_stack,
    sanitize_canvas_mode,
    sanitize_href,
    sanitize_logo_data_uri,
    sanitize_section_order,
)
from db import GENERATED_DIR, get_conn, init_db
from generator import register_generated_project, slugify
from pathsafe import ensure_dir, project_file, validate_slug

COMPONENT_SLOTS = [
    "navbar",
    "hero",
    "typography",
    "colors",
    "layout",
    "services",
    "cards",
    "galleries",
    "forms",
    "animations",
    "footer",
]


def _esc(val: Any) -> str:
    return html_lib.escape(str(val or ""))


def _extract_css_var(css: str, var_name: str) -> Optional[str]:
    m = re.search(rf"--{re.escape(var_name)}\s*:\s*([^;}}\n]+)", css, re.I)
    return m.group(1).strip() if m else None


def extract_components_from_project(slug: str) -> Dict[str, Any]:
    """
    Inspect the real executable HTML/CSS/JS of a catalog project and identify the 11
    component slots, distinguishing `extracted_from_code` vs `requires_new_implementation`.
    """
    init_db()
    index_path = project_file(validate_slug(slug), "index.html")
    if not os.path.exists(index_path):
        raise ValueError(f"Executable project not found: {slug}")

    raw_html = open(index_path, "r", encoding="utf-8", errors="ignore").read()
    style_blocks = re.findall(r"<style[^>]*>(.*?)</style>", raw_html, re.S | re.I)
    script_blocks = re.findall(r"<script[^>]*>(.*?)</script>", raw_html, re.S | re.I)
    css_text = "\n".join(style_blocks)
    js_text = "\n".join(script_blocks)

    conn = get_conn()
    proj = conn.execute("SELECT * FROM projects WHERE slug = ?", (slug,)).fetchone()
    prompt_row = (
        conn.execute("SELECT * FROM prompts WHERE preview_slug = ?", (slug,)).fetchone()
        if proj
        else None
    )
    conn.close()

    quality_status = (
        (proj["quality_status"] if proj and "quality_status" in proj.keys() else None)
        or (prompt_row["quality_status"] if prompt_row and "quality_status" in prompt_row.keys() else "technically_approved")
    )
    name = proj["name"] if proj else slug
    category = proj["industry"] if proj else "General"
    resource_type = prompt_row["resource_type"] if prompt_row else "Sitio completo"
    prompt_id = proj["source_prompt_id"] if proj else None
    technologies = json.loads(prompt_row["technologies_json"]) if prompt_row else ["HTML/CSS/JS"]

    # Extract real tokens from CSS
    bg = _extract_css_var(css_text, "bg") or "#05060A"
    surface = _extract_css_var(css_text, "surface") or "#0B0F1A"
    accent = _extract_css_var(css_text, "accent") or "#22D3EE"
    text_c = _extract_css_var(css_text, "text") or "#F8FAFC"
    muted_c = _extract_css_var(css_text, "muted") or "#94A3B8"
    is_light = bg.upper().startswith(("#F", "#E", "#D", "#FFF"))

    fonts_found = list(
        dict.fromkeys(
            m.strip(" '\"")
            for m in re.findall(r"font-family\s*:\s*([^;}\n]+)", css_text, re.I)
        )
    )[:3]

    # Detect actual presence of each of the 11 slots in executable code
    has_header = bool(re.search(r"<header\b|<nav\b", raw_html, re.I))
    has_hero = bool(re.search(r"<h1\b|class=\"[^\"]*hero", raw_html, re.I))
    has_grid = bool(re.search(r"display\s*:\s*grid|grid-template-columns", css_text, re.I))
    has_cards = bool(re.search(r"<article\b|class=\"[^\"]*(card|prod|bcard|case|tile|mcard|kpi)", raw_html, re.I))
    has_services = bool(re.search(r"servicios|services|capabilities|offerings|modules|features|prácticas", raw_html, re.I))
    has_gallery = bool(re.search(r"gallery|galería|lookbook|prod|case|swatch|carousel|bento|grid-ec|asym", raw_html, re.I))
    has_form = bool(re.search(r"<form\b|<input\b|<textarea\b", raw_html, re.I))
    has_canvas_or_anim = bool(re.search(r"<canvas\b|requestAnimationFrame|@keyframes|transition\s*:", raw_html, re.I))
    has_footer = bool(re.search(r"<footer\b", raw_html, re.I))

    canvas_mode_m = re.search(r'data-motion="([a-z0-9]+)"', raw_html, re.I)
    canvas_mode = canvas_mode_m.group(1) if canvas_mode_m else ("interactive_sliders" if "input[type=range]" in css_text else "orbital")

    def slot_info(slot_id: str, present: bool, summary: str, css_deps: List[str], js_deps: List[str], snippet: str = ""):
        return {
            "slot": slot_id,
            "extraction_status": "extracted_from_code" if present else "requires_new_implementation",
            "origin_slug": slug,
            "origin_name": name,
            "summary": summary,
            "css_dependencies": css_deps if present else [],
            "js_dependencies": js_deps if present else [],
            "snippet_preview": snippet[:220],
        }

    h1_m = re.search(r"<h1[^>]*>(.*?)</h1>", raw_html, re.S | re.I)
    h1_sample = re.sub(r"<[^>]+>", "", h1_m.group(1)).strip() if h1_m else name

    components = {
        "navbar": slot_info(
            "navbar", has_header,
            "Barra de navegación sticky con backdrop-filter" if has_header else "Sin barra de navegación dedicada; requiere implementación original",
            ["header", ".nav", "backdrop-filter"], ["mobile-drawer" if "menuToggle" in raw_html else "filter-buttons" if "data-f" in raw_html else "none"],
            "header.sticky + brand + links/controls",
        ),
        "hero": slot_info(
            "hero", has_hero,
            f"Portada ejecutable detectada ('{h1_sample[:40]}')" if has_hero else "Sin sección Hero dedicada",
            [".hero", "clamp() display typography", "radial-gradient"], ["canvas-loop" if "<canvas" in raw_html else "none"],
            f"<h1>{h1_sample[:60]}</h1>",
        ),
        "typography": slot_info(
            "typography", bool(fonts_found),
            f"Fuentes extraídas: {', '.join(fonts_found[:2])}" if fonts_found else "Tipografía system-ui",
            ["font-family", "letter-spacing", "clamp()"], [],
            fonts_found[0] if fonts_found else "Inter, system-ui, sans-serif",
        ),
        "colors": slot_info(
            "colors", True,
            f"Tema {'Claro' if is_light else 'Oscuro'}: bg={bg}, surface={surface}, accent={accent}",
            [":root --bg", "--surface", "--accent", "--text", "--muted"], [],
            f"--bg:{bg}; --surface:{surface}; --accent:{accent}; --text:{text_c};",
        ),
        "layout": slot_info(
            "layout", has_grid,
            "Arquitectura CSS Grid responsive multi-breakpoint" if has_grid else "Layout lineal simple",
            ["display:grid", "@media responsive breakpoints"], [],
            "grid-template-columns + responsive media queries",
        ),
        "services": slot_info(
            "services", has_services,
            "Bloque de servicios / capacidades estructurado" if has_services else "No contiene sección de servicios; se implementará a medida",
            [".grid", ".card", ".bento"], ["tab-filter" if "data-t" in raw_html else "none"],
        ),
        "cards": slot_info(
            "cards", has_cards,
            "Tarjetas interactivas con hover y bordes translúcidos" if has_cards else "Sin tarjetas reutilizables; requiere implementación original",
            [".card/.prod/.bcard/.case", "border-radius", "hover transform"], ["card-selection" if ".tile" in raw_html else "add-to-bag" if "add-bag" in raw_html else "none"],
        ),
        "galleries": slot_info(
            "galleries", has_gallery,
            "Galería / showcase de catálogo o casos con filtros" if has_gallery else "Sin galería dedicada; requiere implementación original",
            [".grid-ec/.asym/.bento", "aspect-ratio/swatch"], ["category-filter" if "data-f" in raw_html or "data-filter" in raw_html else "none"],
        ),
        "forms": slot_info(
            "forms", has_form,
            "Formulario o controles de entrada detectados" if has_form else "Sin formulario en el origen; requiere implementación original",
            [".field", "input/select/textarea"], ["form-validation" if "submit" in js_text else "input-filter" if "input" in js_text else "none"],
        ),
        "animations": slot_info(
            "animations", has_canvas_or_anim,
            f"Animación Canvas/CSS detectada (modo: {canvas_mode})" if has_canvas_or_anim else "Sin animaciones activas",
            ["transition", "backdrop-filter"], ["requestAnimationFrame" if "requestAnimationFrame" in js_text else "css-transitions"],
            f"canvas_motion={canvas_mode}",
        ),
        "footer": slot_info(
            "footer", has_footer,
            "Pie de página estructurado detectado" if has_footer else "Sin footer dedicado; requiere implementación original",
            ["footer", "border-top"], [],
        ),
    }

    return {
        "slug": slug,
        "name": name,
        "category": category,
        "resource_type": resource_type,
        "source_prompt_id": prompt_id,
        "quality_status": quality_status,
        "technologies": technologies,
        "preview_url": f"/previews/{slug}/index.html",
        "thumbnail_url": f"/thumbnails/{slug}.png",
        "tokens": {
            "bg": bg,
            "surface": surface,
            "accent": accent,
            "text": text_c,
            "muted": muted_c,
            "is_light": is_light,
            "heading_font": fonts_found[0] if fonts_found else "'Inter Tight', Inter, system-ui, sans-serif",
            "body_font": "Inter, system-ui, sans-serif",
            "canvas_mode": canvas_mode,
        },
        "components": components,
        "has_js": len(js_text.strip()) > 10,
        "html_bytes": len(raw_html),
    }


def analyze_compatibility(reference_slugs: List[str], component_map: Dict[str, str]) -> Dict[str, Any]:
    """
    Detect incompatibilities across selected references (theme polarity clashes,
    missing extracted slots, specialized WebGL/3D media warnings) and compute resolutions.
    """
    inspected = {}
    for s in reference_slugs[:5]:
        inspected[s] = extract_components_from_project(s)

    issues = []
    resolutions = []
    specialized_media_refs = []

    polarities = {s: info["tokens"]["is_light"] for s, info in inspected.items()}
    if len(set(polarities.values())) > 1:
        color_src = component_map.get("colors") or reference_slugs[0]
        target_pol = "Claro" if inspected[color_src]["tokens"]["is_light"] else "Oscuro"
        issues.append("Incompatibilidad de polaridad cromática: mezcla de referencias en tema claro y tema oscuro.")
        resolutions.append(f"Sistema visual unificado sobre polaridad '{target_pol}' heredada de '{inspected[color_src]['name']}' mediante tokens CSS :root normalizados.")

    fonts_used = {info["tokens"]["heading_font"] for info in inspected.values()}
    if len(fonts_used) > 1:
        typo_src = component_map.get("typography") or reference_slugs[0]
        issues.append("Múltiples familias tipográficas en conflicto entre las referencias seleccionadas.")
        resolutions.append(f"Jerarquía tipográfica unificada con '{inspected[typo_src]['tokens']['heading_font']}' (origen: {inspected[typo_src]['name']}).")

    for s, info in inspected.items():
        if info["quality_status"] in ("pending_specialized_media", "pending_human_review"):
            specialized_media_refs.append({"slug": s, "name": info["name"], "quality_status": info["quality_status"]})
            resolutions.append(f"Referencia '{info['name']}' marcada como '{info['quality_status']}': se sustituye WebGL/video propietario por escenario Canvas interactivo propio con controles en vivo.")

    for slot, src_slug in component_map.items():
        if src_slug in inspected:
            st = inspected[src_slug]["components"].get(slot, {}).get("extraction_status")
            if st == "requires_new_implementation":
                issues.append(f"El componente '{slot}' no existe en '{inspected[src_slug]['name']}'.")
                resolutions.append(f"El módulo '{slot}' se generará como implementación original adaptada al sistema visual unificado.")

    if not resolutions:
        resolutions.append("Todas las referencias seleccionadas son compatibles en polaridad, tipografía y estructura modular.")

    return {
        "inspected": inspected,
        "issues": issues,
        "resolutions": resolutions,
        "specialized_media_refs": specialized_media_refs,
    }


def _render_composed_html(state: Dict[str, Any]) -> Tuple[str, Dict[str, str]]:
    """Assemble the unified, modular, responsive, accessible HTML from a composer state dict."""
    brand = state["company_name"]
    tagline = state["tagline"]
    sector = state["sector"]
    description = state["description"]
    services = state.get("services") or []
    products = state.get("products") or []
    cta_label = state.get("cta_label") or "Solicitar Propuesta"
    cta_href = state.get("cta_href") or "#contacto"
    logo_uri = state.get("logo_data_uri") or ""
    contact_email = state.get("contact_email") or ""
    contact_phone = state.get("contact_phone") or ""
    missing_fields = state.get("missing_fields") or []
    section_order = state.get("section_order") or ["hero", "services", "gallery", "references", "contact"]

    tokens = normalize_tokens(state["tokens"], strict=True)
    bg = tokens["bg"]
    surface = tokens["surface"]
    accent = tokens["accent"]
    text_c = tokens["text"]
    muted_c = tokens["muted"]
    is_light = tokens["is_light"]
    hfont = tokens["heading_font"]
    bfont = tokens.get("body_font", "Inter, system-ui, sans-serif")
    anim_level = state.get("animation_level", "cinematic")
    if anim_level not in ALLOWED_ANIMATION:
        raise ContentRejected("Nivel de animación no válido")
    canvas_mode = tokens.get("canvas_mode", "orbital")
    logo_uri = sanitize_logo_data_uri(state.get("logo_data_uri") or "")
    cta_href = sanitize_href(state.get("cta_href") or "#contacto")
    section_order = sanitize_section_order(section_order)
    border_c = "rgba(15,23,42,0.12)" if is_light else "rgba(255,255,255,0.10)"
    header_bg = "rgba(255,255,255,0.88)" if is_light else "rgba(5,8,15,0.86)"
    btn_txt = "#FFFFFF" if is_light else "#05060A"
    canvas_bg = "#EFF2F7" if is_light else "#050812"

    comp_trace = state.get("component_trace", {})

    # 01 Design System CSS
    mod_01_css = f"""/* Module 01: Unified Design System (Colors from {comp_trace.get('colors',{}).get('origin_name','Unified')}, Typography from {comp_trace.get('typography',{}).get('origin_name','Unified')}) */
:root {{
  --bg: {bg};
  --surface: {surface};
  --accent: {accent};
  --text: {text_c};
  --muted: {muted_c};
  --border: {border_c};
  --font-display: {hfont};
  --font-sans: {bfont};
}}
* {{ box-sizing: border-box; margin: 0; padding: 0; overflow-wrap: anywhere; }}
html {{ scroll-behavior: smooth; background: var(--bg); color: var(--text); font-family: var(--font-sans); }}
body {{ line-height: 1.6; overflow-x: hidden; background: radial-gradient(circle at 15% 0%, {accent}1A, transparent 42%), var(--bg); }}
:focus-visible {{ outline: 2px solid var(--accent); outline-offset: 3px; }}
.skip-link {{ position: absolute; left: -9999px; top: 8px; background: var(--accent); color: {btn_txt}; padding: 10px 16px; border-radius: 10px; font-weight: 700; z-index: 100; }}
.skip-link:focus {{ left: 16px; }}
.wrap {{ max-width: 1180px; margin: 0 auto; padding: 0 22px; }}
.eyebrow {{ display: inline-block; font-family: monospace; font-size: 11px; letter-spacing: 0.14em; text-transform: uppercase; color: var(--accent); }}
.section {{ padding: 76px 0; }}
.section-head {{ max-width: 720px; margin-bottom: 32px; }}
.section-head h2 {{ font-family: var(--font-display); font-size: clamp(1.7rem, 3vw, 2.45rem); line-height: 1.12; margin-top: 8px; }}
.section-head p {{ color: var(--muted); margin-top: 10px; font-size: 15px; }}
.btn {{ display: inline-flex; align-items: center; justify-content: center; gap: 8px; padding: 11px 20px; border-radius: 12px; font-size: 13px; font-weight: 700; text-decoration: none; cursor: pointer; border: 1px solid var(--border); background: rgba(127,127,127,0.08); color: var(--text); transition: transform 0.25s ease, border-color 0.25s ease; }}
.btn:hover {{ transform: translateY(-2px); border-color: var(--accent); }}
.btn-primary {{ background: var(--accent); color: {btn_txt}; border-color: transparent; }}
.site-header {{ position: sticky; top: 0; z-index: 50; background: {header_bg}; backdrop-filter: blur(18px); border-bottom: 1px solid var(--border); }}
.nav-row {{ display: flex; align-items: center; justify-content: space-between; min-height: 72px; gap: 14px; }}
.brand {{ display: inline-flex; align-items: center; gap: 10px; text-decoration: none; color: var(--text); font-family: var(--font-display); font-weight: 800; font-size: 17px; }}
.brand img {{ height: 34px; width: 34px; object-fit: contain; border-radius: 8px; }}
.brand-dot {{ width: 12px; height: 12px; border-radius: 99px; background: var(--accent); display: inline-block; }}
.nav-links {{ display: flex; gap: 20px; list-style: none; }}
.nav-links a {{ color: var(--muted); text-decoration: none; font-size: 13px; font-weight: 600; }}
.nav-links a:hover {{ color: var(--text); }}
.menu-btn {{ display: none; background: transparent; border: 1px solid var(--border); color: var(--text); padding: 8px 12px; border-radius: 10px; cursor: pointer; font-size: 13px; }}
.mobile-nav {{ display: none; padding: 14px 22px 18px; border-top: 1px solid var(--border); background: {header_bg}; }}
.mobile-nav.open {{ display: flex; flex-direction: column; gap: 10px; }}
.mobile-nav a {{ color: var(--text); text-decoration: none; font-size: 14px; }}
.hero {{ padding: 68px 0 54px; }}
.hero-grid {{ display: grid; grid-template-columns: 1.15fr 0.85fr; gap: 32px; align-items: center; }}
.hero h1 {{ font-family: var(--font-display); font-size: clamp(2.1rem, 4.3vw, 3.6rem); line-height: 1.06; letter-spacing: -0.03em; margin-top: 12px; }}
.hero-lead {{ color: var(--muted); font-size: 16px; margin-top: 16px; max-width: 600px; }}
.hero-cta {{ margin-top: 24px; display: flex; flex-wrap: wrap; gap: 10px; }}
.stage {{ background: var(--surface); border: 1px solid var(--border); border-radius: 24px; padding: 16px; }}
canvas {{ width: 100%; height: 300px; display: block; border-radius: 16px; background: {canvas_bg}; }}
.stage-ctrl {{ display: flex; justify-content: space-between; align-items: center; margin-top: 10px; font-family: monospace; font-size: 11px; color: var(--muted); gap: 8px; flex-wrap: wrap; }}
.grid-3 {{ display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 18px; }}
.grid-2 {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 18px; }}
.card {{ background: var(--surface); border: 1px solid var(--border); border-radius: 20px; padding: 24px; display: flex; flex-direction: column; justify-content: space-between; gap: 12px; transition: transform 0.3s ease, border-color 0.3s ease; }}
.card:hover {{ transform: translateY(-4px); border-color: var(--accent); }}
.card h3 {{ font-family: var(--font-display); font-size: 18px; }}
.card p {{ font-size: 14px; color: var(--muted); }}
.swatch-bar {{ height: 96px; border-radius: 12px; background: linear-gradient(135deg, {accent}33, var(--bg)); border: 1px solid var(--border); margin-bottom: 10px; }}
.filter-row {{ display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 20px; }}
.fbtn {{ background: transparent; border: 1px solid var(--border); color: var(--muted); padding: 7px 14px; border-radius: 99px; font-size: 12px; font-weight: 600; cursor: pointer; }}
.fbtn.active {{ background: var(--accent); color: {btn_txt}; border-color: transparent; }}
.form-grid {{ display: grid; grid-template-columns: 1fr 1.1fr; gap: 28px; align-items: start; }}
.field {{ display: flex; flex-direction: column; gap: 6px; margin-bottom: 12px; }}
.field label {{ font-size: 12px; font-weight: 600; }}
.field input, .field textarea {{ width: 100%; padding: 11px 14px; border-radius: 12px; border: 1px solid var(--border); background: var(--bg); color: var(--text); font-size: 14px; }}
.notice {{ margin-top: 14px; padding: 12px 14px; border-radius: 12px; border: 1px solid {accent}55; background: {accent}14; font-size: 13px; }}
.reveal {{ opacity: {'1' if anim_level == 'reduced' else '0'}; transform: {'none' if anim_level == 'reduced' else 'translateY(16px)'}; transition: opacity 0.55s ease, transform 0.55s ease; }}
.reveal.visible {{ opacity: 1; transform: none; }}
.site-footer {{ border-top: 1px solid var(--border); padding: 36px 0; margin-top: 32px; font-size: 13px; color: var(--muted); }}
.foot-row {{ display: flex; flex-wrap: wrap; justify-content: space-between; gap: 14px; align-items: center; }}
@media (prefers-reduced-motion: reduce) {{ .reveal {{ opacity: 1; transform: none; transition: none; }} }}
@media (max-width: 920px) {{ .hero-grid, .form-grid {{ grid-template-columns: 1fr; }} .grid-3 {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }} .nav-links, .nav-cta {{ display: none; }} .menu-btn {{ display: inline-flex; }} }}
@media (max-width: 580px) {{ .grid-3, .grid-2 {{ grid-template-columns: 1fr; }} .section {{ padding: 52px 0; }} canvas {{ height: 220px; }} }}
"""

    # 02 Navigation
    safe_logo = html_lib.escape(logo_uri, quote=True)
    brand_visual = f'<img src="{safe_logo}" alt="Logo {_esc(brand)}" />' if logo_uri else '<span class="brand-dot" aria-hidden="true"></span>'
    mod_02_nav = f"""<!-- Module 02: Navigation (Origin: {_esc(comp_trace.get('navbar',{}).get('origin_name','Unified'))}) -->
<a class="skip-link" href="#main-content">Saltar al contenido principal</a>
<header class="site-header">
  <div class="wrap nav-row">
    <a class="brand" href="#hero">{brand_visual}<span>{_esc(brand)}</span></a>
    <nav aria-label="Navegación principal">
      <ul class="nav-links">
        <li><a href="#servicios">Servicios</a></li>
        <li><a href="#galeria">Catálogo</a></li>
        <li><a href="#referencias">ADN Visual</a></li>
        <li><a href="#contacto">Contacto</a></li>
      </ul>
    </nav>
    <a class="btn btn-primary nav-cta" href="{html_lib.escape(cta_href, quote=True)}">{_esc(cta_label)}</a>
    <button type="button" class="menu-btn" id="menuBtn" aria-expanded="false" aria-controls="mobileNav">Menú</button>
  </div>
  <nav id="mobileNav" class="mobile-nav" aria-label="Menú móvil">
    <a href="#servicios">Servicios</a>
    <a href="#galeria">Catálogo</a>
    <a href="#referencias">ADN Visual</a>
    <a href="#contacto">{_esc(cta_label)}</a>
  </nav>
</header>"""

    # Optional reused own visual asset from Visual Asset Engine 2.0 (image, video, or 3D GLB model)
    hero_media_path = state.get("reused_asset_relpath") or ""
    hero_media_kind = state.get("reused_asset_kind") or ""
    hero_media_label = state.get("reused_asset_label") or ""
    hero_glb_bridge = state.get("reused_asset_glb_bridge") or ""
    if hero_media_path and hero_media_kind == "model_3d":
        stage_visual = (
            f'<canvas id="reusedGlbCanvas" width="500" height="300" style="width:100%;height:300px;border-radius:16px;display:block;background:{canvas_bg};" '
            f'aria-label="Modelo 3D GLB propio reutilizado para {_esc(brand)}"></canvas>'
            + (f'<script src="{_esc(hero_glb_bridge)}"></script>' if hero_glb_bridge else "")
            + '<script>(function(){const c=document.getElementById("reusedGlbCanvas"),m=window.__WS_GLB_MESH__;if(!c||!m)return;const g=c.getContext("webgl2")||c.getContext("webgl");if(!g)return;const vs="attribute vec3 aP;attribute vec3 aN;uniform float uT;uniform float uA;varying vec3 vN;void main(){float cs=cos(uT),sn=sin(uT);vec3 p=vec3(aP.x*cs-aP.z*sn,aP.y,aP.x*sn+aP.z*cs)*0.78;vN=vec3(aN.x*cs-aN.z*sn,aN.y,aN.x*sn+aN.z*cs);gl_Position=vec4(p.x/uA,p.y,p.z*0.3,1.0-p.z*0.25);}";const fs="precision mediump float;varying vec3 vN;void main(){vec3 n=normalize(vN);float d=max(dot(n,normalize(vec3(.5,.8,.7))),.18);float r=pow(1.0-abs(n.z),2.2);gl_FragColor=vec4(vec3(.12,.22,.34)*d+vec3(.20,.82,.92)*r,1.0);}";const mk=(t,s)=>{const sh=g.createShader(t);g.shaderSource(sh,s);g.compileShader(sh);return sh;};const pr=g.createProgram();g.attachShader(pr,mk(g.VERTEX_SHADER,vs));g.attachShader(pr,mk(g.FRAGMENT_SHADER,fs));g.linkProgram(pr);g.useProgram(pr);const bd=(a,k)=>{const b=g.createBuffer();g.bindBuffer(g.ARRAY_BUFFER,b);g.bufferData(g.ARRAY_BUFFER,new Float32Array(a),g.STATIC_DRAW);const l=g.getAttribLocation(pr,k);g.enableVertexAttribArray(l);g.vertexAttribPointer(l,3,g.FLOAT,false,0,0);};bd(m.positions,"aP");bd(m.normals,"aN");const ib=g.createBuffer();g.bindBuffer(g.ELEMENT_ARRAY_BUFFER,ib);g.bufferData(g.ELEMENT_ARRAY_BUFFER,new Uint16Array(m.indices),g.STATIC_DRAW);g.enable(g.DEPTH_TEST);const uT=g.getUniformLocation(pr,"uT"),uA=g.getUniformLocation(pr,"uA");const red=window.matchMedia("(prefers-reduced-motion: reduce)").matches;function f(t){g.viewport(0,0,c.width,c.height);g.clearColor(0.03,0.05,0.1,1);g.clear(g.COLOR_BUFFER_BIT|g.DEPTH_BUFFER_BIT);g.uniform1f(uT,red?0.4:t*0.0009);g.uniform1f(uA,c.width/Math.max(1,c.height));g.drawElements(g.TRIANGLES,m.indices.length,g.UNSIGNED_SHORT,0);requestAnimationFrame(f);}requestAnimationFrame(f);})();</script>'
        )
        stage_caption = f'MODELO 3D GLB REUTILIZADO: {_esc(hero_media_path)}'
    elif hero_media_path and hero_media_kind == "video":
        stage_visual = f'<video src="{_esc(hero_media_path)}" autoplay loop muted playsinline style="width:100%;height:300px;object-fit:cover;border-radius:16px;display:block;" aria-label="{_esc(hero_media_label or brand)}"></video>'
        stage_caption = f'ACTIVO PROPIO REUTILIZADO: {_esc(hero_media_label or hero_media_path)}'
    elif hero_media_path:
        stage_visual = f'<img src="{_esc(hero_media_path)}" alt="{_esc(hero_media_label or brand)}" style="width:100%;height:300px;object-fit:cover;border-radius:16px;display:block;" loading="lazy" />'
        stage_caption = f'ACTIVO PROPIO REUTILIZADO: {_esc(hero_media_label or hero_media_path)}'
    else:
        stage_visual = f'<canvas id="composerCanvas" width="500" height="300" data-motion="{_esc(canvas_mode)}" aria-label="Escenario visual interactivo de {_esc(brand)}"></canvas>'
        stage_caption = f'MOTOR VISUAL: {_esc(canvas_mode.upper())}'

    # 03 Hero
    mod_03_hero = f"""<!-- Module 03: Hero (Origin: {_esc(comp_trace.get('hero',{}).get('origin_name','Unified'))}) -->
<section id="hero" class="hero">
  <div class="wrap hero-grid">
    <div>
      <span class="eyebrow">{_esc(sector)}</span>
      <h1>{_esc(tagline)}</h1>
      <p class="hero-lead">{_esc(description)}</p>
      <div class="hero-cta">
        <a class="btn btn-primary" href="{_esc(cta_href)}">{_esc(cta_label)}</a>
        <a class="btn" href="#servicios">Explorar Soluciones</a>
      </div>
    </div>
    <div class="stage">
      {stage_visual}
      <div class="stage-ctrl">
        <span>{stage_caption}</span>
        <button type="button" class="fbtn" id="toggleMotionBtn">Cambiar Modo</button>
      </div>
    </div>
  </div>
</section>"""

    # 04 Services
    svc_list = services if services else ["Consultoría Estratégica", "Implementación Tecnológica", "Soporte Continuo"]
    svc_cards = "\n".join(
        f"""      <article class="card reveal">
        <div>
          <span class="eyebrow">0{i + 1}</span>
          <h3 style="margin-top:6px;">{_esc(s)}</h3>
          <p style="margin-top:8px;">Solución especializada de {_esc(brand)} orientada a resultados medibles en {_esc(sector)}.</p>
        </div>
      </article>"""
        for i, s in enumerate(svc_list[:6])
    )
    mod_04_services = f"""<!-- Module 04: Services (Origin: {_esc(comp_trace.get('services',{}).get('origin_name','Unified'))}) -->
<section id="servicios" class="section">
  <div class="wrap">
    <div class="section-head reveal">
      <span class="eyebrow">SERVICIOS Y CAPACIDADES</span>
      <h2>Arquitectura de soluciones de {_esc(brand)}</h2>
    </div>
    <div class="grid-3">
{svc_cards}
    </div>
  </div>
</section>"""

    # 05/06 Gallery & Catalog
    prod_list = products if products else [f"Solución {s}" for s in svc_list[:3]]
    prod_cards = "\n".join(
        f"""      <article class="card reveal g-item" data-group="{'core' if i % 2 == 0 else 'pro'}">
        <div class="swatch-bar" aria-hidden="true"></div>
        <h3>{_esc(p)}</h3>
        <p>Componente modular integrado para operaciones de {_esc(brand)}.</p>
      </article>"""
        for i, p in enumerate(prod_list[:6])
    )
    mod_05_gallery = f"""<!-- Module 05-06: Catalog & Gallery (Origin: {_esc(comp_trace.get('galleries',{}).get('origin_name','Unified'))}) -->
<section id="galeria" class="section">
  <div class="wrap">
    <div class="section-head reveal">
      <span class="eyebrow">CATÁLOGO Y GALERÍA</span>
      <h2>Líneas de producto y soluciones destacadas</h2>
    </div>
    <div class="filter-row" role="group" aria-label="Filtrar catálogo">
      <button type="button" class="fbtn active" data-g="all">Todos ({len(prod_list[:6])})</button>
      <button type="button" class="fbtn" data-g="core">Línea Base</button>
      <button type="button" class="fbtn" data-g="pro">Avanzada</button>
    </div>
    <div class="grid-3">
{prod_cards}
    </div>
  </div>
</section>"""

    # References traceability visual showcase
    ref_items = "\n".join(
        f"""      <article class="card reveal">
        <span class="eyebrow">{_esc(slot.upper())} · {_esc(info.get('extraction_status',''))}</span>
        <h3>{_esc(info.get('origin_name'))}</h3>
        <p>{_esc(info.get('summary'))}</p>
      </article>"""
        for slot, info in list(comp_trace.items())[:6]
    )
    mod_06_refs = f"""<!-- Module 06b: Visual DNA Traceability -->
<section id="referencias" class="section">
  <div class="wrap">
    <div class="section-head reveal">
      <span class="eyebrow">COMPOSICIÓN MODULAR · 5 REFERENCIAS</span>
      <h2>Componentes trazables integrados en este proyecto</h2>
    </div>
    <div class="grid-3">
{ref_items}
    </div>
  </div>
</section>"""

    # 08 Contact Form (honoring missing fields without inventing!)
    contact_lines = []
    if contact_email:
        contact_lines.append(f"Correo: {contact_email}")
    if contact_phone:
        contact_lines.append(f"Teléfono: {contact_phone}")
    contact_note = " · ".join(contact_lines) if contact_lines else "Canales directos pendientes de confirmación oficial por la empresa."
    missing_note = (
        f"Datos señalados como pendientes en la ingesta (no inventados): {', '.join(missing_fields[:4])}."
        if missing_fields
        else "Documentación empresarial verificada."
    )

    mod_08_forms = f"""<!-- Module 08: Contact Form (Origin: {_esc(comp_trace.get('forms',{}).get('origin_name','Unified'))}) -->
<section id="contacto" class="section">
  <div class="wrap form-grid">
    <div class="reveal">
      <span class="eyebrow">CONTACTO COMERCIAL</span>
      <h2 style="font-family:var(--font-display);font-size:clamp(1.7rem,3vw,2.4rem);margin-top:8px;">Converse con el equipo de {_esc(brand)}</h2>
      <p style="color:var(--muted);margin-top:12px;">{_esc(contact_note)}</p>
      <div class="notice" role="note">{_esc(missing_note)}</div>
    </div>
    <form id="leadForm" class="card reveal" novalidate>
      <div class="field"><label for="lName">Nombre completo *</label><input id="lName" type="text" required placeholder="Su nombre" /></div>
      <div class="field"><label for="lEmail">Correo corporativo *</label><input id="lEmail" type="email" required placeholder="nombre@empresa.com" /></div>
      <div class="field"><label for="lMsg">Mensaje *</label><textarea id="lMsg" rows="3" required placeholder="Cuéntenos sobre su proyecto..."></textarea></div>
      <button type="submit" class="btn btn-primary">{_esc(cta_label)}</button>
      <div id="leadStatus" role="status" aria-live="polite" style="font-size:13px;color:var(--accent);min-height:20px;"></div>
    </form>
  </div>
</section>"""

    # 09 Footer
    mod_09_footer = f"""<!-- Module 09: Footer (Origin: {_esc(comp_trace.get('footer',{}).get('origin_name','Unified'))}) -->
<footer class="site-footer">
  <div class="wrap foot-row">
    <span>© 2026 {_esc(brand)}. Todos los derechos reservados.</span>
    <span>Ensamblado modularmente con Design Composer · Cero dependencias externas</span>
  </div>
</footer>"""

    # 07 Animations JS
    mod_07_anim_js = f"""/* Module 07: Animations (Level: {anim_level}) */
(function () {{
  const reduced = {'true' if anim_level == 'reduced' else 'false'} || window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const els = document.querySelectorAll('.reveal');
  if (reduced || !('IntersectionObserver' in window)) {{
    els.forEach(e => e.classList.add('visible'));
  }} else {{
    const io = new IntersectionObserver(entries => entries.forEach(en => {{ if (en.isIntersecting) {{ en.target.classList.add('visible'); io.unobserve(en.target); }} }}), {{ threshold: 0.1 }});
    els.forEach(e => io.observe(e));
  }}
  const c = document.getElementById('composerCanvas');
  if (!c) return;
  const ctx = c.getContext('2d');
  const acc = getComputedStyle(document.documentElement).getPropertyValue('--accent').trim() || '#22D3EE';
  const modes = ['orbital', 'wave', 'grid3d', 'particles'];
  let mIdx = Math.max(0, modes.indexOf(c.dataset.motion || 'orbital'));
  let t = 0;
  document.getElementById('toggleMotionBtn')?.addEventListener('click', () => {{ mIdx = (mIdx + 1) % modes.length; }});
  function draw() {{
    const w = c.width, h = c.height, m = modes[mIdx];
    ctx.fillStyle = '{canvas_bg}'; ctx.fillRect(0, 0, w, h);
    if (m === 'wave') {{
      for (let l = 0; l < 4; l++) {{ ctx.beginPath(); for (let x = 0; x <= w; x += 12) {{ const y = h/2 + Math.sin(x*0.02 + t + l*0.8)*(22+l*10); x===0?ctx.moveTo(x,y):ctx.lineTo(x,y); }} ctx.strokeStyle = acc; ctx.globalAlpha = 0.25 + l*0.16; ctx.lineWidth = 2; ctx.stroke(); }}
    }} else if (m === 'grid3d') {{
      ctx.strokeStyle = acc; ctx.globalAlpha = 0.26; ctx.lineWidth = 1;
      for (let i = -6; i <= 6; i++) {{ ctx.beginPath(); ctx.moveTo(w/2 + i*18, 16); ctx.lineTo(w/2 + i*58, h); ctx.stroke(); }}
      for (let j = 0; j < 7; j++) {{ const y = 26 + ((j*38 + t*22) % (h-26)); ctx.beginPath(); ctx.moveTo(0,y); ctx.lineTo(w,y); ctx.stroke(); }}
    }} else if (m === 'particles') {{
      for (let i = 0; i < 24; i++) {{ const x = Math.abs((i*57 + Math.sin(t+i)*26) % w), y = Math.abs((i*39 + Math.cos(t+i)*24) % h); ctx.fillStyle = acc; ctx.globalAlpha = 0.45; ctx.beginPath(); ctx.arc(x, y, 3+(i%3), 0, Math.PI*2); ctx.fill(); }}
    }} else {{
      for (let i = 0; i < 5; i++) {{ const r = 34 + i*24 + Math.sin(t+i)*5; ctx.strokeStyle = acc; ctx.globalAlpha = 0.16 + (5-i)*0.09; ctx.lineWidth = 1.6; ctx.beginPath(); ctx.arc(w/2 + Math.cos(t*0.6+i)*16, h/2 + Math.sin(t*0.5+i)*12, r, 0, Math.PI*2); ctx.stroke(); }}
    }}
    ctx.globalAlpha = 1;
    if (!reduced) {{ t += {'0.014' if anim_level == 'subtle' else '0.024'}; requestAnimationFrame(draw); }}
  }}
  draw();
}})();"""

    # 10 Integrations JS
    mod_10_int_js = """/* Module 10: Interactive Filters, Mobile Drawer & Lead Form */
(function () {
  const mb = document.getElementById('menuBtn'), mn = document.getElementById('mobileNav');
  mb?.addEventListener('click', () => { const o = mn.classList.toggle('open'); mb.setAttribute('aria-expanded', String(o)); });
  document.querySelectorAll('[data-g]').forEach(b => b.addEventListener('click', () => {
    document.querySelectorAll('[data-g]').forEach(x => x.classList.remove('active'));
    b.classList.add('active');
    const g = b.dataset.g;
    document.querySelectorAll('.g-item').forEach(el => el.style.display = (g === 'all' || el.dataset.group === g) ? '' : 'none');
  }));
  const f = document.getElementById('leadForm'), st = document.getElementById('leadStatus');
  f?.addEventListener('submit', e => {
    e.preventDefault();
    const n = f.querySelector('#lName').value.trim(), em = f.querySelector('#lEmail').value.trim(), ms = f.querySelector('#lMsg').value.trim();
    if (n.length < 2 || !em.includes('@') || ms.length < 6) { st.textContent = 'Complete nombre, correo válido y mensaje.'; return; }
    st.textContent = `Solicitud preparada para ${n}. Validación local completada.`;
    f.reset();
  });
})();"""

    section_map = {
        "hero": mod_03_hero,
        "services": mod_04_services,
        "gallery": mod_05_gallery,
        "references": mod_06_refs,
        "contact": mod_08_forms,
    }
    ordered_body = "\n".join(section_map[k] for k in section_order if k in section_map)

    full_html = f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="description" content="{_esc(description[:160])}" />
  <link rel="icon" href="data:," />
  <title>{_esc(brand)} — {_esc(tagline)}</title>
  <style>
{mod_01_css}
  </style>
</head>
<body>
{mod_02_nav}
<main id="main-content">
{ordered_body}
</main>
{mod_09_footer}
<script>
{mod_07_anim_js}
{mod_10_int_js}
</script>
</body>
</html>"""

    modules = {
        "01_design_system.css": mod_01_css,
        "02_navigation.html": mod_02_nav,
        "03_hero.html": mod_03_hero,
        "04_services.html": mod_04_services,
        "05_gallery.html": mod_05_gallery,
        "06_references_dna.html": mod_06_refs,
        "07_animations.js": mod_07_anim_js,
        "08_forms.html": mod_08_forms,
        "09_footer.html": mod_09_footer,
        "10_integrations.js": mod_10_int_js,
    }
    return full_html, modules


def build_composed_project(payload: Dict[str, Any]) -> Dict[str, Any]:
    init_db()
    t0 = time.perf_counter()
    ref_slugs: List[str] = payload["reference_slugs"][:5]
    comp_map: Dict[str, str] = payload.get("component_map") or {}

    compat = analyze_compatibility(ref_slugs, comp_map)
    inspected = compat["inspected"]

    # Resolve unified tokens from assigned references (overridable by visual editor)
    color_ref = inspected.get(comp_map.get("colors", ""), next(iter(inspected.values())))
    typo_ref = inspected.get(comp_map.get("typography", ""), next(iter(inspected.values())))
    anim_ref = inspected.get(comp_map.get("animations", ""), next(iter(inspected.values())))

    ov = payload.get("visual_overrides") or {}
    resolved_is_light = ov.get("is_light") if isinstance(ov.get("is_light"), bool) else color_ref["tokens"]["is_light"]
    tokens = normalize_tokens(
        {
            "bg": color_ref["tokens"]["bg"],
            "surface": color_ref["tokens"]["surface"],
            "accent": color_ref["tokens"]["accent"],
            "text": "#0F172A" if resolved_is_light else "#F8FAFC",
            "muted": "#475569" if resolved_is_light else "#B8C5D9",
            "is_light": resolved_is_light,
            "heading_font": typo_ref["tokens"]["heading_font"],
            "body_font": typo_ref["tokens"]["body_font"],
            "canvas_mode": anim_ref["tokens"]["canvas_mode"],
        },
        strict=False,
    )
    for key in ("bg", "surface", "accent", "text"):
        if ov.get(key):
            tokens[key] = sanitize_color(ov[key])
    for key in ("heading_font", "body_font"):
        if ov.get(key):
            tokens[key] = sanitize_font_stack(ov[key])
    if ov.get("canvas_mode"):
        tokens["canvas_mode"] = sanitize_canvas_mode(ov["canvas_mode"])

    component_trace = {}
    for slot in COMPONENT_SLOTS:
        src_slug = comp_map.get(slot) or ref_slugs[0]
        src_info = inspected.get(src_slug) or next(iter(inspected.values()))
        component_trace[slot] = src_info["components"][slot]

    state = {
        "company_name": payload["company_name"],
        "tagline": payload["tagline"],
        "sector": payload["sector"],
        "description": payload["description"],
        "services": payload.get("services") or [],
        "products": payload.get("products") or [],
        "cta_label": ov.get("cta_label") or payload.get("cta_label") or "Solicitar Propuesta",
        "cta_href": ov.get("cta_href") or payload.get("cta_href") or "#contacto",
        "logo_data_uri": ov.get("logo_data_uri") or payload.get("logo_data_uri") or "",
        "contact_email": payload.get("contact_email") or "",
        "contact_phone": payload.get("contact_phone") or "",
        "missing_fields": payload.get("missing_fields") or [],
        "section_order": ov.get("section_order") or ["hero", "services", "gallery", "references", "contact"],
        "animation_level": ov.get("animation_level") or "cinematic",
        "tokens": tokens,
        "component_trace": component_trace,
        "reference_slugs": ref_slugs,
        "component_map": comp_map,
    }

    slug = validate_slug(slugify(f"composed-{payload['company_name']}"))
    ensure_dir(GENERATED_DIR, slug, "components")

    # Copy optional own reusable visual asset from Visual Asset Engine into standalone project
    reusable_asset_id = str(ov.get("reusable_asset_id") or payload.get("reusable_asset_id") or "").strip()
    if reusable_asset_id:
        import shutil
        vconn = get_conn()
        arow = vconn.execute("SELECT * FROM visual_assets WHERE id = ?", (reusable_asset_id,)).fetchone()
        vconn.close()
        if arow:
            src_slug = validate_slug(arow["project_slug"])
            rel_parts = [p for p in str(arow["local_path"]).split("/") if p]
            src_abs = project_file(src_slug, *rel_parts)
            if os.path.isfile(src_abs):
                is_glb = str(arow["asset_type"]) == "model_3d" or str(arow["format"]).upper() in ("GLB", "GLTF")
                is_vid = str(arow["asset_type"]) == "video" or str(arow["format"]).upper() in ("MP4", "WEBM")
                sub = "models" if is_glb else ("videos" if is_vid else "images")
                ensure_dir(GENERATED_DIR, slug, "assets", sub)
                dst_name = os.path.basename(src_abs)
                dst_abs = project_file(slug, "assets", sub, dst_name)
                shutil.copy2(src_abs, dst_abs)
                state["reused_asset_id"] = reusable_asset_id
                state["reused_asset_relpath"] = f"assets/{sub}/{dst_name}"
                state["reused_asset_kind"] = "model_3d" if is_glb else ("video" if is_vid else "image")
                state["reused_asset_label"] = f"{arow['project_slug']} · {arow['asset_type']}"
                if is_glb:
                    bridge_src = os.path.splitext(src_abs)[0] + ".js"
                    if os.path.isfile(bridge_src):
                        bridge_name = os.path.basename(bridge_src)
                        shutil.copy2(bridge_src, project_file(slug, "assets", sub, bridge_name))
                        state["reused_asset_glb_bridge"] = f"assets/{sub}/{bridge_name}"

    try:
        full_html, modules = _render_composed_html(state)
    except ContentRejected as exc:
        raise ValueError(str(exc)) from exc

    for fname, content in modules.items():
        if not re.fullmatch(r"[0-9]{2}_[a-z0-9_]+\.(css|html|js)", fname):
            raise ValueError("Nombre de módulo rechazado")
        with open(project_file(slug, "components", fname), "w", encoding="utf-8") as f:
            f.write(content)

    traceability = {
        "slug": slug,
        "generated_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "duration_ms": round((time.perf_counter() - t0) * 1000),
        "engine_used": "design_composer_v7_modular",
        "selected_references": [
            {
                "slug": s,
                "name": inspected[s]["name"],
                "category": inspected[s]["category"],
                "quality_status": inspected[s]["quality_status"],
            }
            for s in ref_slugs
        ],
        "component_trace": component_trace,
        "compatibility_issues": compat["issues"],
        "compatibility_resolutions": compat["resolutions"],
        "specialized_media_refs": compat["specialized_media_refs"],
        "visual_state": state,
    }

    with open(project_file(slug, "COMPOSER_TRACEABILITY.json"), "w", encoding="utf-8") as f:
        json.dump(traceability, f, ensure_ascii=False, indent=2)

    readme = (
        f"# {payload['company_name']} — Sitio Compuesto con Design Composer (Fase 07)\n\n"
        "## Ejecución Independiente\n\n"
        "```bash\npython -m http.server 8080\n```\n\n"
        "Abrir `http://localhost:8080/`. No depende de Web Studio AI ni de recursos externos sin licencia.\n"
    )
    with open(project_file(slug, "README.md"), "w", encoding="utf-8") as f:
        f.write(readme)

    spec_md = (
        f"# Especificación Design Composer — {payload['company_name']}\n\n"
        f"- **Sector:** {payload['sector']}\n"
        f"- **Referencias ({len(ref_slugs)}):** " + ", ".join(inspected[s]["name"] for s in ref_slugs) + "\n"
        f"- **Resoluciones de compatibilidad:**\n"
        + "\n".join(f"  - {r}" for r in compat["resolutions"])
    )
    ag_prompt = f"Composed modular site for {payload['company_name']} synthesizing {', '.join(ref_slugs)}."

    meta = register_generated_project(
        slug=slug,
        name=payload["company_name"],
        project_type="design_composer",
        industry=payload["sector"],
        html_content=full_html,
        spec_markdown=spec_md,
        antigravity_prompt=ag_prompt,
        references=[{"prompt_id": inspected[s]["source_prompt_id"] or s, "name": inspected[s]["name"], "category": inspected[s]["category"], "traits": [k for k, v in comp_map.items() if v == s]} for s in ref_slugs],
        company_brief={"company_name": payload["company_name"], "sector": payload["sector"], "missing_fields": state["missing_fields"]},
        engine_used="design_composer_v7_modular",
    )
    ensure_initial_version(slug, full_html, engine_used="design_composer_v7_modular")

    return {
        "project": meta,
        "traceability": traceability,
        "versions": list_project_versions(slug),
    }


def apply_visual_editor_update(slug: str, updates: Dict[str, Any]) -> Dict[str, Any]:
    """Apply Visual Editor changes and save a new version only if the input is valid."""
    slug = validate_slug(slug)
    trace_path = project_file(slug, "COMPOSER_TRACEABILITY.json")
    if not os.path.exists(trace_path):
        raise ValueError(f"Composer project traceability not found for {slug}")

    with open(trace_path, encoding="utf-8") as handle:
        trace = json.load(handle)
    draft = copy.deepcopy(trace["visual_state"])

    for key in ("company_name", "tagline", "description", "cta_label", "cta_href", "logo_data_uri", "section_order", "animation_level"):
        if key in updates and updates[key] is not None:
            draft[key] = updates[key]

    if "tokens" in updates and isinstance(updates["tokens"], dict):
        draft["tokens"].update({k: v for k, v in updates["tokens"].items() if v is not None})

    try:
        full_html, modules = _render_composed_html(draft)
    except ContentRejected as exc:
        raise ValueError(str(exc)) from exc

    ensure_dir(GENERATED_DIR, slug, "components")
    for fname, content in modules.items():
        if not re.fullmatch(r"[0-9]{2}_[a-z0-9_]+\.(css|html|js)", fname):
            raise ValueError("Nombre de módulo rechazado")
        with open(project_file(slug, "components", fname), "w", encoding="utf-8") as handle:
            handle.write(content)

    trace["visual_state"] = draft
    with open(trace_path, "w", encoding="utf-8") as handle:
        json.dump(trace, handle, ensure_ascii=False, indent=2)

    desc_note = updates.get("change_summary") or "Actualización desde Editor Visual (orden/estilos/textos)"
    ver = _save_new_version(slug, full_html, desc_note, "visual_editor_v7")
    return {
        "slug": slug,
        "version": ver["version"],
        "html": full_html,
        "visual_state": draft,
        "versions": list_project_versions(slug),
    }
