import datetime
import html as html_lib
import json
import os
import re
import time
from typing import Any, Dict, List, Optional

import httpx

from ai_editor import ensure_initial_version
from db import GENERATED_DIR, get_conn, init_db
from generator import register_generated_project, slugify
from pathsafe import ensure_dir, project_file, validate_slug

OLLAMA_URL = "http://127.0.0.1:11434"


def _esc(val: Any) -> str:
    return html_lib.escape(str(val or ""))


def _call_ollama_micro_block(
    prompt: str,
    model: str = "gemma4:e2b",
    num_predict: int = 260,
) -> Dict[str, Any]:
    """
    Controlled-context local LLM call (short output budget + think:false)
    to eliminate truncation while capturing real AI-generated copy/JSON.
    """
    t0 = time.perf_counter()
    try:
        with httpx.Client(timeout=35.0) as client:
            r = client.post(
                f"{OLLAMA_URL}/api/generate",
                json={
                    "model": model,
                    "prompt": prompt,
                    "think": False,
                    "stream": False,
                    "options": {"temperature": 0.25, "num_predict": num_predict},
                },
            )
            ms = round((time.perf_counter() - t0) * 1000)
            if r.status_code == 200:
                d = r.json()
                txt = (d.get("response") or "").strip()
                eval_c = d.get("eval_count", 0)
                eval_s = (d.get("eval_duration", 1) or 1) / 1e9
                return {
                    "ok": bool(txt),
                    "model": model,
                    "duration_ms": ms,
                    "eval_tokens": eval_c,
                    "tokens_per_sec": round(eval_c / eval_s, 1) if eval_s > 0 else 0,
                    "text": txt,
                }
    except Exception as exc:
        return {"ok": False, "model": model, "duration_ms": round((time.perf_counter() - t0) * 1000), "error": str(exc), "text": ""}
    return {"ok": False, "model": model, "duration_ms": round((time.perf_counter() - t0) * 1000), "text": ""}


def _parse_json_object(text: str) -> Optional[Dict[str, Any]]:
    m = re.search(r"\{.*\}", text, re.S)
    if not m:
        return None
    try:
        return json.loads(m.group(0))
    except Exception:
        return None


