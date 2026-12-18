import datetime
import html
import json
import os
import re
from typing import Any, Dict, List, Optional
import httpx
from db import get_conn, init_db
from pathsafe import project_dir, project_file, validate_slug


def slugify(text: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", text.lower().strip()).strip("-")
    return s[:48] or "proyecto-web"


def esc(text: str) -> str:
    return html.escape(str(text or ""))


def build_standalone_site_html(
    *,
    brand_name: str,
    industry: str,
    tagline: str,
    description: str,
    services: List[str],
    accent: str = "#22D3EE",
    bg: str = "#05060A",
    surface: str = "#0B0F1A",
    theme_variant: str = "tech",
    contact_email: str = "contacto@empresa.com",
    contact_phone: str = "+57 300 000 0000",
    language: str = "es",
    selected_references: Optional[List[Dict[str, Any]]] = None,
    document_highlights: Optional[List[str]] = None,
) -> str:
    """
    Generates a clean, self-contained, responsive, interactive HTML5/CSS/JS executable website
    with zero external unlicensed media (uses procedural HTML5 Canvas + crisp CSS/SVG visuals).
    """
    is_en = language.lower().startswith("en")
    svcs = [s.strip() for s in services if s and s.strip()][:6]
    if not svcs:
        svcs = (
            ["Custom Strategy", "Interactive Web Architecture", "Conversion Optimization"]
            if is_en
            else ["Estrategia Digital", "Arquitectura Web Interactiva", "Optimización de Conversión"]
        )

    refs_html = ""
    if selected_references:
        ref_cards = []
        for r in selected_references[:5]:
            traits = ", ".join(r.get("traits", []))
            ref_cards.append(
                f'<div class="ref-pill"><strong>{esc(r.get("name", r.get("prompt_id", "")))}</strong>'
                f'<span>{esc(traits)}</span></div>'
            )
        refs_html = f"""
        <section id="references" class="section">
          <div class="container">
            <span class="eyebrow">{"ARCHITECTURAL DNA" if is_en else "ADN VISUAL APLICADO"}</span>
            <h2>{"Synthesized Visual References" if is_en else "Referencias Visuales Integradas"}</h2>
            <div class="ref-grid">{"".join(ref_cards)}</div>
          </div>
        </section>"""

    doc_html = ""
    if document_highlights:
        items = "".join(f"<li>{esc(h)}</li>" for h in document_highlights[:5])
        doc_html = f"""
        <div class="brief-box">
          <span class="eyebrow">{"DOCUMENT INSIGHTS" if is_en else "CONTENIDO CORPORATIVO INTEGRADO"}</span>
          <ul>{items}</ul>
        </div>"""

    service_cards = "".join(
        f"""
        <article class="card">
          <div class="card-num">0{idx + 1}</div>
          <h3>{esc(svc)}</h3>
          <p>{esc(("Tailored execution aligned with " if is_en else "Implementación a medida orientada a ") + brand_name + (" goals." if is_en else " y sus clientes."))}</p>
        </article>"""
        for idx, svc in enumerate(svcs)
    )

    nav_services = "Services" if is_en else "Servicios"
    nav_gallery = "Experience" if is_en else "Experiencia"
    nav_contact = "Contact" if is_en else "Contacto"
    cta_primary = "Start Conversation" if is_en else "Solicitar Cotización"
    cta_secondary = "Explore Capabilities" if is_en else "Explorar Servicios"
    form_name = "Full name" if is_en else "Nombre completo"
    form_email = "Email address" if is_en else "Correo electrónico"
    form_msg = "Tell us about your needs" if is_en else "Cuéntanos qué necesitas"
    form_send = "Send inquiry" if is_en else "Enviar solicitud"
    form_ok = "Inquiry registered cleanly in preview mode." if is_en else "Solicitud validada correctamente en modo vista previa."

    return f"""<!doctype html>
<html lang="{esc('en' if is_en else 'es')}">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <link rel="icon" href="data:," />
  <title>{esc(brand_name)} — {esc(tagline)}</title>
  <style>
    :root {{
      --bg: {esc(bg)};
      --surface: {esc(surface)};
      --accent: {esc(accent)};
      --text: #ffffff;
      --muted: rgba(255,255,255,0.72);
      --border: rgba(255,255,255,0.12);
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    html {{ scroll-behavior: smooth; background: var(--bg); color: var(--text); font-family: system-ui, -apple-system, 'Segoe UI', Inter, sans-serif; }}
    body {{ overflow-x: hidden; line-height: 1.55; }}
    .container {{ max-width: 1120px; margin: 0 auto; padding: 0 24px; }}
    header {{ position: fixed; inset: 0 0 auto 0; z-index: 40; backdrop-filter: blur(16px); background: rgba(5,6,10,0.72); border-bottom: 1px solid var(--border); }}
    .nav-inner {{ display: flex; align-items: center; justify-content: space-between; height: 68px; gap: 16px; }}
    .brand {{ display: flex; align-items: center; gap: 10px; font-weight: 700; letter-spacing: -0.02em; font-size: 1.05rem; color: #fff; text-decoration: none; }}
    .brand-dot {{ width: 10px; height: 10px; border-radius: 99px; background: var(--accent); box-shadow: 0 0 18px var(--accent); }}
    nav {{ display: flex; gap: 24px; align-items: center; }}
    nav a {{ color: var(--muted); text-decoration: none; font-size: 0.9rem; transition: color .2s; }}
    nav a:hover {{ color: #fff; }}
    .btn {{ display: inline-flex; align-items: center; justify-content: center; gap: 8px; padding: 12px 22px; border-radius: 999px; font-weight: 600; font-size: 0.9rem; text-decoration: none; cursor: pointer; border: none; transition: transform .2s, opacity .2s; }}
    .btn:hover {{ transform: translateY(-1px); }}
    .btn-primary {{ background: var(--accent); color: #05060A; }}
    .btn-ghost {{ background: rgba(255,255,255,0.06); color: #fff; border: 1px solid var(--border); }}
    .hero {{ position: relative; min-height: 92vh; display: flex; align-items: center; padding: 120px 0 80px; overflow: hidden; }}
    #scene {{ position: absolute; inset: 0; width: 100%; height: 100%; z-index: 0; opacity: 0.85; }}
    .hero-scrim {{ position: absolute; inset: 0; z-index: 1; background: radial-gradient(circle at 75% 45%, transparent 0%, rgba(5,6,10,0.75) 68%, var(--bg) 100%); }}
    .hero-content {{ position: relative; z-index: 2; max-width: 720px; }}
    .eyebrow {{ display: inline-block; font-family: ui-monospace, monospace; font-size: 0.72rem; letter-spacing: 0.18em; text-transform: uppercase; color: var(--accent); margin-bottom: 14px; }}
    h1 {{ font-size: clamp(2.4rem, 5.6vw, 4.4rem); line-height: 1.04; letter-spacing: -0.03em; font-weight: 700; }}
    h2 {{ font-size: clamp(1.8rem, 3.6vw, 2.8rem); line-height: 1.1; letter-spacing: -0.025em; margin-bottom: 16px; }}
    .lead {{ margin-top: 20px; color: var(--muted); font-size: 1.08rem; max-width: 600px; }}
    .hero-actions {{ margin-top: 32px; display: flex; flex-wrap: wrap; gap: 12px; }}
    .section {{ padding: 84px 0; border-top: 1px solid var(--border); position: relative; z-index: 2; background: var(--bg); }}
    .grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 20px; margin-top: 36px; }}
    .card {{ background: var(--surface); border: 1px solid var(--border); border-radius: 18px; padding: 26px; transition: border-color .2s; }}
    .card:hover {{ border-color: var(--accent); }}
    .card-num {{ font-family: ui-monospace, monospace; font-size: 0.78rem; color: var(--accent); margin-bottom: 14px; }}
    .card h3 {{ font-size: 1.2rem; margin-bottom: 10px; }}
    .card p {{ color: var(--muted); font-size: 0.92rem; }}
    .interactive-bar {{ display: flex; flex-wrap: wrap; gap: 10px; margin-top: 24px; }}
    .chip {{ padding: 8px 16px; border-radius: 999px; border: 1px solid var(--border); background: rgba(255,255,255,0.04); color: var(--muted); cursor: pointer; font-size: 0.85rem; }}
    .chip.active {{ background: var(--accent); color: #05060A; font-weight: 600; border-color: var(--accent); }}
    .stage-panel {{ margin-top: 24px; background: var(--surface); border: 1px solid var(--border); border-radius: 20px; padding: 28px; display: grid; grid-template-columns: 1fr 1fr; gap: 24px; align-items: center; }}
    .ref-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 14px; margin-top: 24px; }}
    .ref-pill {{ background: var(--surface); border: 1px solid var(--border); border-radius: 14px; padding: 16px; display: flex; flex-direction: column; gap: 6px; }}
    .ref-pill span {{ font-size: 0.78rem; color: var(--accent); font-family: ui-monospace, monospace; }}
    .brief-box {{ margin-top: 28px; background: rgba(255,255,255,0.03); border: 1px solid var(--border); border-radius: 16px; padding: 20px 24px; }}
    .brief-box ul {{ margin-left: 18px; color: var(--muted); font-size: 0.9rem; display: grid; gap: 6px; }}
    form {{ display: grid; gap: 14px; max-width: 580px; margin-top: 24px; }}
    input, textarea {{ width: 100%; background: var(--surface); border: 1px solid var(--border); border-radius: 12px; padding: 12px 14px; color: #fff; font: inherit; font-size: 0.92rem; }}
    input:focus, textarea:focus {{ outline: none; border-color: var(--accent); }}
    #form-status {{ display: none; margin-top: 12px; padding: 12px 16px; border-radius: 12px; background: rgba(16,185,129,0.15); border: 1px solid rgba(16,185,129,0.45); color: #a7f3d0; font-size: 0.88rem; }}
    footer {{ padding: 40px 0; border-top: 1px solid var(--border); color: var(--muted); font-size: 0.85rem; }}
    .footer-inner {{ display: flex; flex-wrap: wrap; justify-content: space-between; gap: 16px; }}
    @media (max-width: 760px) {{
      nav {{ display: none; }}
      .stage-panel {{ grid-template-columns: 1fr; }}
    }}
  </style>
</head>
<body>
  <header>
    <div class="container nav-inner">
      <a class="brand" href="#top"><span class="brand-dot"></span><span>{esc(brand_name)}</span></a>
      <nav>
        <a href="#services">{nav_services}</a>
        <a href="#experience">{nav_gallery}</a>
        <a href="#contact">{nav_contact}</a>
      </nav>
      <a class="btn btn-primary" href="#contact">{cta_primary}</a>
    </div>
  </header>

  <main>
    <section id="top" class="hero">
      <canvas id="scene" aria-hidden="true"></canvas>
      <div class="hero-scrim" aria-hidden="true"></div>
      <div class="container hero-content">
        <span class="eyebrow">{esc(industry)} · WEB STUDIO AI BUILD</span>
        <h1>{esc(tagline)}</h1>
        <p class="lead">{esc(description)}</p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="#contact">{cta_primary}</a>
          <a class="btn btn-ghost" href="#services">{cta_secondary}</a>
        </div>
      </div>
    </section>

    <section id="services" class="section">
      <div class="container">
        <span class="eyebrow">{nav_services}</span>
        <h2>{esc(brand_name)} — {esc("Core Capabilities" if is_en else "Propuesta de Valor y Servicios")}</h2>
        <div class="grid">{service_cards}</div>
        {doc_html}
      </div>
    </section>

    <section id="experience" class="section">
      <div class="container">
        <span class="eyebrow">{nav_gallery}</span>
        <h2>{esc("Interactive Experience Preview" if is_en else "Módulo Interactivo de Demostración")}</h2>
        <div class="interactive-bar" id="mode-tabs">
          <button class="chip active" data-mode="0">{esc(svcs[0])}</button>
          <button class="chip" data-mode="1">{esc(svcs[1] if len(svcs) > 1 else svcs[0])}</button>
          <button class="chip" data-mode="2">{esc(svcs[2] if len(svcs) > 2 else svcs[0])}</button>
        </div>
        <div class="stage-panel">
          <div>
            <span class="eyebrow" id="stage-tag">01 / {esc(industry)}</span>
            <h3 id="stage-title" style="font-size:1.5rem;margin-bottom:10px;">{esc(svcs[0])}</h3>
            <p id="stage-desc" style="color:var(--muted);font-size:0.95rem;">{esc(description)}</p>
          </div>
          <div style="border:1px solid var(--border);border-radius:14px;padding:24px;background:rgba(255,255,255,0.03);font-family:ui-monospace,monospace;font-size:0.82rem;color:var(--accent);">
            <div>BRAND: {esc(brand_name)}</div>
            <div>SECTOR: {esc(industry)}</div>
            <div>THEME: {esc(theme_variant.upper())}</div>
            <div>ASSETS: 100% PROCEDURAL / ZERO EXTERNAL HOTLINKS</div>
          </div>
        </div>
      </div>
    </section>

    {refs_html}

    <section id="contact" class="section">
      <div class="container">
        <span class="eyebrow">{nav_contact}</span>
        <h2>{esc("Let's build together" if is_en else "Inicia tu conversación con " + brand_name)}</h2>
        <p class="lead">{esc(contact_email)} · {esc(contact_phone)}</p>
        <form id="lead-form">
          <input type="text" required placeholder="{form_name}" />
          <input type="email" required placeholder="{form_email}" />
          <textarea rows="3" required placeholder="{form_msg}"></textarea>
          <button type="submit" class="btn btn-primary" style="width:fit-content;">{form_send}</button>
          <div id="form-status" role="status">{form_ok}</div>
        </form>
      </div>
    </section>
  </main>

  <footer>
    <div class="container footer-inner">
      <span>© {datetime.datetime.now().year} {esc(brand_name)} · {esc(industry)}</span>
      <span>{esc(contact_email)}</span>
    </div>
  </footer>

  <script>
    // Procedural Canvas Motion Engine (100% original, zero external media)
    (function() {{
      const canvas = document.getElementById('scene');
      const ctx = canvas.getContext('2d');
      const accent = getComputedStyle(document.documentElement).getPropertyValue('--accent').trim() || '#22D3EE';
      const variant = {json.dumps(theme_variant)};
      let w = 0, h = 0, t = 0;
      const resize = () => {{ w = canvas.width = canvas.offsetWidth; h = canvas.height = canvas.offsetHeight; }};
      resize();
      window.addEventListener('resize', resize);
      const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      function draw() {{
        ctx.clearRect(0, 0, w, h);
        const cx = w * 0.72, cy = h * 0.48;
        for (let i = 0; i < 6; i++) {{
          const r = 70 + i * 38 + Math.sin(t + i * 0.7) * 10;
          ctx.beginPath();
          if (variant === 'helix') {{
            for (let a = 0; a < 40; a++) {{
              const y = (a / 39) * h;
              const x = cx + Math.sin(a * 0.35 + t + i) * (50 + i * 16);
              if (a === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
            }}
          }} else if (variant === 'rain') {{
            const rx = ((i * 197 + t * 40) % Math.max(w, 1));
            ctx.moveTo(rx, 0); ctx.lineTo(rx - 30, h);
          }} else {{
            for (let s = 0; s <= 6; s++) {{
              const ang = (s / 6) * Math.PI * 2 + t * (i % 2 === 0 ? 0.25 : -0.18);
              const px = cx + Math.cos(ang) * r;
              const py = cy + Math.sin(ang) * r * 0.62;
              if (s === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
            }}
          }}
          ctx.strokeStyle = accent;
          ctx.globalAlpha = 0.12 + (i === 2 ? 0.22 : 0.06);
          ctx.lineWidth = i === 2 ? 2 : 1;
          ctx.stroke();
        }}
        ctx.globalAlpha = 1;
        if (!reduced) {{ t += 0.014; requestAnimationFrame(draw); }}
      }}
      draw();
    }})();

    // Interactive Experience Tabs
    const tabData = {json.dumps([{"tag": f"0{i+1} / {industry}", "title": s, "desc": f"{brand_name}: {s} — {description}"} for i, s in enumerate(svcs[:3])], ensure_ascii=False)};
    document.querySelectorAll('#mode-tabs .chip').forEach((btn) => {{
      btn.addEventListener('click', () => {{
        document.querySelectorAll('#mode-tabs .chip').forEach((b) => b.classList.remove('active'));
        btn.classList.add('active');
        const item = tabData[Number(btn.dataset.mode)] || tabData[0];
        document.getElementById('stage-tag').textContent = item.tag;
        document.getElementById('stage-title').textContent = item.title;
        document.getElementById('stage-desc').textContent = item.desc;
      }});
    }});

    // Lead form preview validation
    document.getElementById('lead-form').addEventListener('submit', (e) => {{
      e.preventDefault();
      document.getElementById('form-status').style.display = 'block';
    }});
  </script>
</body>
</html>
"""


def register_generated_project(
    *,
    slug: str,
    name: str,
    project_type: str,
    industry: str,
    html_content: str,
    spec_markdown: str,
    antigravity_prompt: str,
    references: List[Dict[str, Any]],
    company_brief: Dict[str, Any],
    engine_used: str,
    source_prompt_id: Optional[str] = None,
    thumbnail_url: Optional[str] = None,
) -> Dict[str, Any]:
    init_db()
    slug = validate_slug(slug)
    proj_dir = project_dir(slug, create=True)
    os.makedirs(proj_dir, exist_ok=True)

    index_path = project_file(slug, "index.html")
    spec_path = project_file(slug, "SPECIFICATION.md")
    prompt_path = project_file(slug, "ANTIGRAVITY_PROMPT.md")
    meta_path = project_file(slug, "project.json")

    with open(index_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    with open(spec_path, "w", encoding="utf-8") as f:
        f.write(spec_markdown)
    with open(prompt_path, "w", encoding="utf-8") as f:
        f.write(antigravity_prompt)

    now = datetime.datetime.now(datetime.timezone.utc).isoformat()
    preview_origin = os.environ.get("WEB_STUDIO_PREVIEW_ORIGIN", "http://127.0.0.1:8001")
    preview_url = f"{preview_origin}/p/{slug}/index.html"

    meta = {
        "slug": slug,
        "name": name,
        "project_type": project_type,
        "industry": industry,
        "source_prompt_id": source_prompt_id,
        "references": references,
        "company_brief": company_brief,
        "engine_used": engine_used,
        "preview_url": preview_url,
        "thumbnail_url": thumbnail_url,
        "updated_at": now,
    }
    with open(meta_path, "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)

    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        """
        INSERT INTO projects (
            slug, name, project_type, industry, source_prompt_id, references_json,
            company_brief_json, engine_used, preview_url, thumbnail_url, spec_path,
            created_at, updated_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT(slug) DO UPDATE SET
            name=excluded.name,
            industry=excluded.industry,
            references_json=excluded.references_json,
            company_brief_json=excluded.company_brief_json,
            engine_used=excluded.engine_used,
            preview_url=excluded.preview_url,
            thumbnail_url=COALESCE(excluded.thumbnail_url, projects.thumbnail_url),
            spec_path=excluded.spec_path,
            updated_at=excluded.updated_at
        """,
        (
            slug, name, project_type, industry, source_prompt_id,
            json.dumps(references, ensure_ascii=False),
            json.dumps(company_brief, ensure_ascii=False),
            engine_used, preview_url, thumbnail_url, spec_path, now, now,
        ),
    )

    if source_prompt_id:
        cur.execute(
            """
            UPDATE prompts
            SET generation_status = 'generated',
                preview_slug = ?,
                thumbnail_url = COALESCE(?, thumbnail_url)
            WHERE id = ?
            """,
            (slug, thumbnail_url, source_prompt_id),
        )

    conn.commit()
    conn.close()
    return meta


FIVE_CATEGORY_DEMOS = [
    {
        "slug": "demo-ember-bun",
        "source_prompt_id": "01-sites__01-emberbun-burger-stack",
        "name": "Ember & Bun — Smash Burger Kitchen",
        "industry": "Restaurantes & Gastronomía",
        "tagline": "Burgers, stacked one layer at a time.",
        "description": "Cocina artesanal de smash burgers con experiencia visual oscura, armado interactivo por capas y pedidos directos en minutos.",
        "services": ["Double Smash Clásica", "Truffle & Smoked Cheddar", "Pedidos Express a Mesa y Domicilio"],
        "accent": "#F59E0B",
        "bg": "#080605",
        "surface": "#14100D",
        "theme_variant": "hex",
    },
    {
        "slug": "demo-novu-couture",
        "source_prompt_id": "01-sites__17-novu-fox-couture",
        "name": "Novu® Studio — Digital Fashion",
        "industry": "E-Commerce & Moda",
        "tagline": "Sculpted streetwear for the new silhouette.",
        "description": "Casa editorial de moda contemporánea con lookbook interactivo, selección de colecciones limitadas y checkout sin fricción.",
        "services": ["Colección Cápsula 01", "Sastrería Avant-Garde", "Envíos Internacionales D2C"],
        "accent": "#FB923C",
        "bg": "#0A0908",
        "surface": "#161412",
        "theme_variant": "hex",
    },
    {
        "slug": "demo-harborlux",
        "source_prompt_id": "01-sites__31-harborlux-penthouse-rain",
        "name": "Harborlux — Skyline Residences",
        "industry": "Inmobiliaria & Arquitectura",
        "tagline": "Claim your summit above the harbour.",
        "description": "Residencias privadas de alta gama con recorridos arquitectónicos nocturnos, tipologías panorámicas y visitas privadas.",
        "services": ["Penthouses Dúplex", "Sky Amenities & Spa", "Asesoría Privada para Inversionistas"],
        "accent": "#38BDF8",
        "bg": "#05070D",
        "surface": "#0C111E",
        "theme_variant": "rain",
    },
    {
        "slug": "demo-nightward",
        "source_prompt_id": "01-sites__10-nightward-velvet-shield-landing",
        "name": "Nightward — Cloud Defense SaaS",
        "industry": "SaaS & Tecnología",
        "tagline": "Calm defence for high-velocity teams.",
        "description": "Plataforma empresarial de ciberseguridad en la nube con monitoreo continuo, cumplimiento automático y arquitectura zero-trust.",
        "services": ["Detección en Tiempo Real", "Cumplimiento SOC2 / ISO", "Respuesta Automatizada 24/7"],
        "accent": "#22D3EE",
        "bg": "#05060A",
        "surface": "#0B0F1A",
        "theme_variant": "hex",
    },
    {
        "slug": "demo-solvane",
        "source_prompt_id": "01-sites__114-solvane-dna-helix",
        "name": "Solvane — Cellular Longevity Lab",
        "industry": "Salud & Bienestar",
        "tagline": "Cell science that renews every body.",
        "description": "Clínica de medicina preventiva y biotecnología celular enfocada en biomarcadores avanzados, diagnósticos y protocolos personalizados.",
        "services": ["Panel de Biomarcadores", "Protocolos de Longevidad", "Seguimiento Clínico Digital"],
        "accent": "#34D399",
        "bg": "#060908",
        "surface": "#0D1512",
        "theme_variant": "helix",
    },
]


def generate_five_category_demos() -> List[Dict[str, Any]]:
    created = []
    for d in FIVE_CATEGORY_DEMOS:
        html_code = build_standalone_site_html(
            brand_name=d["name"],
            industry=d["industry"],
            tagline=d["tagline"],
            description=d["description"],
            services=d["services"],
            accent=d["accent"],
            bg=d["bg"],
            surface=d["surface"],
            theme_variant=d["theme_variant"],
            contact_email=f"hola@{d['slug']}.demo",
            language="es",
        )
        spec_md = (
            f"# Especificación — {d['name']}\n\n"
            f"- **Categoría:** {d['industry']}\n"
            f"- **Prompt origen (privado):** `{d['source_prompt_id']}`\n"
            f"- **Motor:** Antigravity Web Studio AI (Standalone HTML/CSS/Canvas sin medios externos)\n"
            f"- **Servicios:** {', '.join(d['services'])}\n"
        )
        ag_prompt = (
            f"Construir sitio web ejecutable para {d['name']} ({d['industry']}). "
            f"Titular: '{d['tagline']}'. Paleta: fondo {d['bg']}, acento {d['accent']}. "
            f"Servicios: {', '.join(d['services'])}. Sin dependencias ni medios sin licencia."
        )
        meta = register_generated_project(
            slug=d["slug"],
            name=d["name"],
            project_type="catalog_demo",
            industry=d["industry"],
            html_content=html_code,
            spec_markdown=spec_md,
            antigravity_prompt=ag_prompt,
            references=[{"prompt_id": d["source_prompt_id"], "name": d["name"], "traits": ["cover", "colors", "layout"]}],
            company_brief=d,
            engine_used="antigravity_local",
            source_prompt_id=d["source_prompt_id"],
            thumbnail_url=f"/thumbnails/{d['slug']}.png",
        )
        created.append(meta)
    return created


async def check_ollama_status() -> Dict[str, Any]:
    try:
        async with httpx.AsyncClient(timeout=2.0) as client:
            r = await client.get("http://127.0.0.1:11434/api/tags")
            if r.status_code == 200:
                models = [m.get("name") for m in r.json().get("models", []) if m.get("name")]
                return {"online": True, "endpoint": "http://127.0.0.1:11434", "models": models}
    except Exception:
        pass
    return {"online": False, "endpoint": "http://127.0.0.1:11434", "models": []}


async def try_ollama_copy_enrichment(model: str, company_name: str, industry: str, description: str, lang: str) -> Optional[str]:
    prompt = (
        f"Write one concise, high-impact hero tagline (max 10 words, no quotes, in {'English' if lang=='en' else 'Spanish'}) "
        f"for a company named '{company_name}' in the '{industry}' industry. Context: {description[:300]}"
    )
    try:
        async with httpx.AsyncClient(timeout=25.0) as client:
            r = await client.post(
                "http://127.0.0.1:11434/api/generate",
                json={"model": model, "prompt": prompt, "think": False, "stream": False},
            )
            if r.status_code == 200:
                text = (r.json().get("response") or "").strip().splitlines()[0].strip(' "\'')
                if 8 <= len(text) <= 110:
                    return text
    except Exception:
        pass
    return None