def generate_modular_project(
    *,
    company_name: str,
    tagline: str,
    sector: str,
    short_description: str,
    long_description: str,
    services: List[Dict[str, str]],
    sectors: List[Dict[str, str]],
    differentiators: List[Dict[str, str]],
    publications: List[Dict[str, str]],
    references: List[Dict[str, Any]],
    palette: Dict[str, str],
    contact_policy_note: str,
    official_contact_confirmed: bool = False,
    ai_model: str = "gemma4:e2b",
) -> Dict[str, Any]:
    """
    Phase 04 Modular 10-Component Generator:
    Decomposes generation into 10 bounded modules (design system, navigation, hero,
    services, catalog/publications, gallery/differentiators, animations, forms, footer,
    integrations), invokes local Ollama with controlled micro-contexts (preventing truncation),
    assembles a standalone accessible HTML package, and emits GENERATIVE_MANIFEST.json.
    """
    init_db()
    t_total = time.perf_counter()
    slug = slugify(f"{company_name}-modular")

    bg = palette.get("bg", "#070B14")
    surface = palette.get("surface", "#0E1525")
    accent = palette.get("accent", "#C8A96A")  # Executive warm gold
    accent2 = palette.get("accent2", "#38BDF8")  # Crisp slate-sky highlight

    # ---- Controlled-context AI generation calls (2 micro-blocks, zero truncation) ----
    ai_blocks: List[Dict[str, Any]] = []

    hero_ai = _call_ollama_micro_block(
        prompt=(
            f"Devuelve SOLO JSON compacto (sin markdown) con claves 'hero_kicker' (max 5 palabras), "
            f"'hero_headline' (max 11 palabras), 'hero_subheadline' (max 24 palabras) en español ejecutivo sobrio "
            f"para la firma '{company_name}' (lema: '{tagline}'). Contexto: {short_description}"
        ),
        model=ai_model,
        num_predict=220,
    )
    hero_json = _parse_json_object(hero_ai.get("text", "")) or {}
    ai_blocks.append(
        {
            "module": "03_hero.html",
            "purpose": "Redacción ejecutiva de kicker, titular y subtítulo",
            "model": ai_model,
            "ok": bool(hero_json),
            "duration_ms": hero_ai.get("duration_ms", 0),
            "eval_tokens": hero_ai.get("eval_tokens", 0),
            "tokens_per_sec": hero_ai.get("tokens_per_sec", 0),
            "output": hero_json,
        }
    )

    cta_ai = _call_ollama_micro_block(
        prompt=(
            f"Devuelve SOLO JSON compacto (sin markdown) con claves 'cta_title' (max 9 palabras), "
            f"'cta_body' (max 22 palabras), 'process_steps' (array de exactamente 3 objetos con 'title' y 'desc' cortos) "
            f"en español corporativo para '{company_name}' ({sector})."
        ),
        model=ai_model,
        num_predict=260,
    )
    cta_json = _parse_json_object(cta_ai.get("text", "")) or {}
    ai_blocks.append(
        {
            "module": "08_forms.html + 06_gallery.html",
            "purpose": "Bloque de metodología en 3 pasos y llamado a la acción ejecutivo",
            "model": ai_model,
            "ok": bool(cta_json),
            "duration_ms": cta_ai.get("duration_ms", 0),
            "eval_tokens": cta_ai.get("eval_tokens", 0),
            "tokens_per_sec": cta_ai.get("tokens_per_sec", 0),
            "output": cta_json,
        }
    )

    hero_kicker = hero_json.get("hero_kicker") or "FIRMA DE CONSULTORÍA EJECUTIVA"
    hero_headline = hero_json.get("hero_headline") or f"{tagline}: rigor financiero y visión estratégica"
    hero_sub = hero_json.get("hero_subheadline") or f"{short_description} {long_description}"
    cta_title = cta_json.get("cta_title") or "Agende una conversación confidencial con nuestros socios"
    cta_body = cta_json.get("cta_body") or "Prepare su solicitud ejecutiva para evaluar necesidades de auditoría, impuestos, consultoría o cumplimiento."
    process_steps = cta_json.get("process_steps")
    if not isinstance(process_steps, list) or len(process_steps) < 3:
        process_steps = [
            {"title": "1. Diagnóstico Confidencial", "desc": "Revisión estructurada del contexto financiero, fiscal y regulatorio."},
            {"title": "2. Plan de Acción Riguroso", "desc": "Hoja de ruta con entregables claros para dirección y comités."},
            {"title": "3. Acompañamiento Sostenible", "desc": "Seguimiento ejecutivo con evidencia verificable y control de riesgos."},
        ]

    # ==================== MODULE 01: DESIGN SYSTEM ====================
    mod_01_css = f"""/* Module 01: Unified Executive Design System */
:root {{
  --bg: {bg};
  --surface: {surface};
  --surface-2: #141E33;
  --accent: {accent};
  --accent-2: {accent2};
  --text: #F8FAFC;
  --muted: #B6C2D6;
  --border: rgba(255, 255, 255, 0.10);
  --border-accent: rgba(200, 169, 106, 0.38);
  --radius-lg: 22px;
  --radius-md: 14px;
  --font-display: 'Inter Tight', 'Segoe UI', system-ui, sans-serif;
  --font-sans: 'Inter', 'Segoe UI', system-ui, sans-serif;
  --font-mono: 'JetBrains Mono', ui-monospace, monospace;
}}
* {{ box-sizing: border-box; margin: 0; padding: 0; overflow-wrap: anywhere; }}
html {{ scroll-behavior: smooth; background: var(--bg); color: var(--text); font-family: var(--font-sans); }}
body {{ line-height: 1.6; overflow-x: hidden; background: radial-gradient(circle at 18% 0%, rgba(200,169,106,0.09), transparent 45%), radial-gradient(circle at 85% 20%, rgba(56,189,248,0.07), transparent 42%), var(--bg); }}
a {{ color: inherit; }}
button, input, select, textarea {{ font-family: inherit; }}
:focus-visible {{ outline: 2px solid var(--accent); outline-offset: 3px; }}
.skip-link {{ position: absolute; left: -9999px; top: 8px; background: var(--accent); color: #070B14; padding: 10px 16px; border-radius: 10px; font-weight: 700; z-index: 100; }}
.skip-link:focus {{ left: 16px; }}
.container {{ max-width: 1180px; margin: 0 auto; padding: 0 24px; }}
.eyebrow {{ display: inline-block; font-family: var(--font-mono); font-size: 11px; letter-spacing: 0.16em; text-transform: uppercase; color: var(--accent); }}
.section {{ padding: 84px 0; }}
.section-head {{ max-width: 720px; margin-bottom: 36px; }}
.section-head h2 {{ margin-top: 10px; font-family: var(--font-display); font-size: clamp(1.75rem, 3vw, 2.55rem); line-height: 1.12; letter-spacing: -0.025em; }}
.section-head p {{ margin-top: 12px; color: var(--muted); font-size: 15px; }}
.btn {{ display: inline-flex; align-items: center; justify-content: center; gap: 8px; padding: 12px 22px; border-radius: 12px; font-size: 14px; font-weight: 600; text-decoration: none; cursor: pointer; border: 1px solid var(--border); background: rgba(255,255,255,0.04); color: var(--text); transition: transform 0.25s ease, background 0.25s ease, border-color 0.25s ease; }}
.btn:hover {{ transform: translateY(-2px); border-color: var(--border-accent); background: rgba(255,255,255,0.08); }}
.btn-primary {{ background: var(--accent); color: #070B14; border-color: transparent; font-weight: 700; }}
.btn-primary:hover {{ background: #D7BA7F; color: #070B14; }}
.glass {{ background: rgba(14, 21, 37, 0.78); backdrop-filter: blur(18px); -webkit-backdrop-filter: blur(18px); border: 1px solid var(--border); }}
.reveal {{ opacity: 0; transform: translateY(18px); transition: opacity 0.6s ease, transform 0.6s cubic-bezier(0.22,1,0.36,1); }}
.reveal.visible {{ opacity: 1; transform: translateY(0); }}
@media (prefers-reduced-motion: reduce) {{
  html {{ scroll-behavior: auto; }}
  .reveal {{ opacity: 1; transform: none; transition: none; }}
  .btn {{ transition: none; }}
}}
/* Header & Nav */
.site-header {{ position: sticky; top: 0; z-index: 50; background: rgba(7, 11, 20, 0.86); backdrop-filter: blur(20px); border-bottom: 1px solid var(--border); }}
.nav-wrap {{ display: flex; align-items: center; justify-content: space-between; min-height: 74px; gap: 16px; }}
.brand-link {{ display: inline-flex; align-items: center; gap: 12px; text-decoration: none; }}
.brand-mark {{ width: 38px; height: 38px; border-radius: 10px; background: linear-gradient(135deg, rgba(200,169,106,0.22), rgba(56,189,248,0.12)); border: 1px solid var(--border-accent); display: grid; place-items: center; font-family: var(--font-display); font-weight: 800; color: var(--accent); font-size: 15px; letter-spacing: 0.04em; }}
.brand-name {{ font-family: var(--font-display); font-weight: 700; font-size: 16px; letter-spacing: -0.01em; display: block; }}
.brand-sub {{ font-size: 11px; color: var(--muted); display: block; }}
.nav-links {{ display: flex; align-items: center; gap: 22px; list-style: none; }}
.nav-links a {{ font-size: 13px; color: var(--muted); text-decoration: none; font-weight: 500; transition: color 0.2s; }}
.nav-links a:hover {{ color: var(--text); }}
.menu-toggle {{ display: none; background: rgba(255,255,255,0.06); border: 1px solid var(--border); color: var(--text); padding: 8px 12px; border-radius: 10px; cursor: pointer; font-size: 13px; }}
.mobile-drawer {{ display: none; border-top: 1px solid var(--border); padding: 16px 24px 20px; background: rgba(7,11,20,0.98); }}
.mobile-drawer.open {{ display: flex; flex-direction: column; gap: 12px; }}
.mobile-drawer a {{ color: var(--text); text-decoration: none; font-size: 14px; padding: 6px 0; }}
/* Hero */
.hero {{ padding: 72px 0 64px; }}
.hero-grid {{ display: grid; grid-template-columns: 1.15fr 0.85fr; gap: 36px; align-items: center; }}
.hero h1 {{ margin-top: 14px; font-family: var(--font-display); font-size: clamp(2.2rem, 4.4vw, 3.7rem); line-height: 1.06; letter-spacing: -0.03em; }}
.hero-lead {{ margin-top: 18px; font-size: 16px; color: var(--muted); max-width: 600px; }}
.hero-actions {{ margin-top: 28px; display: flex; flex-wrap: wrap; gap: 12px; }}
.hero-pillars {{ margin-top: 32px; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 12px; }}
.pillar {{ padding: 14px; border-radius: 14px; background: rgba(255,255,255,0.03); border: 1px solid var(--border); }}
.pillar strong {{ display: block; font-size: 13px; color: var(--text); }}
.pillar span {{ font-size: 11px; color: var(--muted); }}
.hero-stage {{ border-radius: 26px; padding: 18px; position: relative; overflow: hidden; }}
.hero-stage canvas {{ width: 100%; height: 340px; display: block; border-radius: 18px; background: #050811; }}
.stage-caption {{ margin-top: 12px; display: flex; justify-content: space-between; align-items: center; font-family: var(--font-mono); font-size: 11px; color: var(--muted); }}
/* Grids */
.grid-4 {{ display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 18px; }}
.grid-3 {{ display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 18px; }}
.grid-2 {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 20px; }}
.card {{ border-radius: var(--radius-lg); padding: 24px; transition: transform 0.3s ease, border-color 0.3s ease; display: flex; flex-direction: column; justify-content: space-between; gap: 14px; }}
.card:hover {{ transform: translateY(-4px); border-color: var(--border-accent); }}
.badge {{ display: inline-block; font-family: var(--font-mono); font-size: 11px; color: var(--accent); background: rgba(200,169,106,0.12); padding: 4px 10px; border-radius: 99px; width: fit-content; }}
.card h3 {{ font-family: var(--font-display); font-size: 19px; margin-top: 8px; }}
.card p {{ font-size: 14px; color: var(--muted); }}
.filter-bar {{ display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 24px; }}
.filter-btn {{ background: rgba(255,255,255,0.04); border: 1px solid var(--border); color: var(--muted); padding: 8px 14px; border-radius: 99px; font-size: 12px; font-weight: 600; cursor: pointer; }}
.filter-btn.active {{ background: var(--accent); color: #070B14; border-color: transparent; }}
.ref-chip {{ border-radius: 14px; padding: 14px 16px; border: 1px solid var(--border); background: rgba(255,255,255,0.025); }}
.ref-chip strong {{ display: block; font-size: 13px; color: var(--text); }}
.ref-chip span {{ display: block; font-family: var(--font-mono); font-size: 11px; color: var(--accent-2); margin-top: 4px; }}
/* Form */
.form-grid {{ display: grid; grid-template-columns: 1fr 1.15fr; gap: 28px; align-items: start; }}
.field {{ display: flex; flex-direction: column; gap: 6px; margin-bottom: 14px; }}
.field label {{ font-size: 12px; font-weight: 600; color: #DCE5F2; }}
.field input, .field select, .field textarea {{ width: 100%; padding: 12px 14px; border-radius: 12px; border: 1px solid var(--border); background: rgba(5,8,17,0.75); color: var(--text); font-size: 14px; }}
.notice-box {{ border-radius: 14px; padding: 14px 16px; border: 1px solid rgba(200,169,106,0.3); background: rgba(200,169,106,0.07); font-size: 13px; color: #E8DEC7; margin-top: 16px; }}
.form-status {{ margin-top: 14px; padding: 12px 14px; border-radius: 12px; font-size: 13px; display: none; }}
.form-status.ok {{ display: block; background: rgba(16,185,129,0.14); border: 1px solid rgba(16,185,129,0.4); color: #A7F3D0; }}
/* Modal */
.modal-backdrop {{ position: fixed; inset: 0; background: rgba(3,6,12,0.82); backdrop-filter: blur(10px); display: none; align-items: center; justify-content: center; padding: 20px; z-index: 90; }}
.modal-backdrop.open {{ display: flex; }}
.modal-card {{ max-width: 640px; width: 100%; border-radius: 22px; padding: 28px; position: relative; }}
/* Footer */
.site-footer {{ border-top: 1px solid var(--border); padding: 48px 0 36px; margin-top: 40px; background: rgba(5,8,17,0.7); }}
.footer-grid {{ display: grid; grid-template-columns: 1.5fr 1fr 1fr 1.2fr; gap: 28px; }}
.footer-grid h4 {{ font-family: var(--font-display); font-size: 14px; margin-bottom: 12px; color: var(--accent); }}
.footer-grid ul {{ list-style: none; display: flex; flex-direction: column; gap: 8px; font-size: 13px; color: var(--muted); }}
.footer-grid a {{ text-decoration: none; }}
.footer-grid a:hover {{ color: var(--text); }}
.footer-bottom {{ margin-top: 32px; padding-top: 20px; border-top: 1px solid var(--border); display: flex; flex-wrap: wrap; justify-content: space-between; gap: 12px; font-size: 12px; color: var(--muted); }}
@media (max-width: 980px) {{
  .hero-grid, .form-grid, .footer-grid {{ grid-template-columns: 1fr; }}
  .grid-4 {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
  .grid-3 {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
  .nav-links, .nav-cta {{ display: none; }}
  .menu-toggle {{ display: inline-flex; }}
}}
@media (max-width: 600px) {{
  .section {{ padding: 56px 0; }}
  .grid-4, .grid-3, .grid-2, .hero-pillars {{ grid-template-columns: 1fr; }}
  .hero-stage canvas {{ height: 240px; }}
}}
"""

    # ==================== MODULE 02: NAVIGATION ====================
    mod_02_nav = f"""<!-- Module 02: Liquid Glass Accessible Navigation -->
<a class="skip-link" href="#main-content">Saltar al contenido principal</a>
<header class="site-header">
  <div class="container nav-wrap">
    <a class="brand-link" href="#inicio" aria-label="{_esc(company_name)} Inicio">
      <span class="brand-mark" aria-hidden="true">VL</span>
      <span>
        <span class="brand-name">{_esc(company_name)}</span>
        <span class="brand-sub">{_esc(tagline)}</span>
      </span>
    </a>
    <nav aria-label="Navegación principal">
      <ul class="nav-links">
        <li><a href="#servicios">Servicios</a></li>
        <li><a href="#sectores">Sectores</a></li>
        <li><a href="#publicaciones">Publicaciones</a></li>
        <li><a href="#enfoque">Enfoque</a></li>
        <li><a href="#contacto">Contacto</a></li>
      </ul>
    </nav>
    <a class="btn btn-primary nav-cta" href="#contacto">Solicitar Consulta</a>
    <button type="button" class="menu-toggle" id="menuToggle" aria-expanded="false" aria-controls="mobileDrawer">Menú</button>
  </div>
  <nav id="mobileDrawer" class="mobile-drawer" aria-label="Navegación móvil">
    <a href="#servicios">Servicios</a>
    <a href="#sectores">Sectores</a>
    <a href="#publicaciones">Publicaciones</a>
    <a href="#enfoque">Enfoque</a>
    <a href="#contacto">Solicitar Consulta</a>
  </nav>
</header>"""

    # ==================== MODULE 03: HERO ====================
    mod_03_hero = f"""<!-- Module 03: Cinematic Executive Hero -->
<section id="inicio" class="hero">
  <div class="container hero-grid">
    <div class="reveal visible">
      <span class="eyebrow">{_esc(hero_kicker)}</span>
      <h1>{_esc(hero_headline)}</h1>
      <p class="hero-lead">{_esc(hero_sub)}</p>
      <div class="hero-actions">
        <a class="btn btn-primary" href="#contacto">Agendar Consulta Ejecutiva</a>
        <a class="btn" href="#servicios">Explorar Áreas de Práctica</a>
      </div>
      <div class="hero-pillars">
        <div class="pillar"><strong>4 Áreas Integradas</strong><span>Auditoría, Impuestos, Consultoría y Cumplimiento</span></div>
        <div class="pillar"><strong>Gobierno y Riesgos</strong><span>Decisiones críticas con respaldo técnico</span></div>
        <div class="pillar"><strong>Confidencialidad</strong><span>Manejo riguroso de información sensible</span></div>
      </div>
    </div>
    <div class="hero-stage glass reveal visible">
      <canvas id="executiveCanvas" width="520" height="340" aria-label="Visualización geométrica de arquitectura corporativa"></canvas>
      <div class="stage-caption">
        <span>VL CONSULTING PARTNERS</span>
        <span>INTEGRIDAD · CONFIANZA · CRECIMIENTO</span>
      </div>
    </div>
  </div>
</section>"""

    # ==================== MODULE 04: SERVICES ====================
    svc_cards = "\n".join(
        f"""      <article class="card glass reveal">
        <div>
          <span class="badge">{_esc(s.get('badge', 'Práctica'))}</span>
          <h3>{_esc(s.get('title'))}</h3>
          <p style="margin-top:10px;">{_esc(s.get('shortDescription'))}</p>
        </div>
        <button type="button" class="btn service-detail-btn" data-title="{_esc(s.get('title'))}" data-badge="{_esc(s.get('badge'))}" data-full="{_esc(s.get('fullDescription'))}">Ver alcance técnico</button>
      </article>"""
        for s in services
    )
    mod_04_services = f"""<!-- Module 04: Practice Areas / Services -->
<section id="servicios" class="section">
  <div class="container">
    <div class="section-head reveal">
      <span class="eyebrow">ÁREAS DE PRÁCTICA</span>
      <h2>Soluciones coordinadas para decisiones críticas de negocio</h2>
      <p>{_esc(long_description)}</p>
    </div>
    <div class="grid-4">
{svc_cards}
    </div>
  </div>
</section>"""

    # ==================== MODULE 05: CATALOG (SECTORS & PUBLICATIONS) ====================
    sector_cards = "\n".join(
        f"""      <article class="card glass reveal">
        <div>
          <span class="badge">Sector Atendido</span>
          <h3>{_esc(sec.get('name'))}</h3>
          <p style="margin-top:10px;">{_esc(sec.get('description'))}</p>
        </div>
      </article>"""
        for sec in sectors
    )
    pub_cards = "\n".join(
        f"""      <article class="card glass reveal pub-item" data-category="{_esc(p.get('category'))}">
        <div>
          <span class="badge">{_esc(p.get('category'))} · {_esc(p.get('readTime', '5 min'))}</span>
          <h3>{_esc(p.get('title'))}</h3>
          <p style="margin-top:10px;">{_esc(p.get('excerpt'))}</p>
        </div>
        <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;padding-top:10px;border-top:1px solid var(--border);font-size:12px;color:var(--muted);">
          <span>{_esc(p.get('author'))}</span>
          <button type="button" class="btn service-detail-btn" style="padding:6px 12px;font-size:12px;" data-title="{_esc(p.get('title'))}" data-badge="{_esc(p.get('category'))} · {_esc(p.get('date'))}" data-full="{_esc(p.get('metaDescription') or p.get('excerpt'))}">Leer resumen</button>
        </div>
      </article>"""
        for p in publications
    )
    mod_05_catalog = f"""<!-- Module 05: Sectors & Executive Publications Catalog -->
<section id="sectores" class="section" style="background:rgba(255,255,255,0.015);border-top:1px solid var(--border);border-bottom:1px solid var(--border);">
  <div class="container">
    <div class="section-head reveal">
      <span class="eyebrow">SECTORES Y ORGANIZACIONES</span>
      <h2>Acompañamiento adaptado a la complejidad de su estructura</h2>
    </div>
    <div class="grid-3">
{sector_cards}
    </div>
  </div>
</section>
<section id="publicaciones" class="section">
  <div class="container">
    <div class="section-head reveal">
      <span class="eyebrow">PUBLICACIONES Y CRITERIO TÉCNICO</span>
      <h2>Perspectivas en auditoría, planeación fiscal y gobierno corporativo</h2>
      <p>Análisis elaborados por nuestros equipos técnicos para direcciones financieras y comités.</p>
    </div>
    <div class="filter-bar" role="group" aria-label="Filtrar publicaciones por práctica">
      <button type="button" class="filter-btn active" data-filter="all">Todas ({len(publications)})</button>
      <button type="button" class="filter-btn" data-filter="Auditoría">Auditoría</button>
      <button type="button" class="filter-btn" data-filter="Impuestos">Impuestos</button>
      <button type="button" class="filter-btn" data-filter="Cumplimiento">Cumplimiento</button>
    </div>
    <div class="grid-3" id="pubGrid">
{pub_cards}
    </div>
  </div>
</section>"""

    # ==================== MODULE 06: GALLERY (DIFFERENTIATORS, PROCESS & 5 REFERENCES) ====================
    diff_cards = "\n".join(
        f"""      <article class="card glass reveal">
        <div>
          <span class="badge">0{i + 1}</span>
          <h3>{_esc(d.get('title'))}</h3>
          <p style="margin-top:8px;">{_esc(d.get('description'))}</p>
        </div>
      </article>"""
        for i, d in enumerate(differentiators)
    )
    step_cards = "\n".join(
        f"""      <article class="card glass reveal">
        <div>
          <span class="badge">Etapa 0{i + 1}</span>
          <h3>{_esc(st.get('title'))}</h3>
          <p style="margin-top:8px;">{_esc(st.get('desc'))}</p>
        </div>
      </article>"""
        for i, st in enumerate(process_steps[:3])
    )
    ref_chips = "\n".join(
        f"""      <div class="ref-chip">
        <strong>{_esc(r.get('name'))} ({_esc(r.get('category'))})</strong>
        <span>Componentes adoptados: {_esc(', '.join(r.get('traits', [])))}</span>
      </div>"""
        for r in references[:5]
    )
    mod_06_gallery = f"""<!-- Module 06: Differentiators, Methodology & Visual DNA Gallery -->
<section id="enfoque" class="section" style="background:rgba(255,255,255,0.015);border-top:1px solid var(--border);border-bottom:1px solid var(--border);">
  <div class="container">
    <div class="section-head reveal">
      <span class="eyebrow">POR QUÉ VL CONSULTING PARTNERS</span>
      <h2>Criterio independiente, claridad ejecutiva y confidencialidad</h2>
    </div>
    <div class="grid-4">
{diff_cards}
    </div>
    <div class="section-head reveal" style="margin-top:56px;">
      <span class="eyebrow">METODOLOGÍA DE TRABAJO</span>
      <h2>Cómo estructuramos cada proyecto de consultoría</h2>
    </div>
    <div class="grid-3">
{step_cards}
    </div>
    <div class="reveal" style="margin-top:44px;">
      <span class="eyebrow">SISTEMA VISUAL UNIFICADO (5 REFERENCIAS INTEGRADAS)</span>
      <div class="grid-3" style="margin-top:14px;">
{ref_chips}
      </div>
    </div>
  </div>
</section>"""

    # ==================== MODULE 07: ANIMATIONS ====================
    mod_07_anim_js = """/* Module 07: Procedural Canvas & Reduced-Motion Aware Reveal Animations */
(function () {
  const prefersReduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const reveals = document.querySelectorAll('.reveal');
  if (prefersReduced || !('IntersectionObserver' in window)) {
    reveals.forEach((el) => el.classList.add('visible'));
  } else {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('visible');
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12 });
    reveals.forEach((el) => io.observe(el));
  }

  const canvas = document.getElementById('executiveCanvas');
  if (!canvas) return;
  const ctx = canvas.getContext('2d');
  let t = 0;
  function drawFrame() {
    const w = canvas.width, h = canvas.height;
    ctx.fillStyle = '#060A14';
    ctx.fillRect(0, 0, w, h);
    // Subtle architectural grid
    ctx.strokeStyle = 'rgba(255,255,255,0.04)';
    ctx.lineWidth = 1;
    for (let x = 26; x < w; x += 36) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, h); ctx.stroke(); }
    for (let y = 26; y < h; y += 36) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(w, y); ctx.stroke(); }
    // Concentric precision rings
    const cx = w * 0.52, cy = h * 0.5;
    for (let i = 0; i < 5; i++) {
      const r = 38 + i * 28 + Math.sin(t + i * 0.7) * 5;
      ctx.beginPath();
      ctx.arc(cx, cy, r, 0, Math.PI * 2);
      ctx.strokeStyle = i % 2 === 0 ? 'rgba(200,169,106,0.34)' : 'rgba(56,189,248,0.22)';
      ctx.lineWidth = 1.5;
      ctx.stroke();
    }
    // Orbiting telemetry nodes
    for (let j = 0; j < 4; j++) {
      const angle = t * (0.45 + j * 0.12) + j * 1.57;
      const rad = 66 + j * 28;
      const nx = cx + Math.cos(angle) * rad;
      const ny = cy + Math.sin(angle) * rad;
      ctx.fillStyle = j % 2 === 0 ? '#C8A96A' : '#38BDF8';
      ctx.beginPath();
      ctx.arc(nx, ny, 4, 0, Math.PI * 2);
      ctx.fill();
    }
    if (!prefersReduced) {
      t += 0.015;
      requestAnimationFrame(drawFrame);
    }
  }
  drawFrame();
})();"""

    # ==================== MODULE 08: FORMS ====================
    contact_notice = (
        "Canales de contacto oficiales confirmados y activos."
        if official_contact_confirmed
        else f"Política de verificación de datos: {contact_policy_note} Este formulario prepara su solicitud ejecutiva de forma local para envío una vez activado el endpoint corporativo."
    )
    mod_08_forms = f"""<!-- Module 08: Executive Consultation Form -->
<section id="contacto" class="section">
  <div class="container form-grid">
    <div class="reveal">
      <span class="eyebrow">CONTACTO EJECUTIVO</span>
      <h2 style="margin-top:10px;font-family:var(--font-display);font-size:clamp(1.75rem,3vw,2.45rem);line-height:1.12;">{_esc(cta_title)}</h2>
      <p style="margin-top:14px;color:var(--muted);font-size:15px;">{_esc(cta_body)}</p>
      <div class="notice-box" role="note">
        <strong>Gobierno de datos:</strong> {_esc(contact_notice)}
      </div>
    </div>
    <form id="consultForm" class="card glass reveal" novalidate>
      <div class="field">
        <label for="fName">Nombre y cargo *</label>
        <input id="fName" name="name" type="text" required placeholder="Ej: Dirección Financiera" />
      </div>
      <div class="field">
        <label for="fOrg">Organización *</label>
        <input id="fOrg" name="org" type="text" required placeholder="Nombre de la empresa o grupo" />
      </div>
      <div class="field">
        <label for="fArea">Área de práctica *</label>
        <select id="fArea" name="area">
          <option value="Auditoría">Auditoría — Aseguramiento y Control</option>
          <option value="Impuestos">Impuestos — Eficiencia Fiscal</option>
          <option value="Consultoría">Consultoría — Estrategia de Crecimiento</option>
          <option value="Cumplimiento">Cumplimiento — Gobierno y Riesgos</option>
        </select>
      </div>
      <div class="field">
        <label for="fNotes">Resumen de requerimiento *</label>
        <textarea id="fNotes" name="notes" rows="3" required placeholder="Describa brevemente el alcance o reto de su organización..."></textarea>
      </div>
      <button type="submit" class="btn btn-primary" style="width:100%;">Preparar Solicitud Confidencial</button>
      <div id="formStatus" class="form-status" role="status" aria-live="polite"></div>
    </form>
  </div>
</section>"""

    # ==================== MODULE 09: FOOTER ====================
    mod_09_footer = f"""<!-- Module 09: Executive Footer & Modal Container -->
<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <div class="brand-link">
          <span class="brand-mark" aria-hidden="true">VL</span>
          <span>
            <span class="brand-name">{_esc(company_name)}</span>
            <span class="brand-sub">{_esc(tagline)}</span>
          </span>
        </div>
        <p style="margin-top:14px;font-size:13px;color:var(--muted);max-width:340px;">{_esc(short_description)}</p>
      </div>
      <div>
        <h4>Prácticas</h4>
        <ul>
          <li><a href="#servicios">Auditoría</a></li>
          <li><a href="#servicios">Impuestos</a></li>
          <li><a href="#servicios">Consultoría</a></li>
          <li><a href="#servicios">Cumplimiento</a></li>
        </ul>
      </div>
      <div>
        <h4>Navegación</h4>
        <ul>
          <li><a href="#sectores">Sectores</a></li>
          <li><a href="#publicaciones">Publicaciones</a></li>
          <li><a href="#enfoque">Enfoque</a></li>
          <li><a href="#contacto">Contacto</a></li>
        </ul>
      </div>
      <div>
        <h4>Confidencialidad</h4>
        <p style="font-size:12px;color:var(--muted);line-height:1.6;">Tratamiento cuidadoso de la información corporativa. Canales públicos sujetos a confirmación oficial de la firma.</p>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© 2026 {_esc(company_name)}. Todos los derechos reservados.</span>
      <span>Proyecto independiente ensamblado modularmente · Cero dependencias externas no autorizadas</span>
    </div>
  </div>
</footer>
<div id="detailModal" class="modal-backdrop" role="dialog" aria-modal="true" aria-labelledby="modalTitle">
  <div class="modal-card glass">
    <span id="modalBadge" class="badge"></span>
    <h3 id="modalTitle" style="font-family:var(--font-display);font-size:22px;margin-top:10px;"></h3>
    <p id="modalBody" style="margin-top:12px;color:var(--muted);font-size:15px;"></p>
    <div style="margin-top:22px;display:flex;justify-content:flex-end;gap:10px;">
      <a href="#contacto" id="modalCta" class="btn btn-primary">Consultar esta práctica</a>
      <button type="button" id="modalClose" class="btn">Cerrar</button>
    </div>
  </div>
</div>"""

    # ==================== MODULE 10: INTEGRATIONS ====================
    mod_10_int_js = """/* Module 10: Interactive Filters, Accessible Modal, Mobile Menu & Form Validation */
(function () {
  // Mobile menu
  const toggle = document.getElementById('menuToggle');
  const drawer = document.getElementById('mobileDrawer');
  if (toggle && drawer) {
    toggle.addEventListener('click', () => {
      const open = drawer.classList.toggle('open');
      toggle.setAttribute('aria-expanded', String(open));
    });
    drawer.querySelectorAll('a').forEach((a) => a.addEventListener('click', () => {
      drawer.classList.remove('open');
      toggle.setAttribute('aria-expanded', 'false');
    }));
  }

  // Publication category filter
  document.querySelectorAll('.filter-btn').forEach((btn) => {
    btn.addEventListener('click', () => {
      document.querySelectorAll('.filter-btn').forEach((b) => b.classList.remove('active'));
      btn.classList.add('active');
      const f = btn.dataset.filter;
      document.querySelectorAll('.pub-item').forEach((item) => {
        item.style.display = (f === 'all' || item.dataset.category === f) ? '' : 'none';
      });
    });
  });

  // Accessible detail modal
  const modal = document.getElementById('detailModal');
  const mBadge = document.getElementById('modalBadge');
  const mTitle = document.getElementById('modalTitle');
  const mBody = document.getElementById('modalBody');
  const mClose = document.getElementById('modalClose');
  const mCta = document.getElementById('modalCta');
  function closeModal() { modal?.classList.remove('open'); }
  document.querySelectorAll('.service-detail-btn').forEach((btn) => {
    btn.addEventListener('click', () => {
      if (!modal) return;
      mBadge.textContent = btn.dataset.badge || '';
      mTitle.textContent = btn.dataset.title || '';
      mBody.textContent = btn.dataset.full || '';
      modal.classList.add('open');
      mClose?.focus();
    });
  });
  mClose?.addEventListener('click', closeModal);
  mCta?.addEventListener('click', closeModal);
  modal?.addEventListener('click', (e) => { if (e.target === modal) closeModal(); });
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') closeModal(); });

  // Executive form validation & local brief preparation
  const form = document.getElementById('consultForm');
  const status = document.getElementById('formStatus');
  if (form && status) {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const name = form.querySelector('#fName').value.trim();
      const org = form.querySelector('#fOrg').value.trim();
      const area = form.querySelector('#fArea').value;
      const notes = form.querySelector('#fNotes').value.trim();
      if (name.length < 2 || org.length < 2 || notes.length < 8) {
        status.className = 'form-status ok';
        status.style.borderColor = 'rgba(244,63,94,0.45)';
        status.style.background = 'rgba(244,63,94,0.12)';
        status.style.color = '#FECDD3';
        status.textContent = 'Complete nombre, organización y un breve resumen de su requerimiento (mínimo 8 caracteres).';
        return;
      }
      status.className = 'form-status ok';
      status.removeAttribute('style');
      status.textContent = `Solicitud validada para ${org} (${area}). Resumen ejecutivo listo para envío en entorno de producción confirmado.`;
      form.reset();
    });
  }
})();"""

    # ==================== ASSEMBLE STANDALONE INDEX.HTML ====================
    assembled_html = f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="description" content="{_esc(short_description)}" />
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%23070B14'/%3E%3Ctext x='16' y='21' text-anchor='middle' font-family='sans-serif' font-weight='800' font-size='13' fill='%23C8A96A'%3EVL%3C/text%3E%3C/svg%3E" />
  <title>{_esc(company_name)} — {_esc(tagline)}</title>
  <style>
{mod_01_css}
  </style>
</head>
<body>
{mod_02_nav}
<main id="main-content">
{mod_03_hero}
{mod_04_services}
{mod_05_catalog}
{mod_06_gallery}
{mod_08_forms}
</main>
{mod_09_footer}
<script>
{mod_07_anim_js}
{mod_10_int_js}
</script>
</body>
</html>"""

    total_ms = round((time.perf_counter() - t_total) * 1000)

    # Save modular components + README + GENERATIVE_MANIFEST.json into project dir
    slug = validate_slug(slug)
    ensure_dir(GENERATED_DIR, slug, "components")

    component_files = {
        "01_design_system.css": mod_01_css,
        "02_navigation.html": mod_02_nav,
        "03_hero.html": mod_03_hero,
        "04_services.html": mod_04_services,
        "05_catalog.html": mod_05_catalog,
        "06_gallery.html": mod_06_gallery,
        "07_animations.js": mod_07_anim_js,
        "08_forms.html": mod_08_forms,
        "09_footer.html": mod_09_footer,
        "10_integrations.js": mod_10_int_js,
    }
    for fname, content in component_files.items():
        with open(project_file(slug, "components", fname), "w", encoding="utf-8") as f:
            f.write(content)

    manifest = {
        "project_slug": slug,
        "company_name": company_name,
        "generated_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "total_duration_ms": total_ms,
        "engine_used": f"ollama:{ai_model}+modular_assembler_v4",
        "modular_architecture": list(component_files.keys()),
        "ai_generated_blocks": ai_blocks,
        "reused_components": [
            "Liquid Glass Sticky Header & Mobile Drawer",
            "Accessible Detail Modal (ESC + aria-modal)",
            "IntersectionObserver Reveal + prefers-reduced-motion",
            "Executive Consultation Form with aria-live validation",
        ],
        "programmatic_code": [
            "10-module deterministic assembler (index.html)",
            "Procedural HTML5 Canvas architectural geometry (zero external media)",
            "Publication category filtering & strict data-governance guard",
        ],
        "templates_used": [
            "Executive Dark Navy & Gold Design Tokens (#070B14 / #0E1525 / #C8A96A / #38BDF8)"
        ],
        "selected_references": references[:5],
        "transformations": [
            "Contenido 100% real de VL Consulting Partners (site-config.json + 3 publicaciones)",
            "Política estricta de no invención de contactos no confirmados",
            "Cero hotlinks o medios externos sin licencia",
        ],
    }

    with open(project_file(slug, "GENERATIVE_MANIFEST.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)

    readme_md = f"""# {company_name} — Proyecto Web Independiente

Proyecto web corporativo independiente generado modularmente con **Web Studio AI (Fase 04)**.

## Ejecución Local (Sin dependencias externas)

Puede abrir `index.html` directamente en cualquier navegador moderno o servirlo con un servidor estático local:

```bash
# Opción 1: Python 3
python -m http.server 8080

# Opción 2: Node.js
npx serve .
```

Luego abra `http://localhost:8080/` en su navegador.

## Estructura del Proyecto

- `index.html`: Sitio completo ensamblado, autocontenido y responsive.
- `components/`: Los 10 módulos fuente independientes (`01_design_system.css` a `10_integrations.js`).
- `GENERATIVE_MANIFEST.json`: Trazabilidad completa de qué bloques fueron generados por IA, qué componentes fueron reutilizados y qué código fue ensamblado programáticamente.
- `SPECIFICATION.md`: Especificación funcional y referencias integradas.
"""
    with open(project_file(slug, "README.md"), "w", encoding="utf-8") as f:
        f.write(readme_md)

    spec_md = (
        f"# Especificación Modular — {company_name}\n\n"
        f"- **Lema:** {tagline}\n"
        f"- **Sector:** {sector}\n"
        f"- **Motor:** `ollama:{ai_model}+modular_assembler_v4`\n"
        f"- **Módulos ensamblados:** 10 (`components/01_design_system.css` .. `10_integrations.js`)\n"
        f"- **Referencias integradas:** {len(references[:5])}\n"
        + "\n".join(f"  - **{r.get('name')}** ({r.get('category')}): {', '.join(r.get('traits', []))}" for r in references[:5])
    )
    ag_prompt = f"Modular 10-component executive website for {company_name} ({tagline}) with 5 references and zero external unlicensed assets."

    meta = register_generated_project(
        slug=slug,
        name=company_name,
        project_type="modular_enterprise",
        industry=sector,
        html_content=assembled_html,
        spec_markdown=spec_md,
        antigravity_prompt=ag_prompt,
        references=references[:5],
        company_brief={"company_name": company_name, "tagline": tagline, "sector": sector, "official_contact_confirmed": official_contact_confirmed},
        engine_used=f"ollama:{ai_model}+modular_assembler_v4",
    )
    ensure_initial_version(slug, assembled_html, engine_used=f"ollama:{ai_model}+modular_assembler_v4")

    return {"project": meta, "manifest": manifest}
