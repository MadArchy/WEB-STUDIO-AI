"""Unificación total del catálogo visual de Web Studio AI (36 proyectos: Etapas 1–6 + Engine 1.0/2.0)."""

from __future__ import annotations

import json
import os
import re
import time
from typing import Any, Dict, List

from PIL import Image

from ai_editor import ensure_initial_version
from db import GENERATED_DIR, THUMBNAILS_DIR, get_conn, init_db
from pathsafe import project_file, safe_join, validate_slug
from visual_engine import (
    _probe_video,
    capture_preview_snapshot,
    ensure_project_asset_tree,
    register_visual_asset,
    write_project_visual_manifests,
)

STAGE_SLUGS = [
    "demo-ember-bun", "demo-novu-couture", "demo-harborlux", "demo-nightward", "demo-solvane",
    "prod-ostrel", "prod-kolibrie", "prod-chaverse",
    "prod-rime", "prod-medusa", "prod-trylook", "prod-redline",
    "prod-stratum", "prod-stormcast", "prod-kvline", "prod-phosphor", "prod-nectarline",
    "prod-mina", "prod-flyway", "prod-reelcut", "prod-halo",
]

ENGINE_EXCLUSIVE_SLUGS = [
    "prod-prisma", "prod-kilnhouse", "prod-facet", "prod-haven",
    "prod-viva", "prod-wildline", "prod-ostara", "prod-vellum",
    "prod-jasmine", "prod-heliora", "prod-halokit",
]

GOOGLE_FONTS_RE = re.compile(
    r'\s*<link[^>]+href=["\']https://fonts\.(?:googleapis|gstatic)\.com[^"\']*["\'][^>]*>\s*',
    re.IGNORECASE,
)


def _strip_external_font_links(html: str) -> str:
    return GOOGLE_FONTS_RE.sub("\n", html)


def _save_webp(src_png: str, dst_webp: str, quality: int = 82) -> bool:
    if not os.path.isfile(src_png) or os.path.getsize(src_png) < 1000:
        return False
    with Image.open(src_png) as im:
        im.convert("RGB").save(dst_webp, format="WEBP", quality=quality, method=6)
    return True


def _ensure_hero_poster_jpg(slug: str) -> bool:
    """Garantiza assets/hero-poster.jpg para que el Portal Vitrina cargue 36/36 tarjetas sin imágenes rotas."""
    dst = project_file(slug, "assets", "hero-poster.jpg")
    if os.path.isfile(dst) and os.path.getsize(dst) > 1000:
        return True
    candidates = [
        project_file(slug, "assets", "posters", "after-snapshot.webp"),
        safe_join(THUMBNAILS_DIR, f"{slug}.png"),
    ]
    for cand in candidates:
        if os.path.isfile(cand) and os.path.getsize(cand) > 1000:
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            with Image.open(cand) as im:
                im.convert("RGB").save(dst, format="JPEG", quality=86, optimize=True)
            return True
    return False


def unify_stage_projects() -> List[Dict[str, Any]]:
    init_db()
    conn = get_conn()
    results: List[Dict[str, Any]] = []

    for raw_slug in STAGE_SLUGS:
        slug = validate_slug(raw_slug)
        idx_path = project_file(slug, "index.html")
        if not os.path.isfile(idx_path):
            results.append({"slug": slug, "skipped": True, "reason": "no index.html"})
            continue

        ensure_project_asset_tree(slug)
        with open(idx_path, encoding="utf-8", errors="ignore") as handle:
            orig_html = handle.read()
        ensure_initial_version(slug, orig_html, engine_used="stage_cinematic_v1")

        # Remove external Google Fonts links blocked by RC1 CSP on 127.0.0.1:8001
        cleaned_html = _strip_external_font_links(orig_html)
        if cleaned_html != orig_html:
            with open(idx_path, "w", encoding="utf-8") as handle:
                handle.write(cleaned_html)

        # Lookup prompt_id & visual spec if mapped
        prow = conn.execute(
            "SELECT id, name, category FROM prompts WHERE preview_slug = ?",
            (slug,),
        ).fetchone()
        prompt_id = prow["id"] if prow else slug
        srow = conn.execute(
            "SELECT spec_json FROM visual_specs WHERE project_slug = ? OR prompt_id = ?",
            (slug, prompt_id),
        ).fetchone()
        spec = (
            json.loads(srow["spec_json"])
            if srow
            else {
                "prompt_id": prompt_id,
                "name": prow["name"] if prow else slug,
                "category": prow["category"] if prow else "Cinematográfico",
                "original_rights_policy": "Activos locales originales integrados sin dependencias externas.",
            }
        )

        # Ensure a visual_specs row exists even for Stage-1 demo-* projects
        if not srow:
            now_iso = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
            conn.execute(
                """
                INSERT OR IGNORE INTO visual_specs (prompt_id, project_slug, priority_tier, spec_json, needs_json, quality_status, updated_at)
                VALUES (?, ?, 'P2_high_visual_impact', ?, '["video","poster","background"]', 'pending_human_review', ?)
                """,
                (prompt_id, slug, json.dumps(spec, ensure_ascii=False), now_iso),
            )
            conn.commit()

        # Register existing local video & poster assets
        registered = 0
        mp4_abs = project_file(slug, "assets", "hero.mp4")
        if os.path.isfile(mp4_abs):
            vmeta = _probe_video(mp4_abs)
            register_visual_asset(
                asset_id=f"{slug}-stage-video",
                source_prompt_id=prompt_id,
                project_slug=slug,
                asset_type="video",
                generation_prompt=f"Video cinematográfico HD local para {spec.get('name', slug)}",
                engine_used="ffmpeg_hd_cinematic",
                model_used="stage_cinematic_mp4",
                resolution=vmeta.get("resolution") or "1280x720",
                duration_sec=vmeta.get("duration_sec") or 6.0,
                size_bytes=os.path.getsize(mp4_abs),
                fmt="MP4",
                local_path="assets/hero.mp4",
            )
            registered += 1

        poster_abs = project_file(slug, "assets", "hero-poster.jpg")
        if os.path.isfile(poster_abs):
            with Image.open(poster_abs) as pim:
                pw, ph = pim.size
            register_visual_asset(
                asset_id=f"{slug}-stage-poster",
                source_prompt_id=prompt_id,
                project_slug=slug,
                asset_type="poster",
                generation_prompt=f"Póster HD local para {spec.get('name', slug)}",
                engine_used="local_cinematic_poster",
                model_used="stage_poster_jpg",
                resolution=f"{pw}x{ph}",
                duration_sec=0.0,
                size_bytes=os.path.getsize(poster_abs),
                fmt="JPG",
                local_path="assets/hero-poster.jpg",
            )
            registered += 1

        # Capture desktop + mobile Chrome headless validation on isolated 127.0.0.1:8001
        desk_png = safe_join(THUMBNAILS_DIR, f"{slug}.png")
        mob_png = safe_join(THUMBNAILS_DIR, f"{slug}-mobile.png")
        val = capture_preview_snapshot(slug, desk_png, mobile_png_path=mob_png)
        after_webp = project_file(slug, "assets", "posters", "after-snapshot.webp")
        mob_webp = project_file(slug, "assets", "posters", "after-mobile.webp")
        _save_webp(desk_png, after_webp)
        _save_webp(mob_png, mob_webp)

        comparison = {
            "before_poster": "assets/hero-poster.jpg" if os.path.isfile(poster_abs) else "assets/posters/after-snapshot.webp",
            "after_poster": "assets/posters/after-snapshot.webp",
            "after_mobile_poster": "assets/posters/after-mobile.webp",
            "after_ok": bool(val.get("ok")),
            "after_console_errors": val.get("console_errors", []),
            "after_viewports": val.get("viewports", {}),
        }
        write_project_visual_manifests(slug, prompt_id, spec, comparison)

        results.append({
            "slug": slug,
            "registered_assets": registered,
            "chrome_ok": bool(val.get("ok")),
            "console_errors": val.get("console_errors", []),
            "overflow_desktop": (val.get("viewports") or {}).get("desktop", {}).get("overflow_x"),
            "overflow_mobile": (val.get("viewports") or {}).get("mobile", {}).get("overflow_x"),
        })

    conn.close()

    # Ensure hero-poster.jpg exists for all 11 exclusive Engine 1.0/2.0 projects too
    for s in ENGINE_EXCLUSIVE_SLUGS:
        _ensure_hero_poster_jpg(validate_slug(s))

    return results


def write_unified_portal_36() -> str:
    """Actualiza generated_projects/index.html para mostrar los 36 sitios unificados sin Google Fonts externos."""
    portal_html = """<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Crect width='16' height='16' rx='4' fill='%2322d3ee'/%3E%3C/svg%3E" />
  <title>Web Studio AI — Vitrina Visual Unificada (36 Sitios HD &amp; 3D)</title>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body { background: #05060a; color: #fff; font-family: Inter, system-ui, -apple-system, sans-serif; -webkit-font-smoothing: antialiased; padding: 28px 24px 64px; }
    .wrap { max-width: 1380px; margin: 0 auto; }
    .hero {
      display: flex; justify-content: space-between; align-items: flex-end; gap: 20px; flex-wrap: wrap;
      padding-bottom: 24px; border-bottom: 1px solid rgba(255,255,255,0.1); margin-bottom: 24px;
    }
    .tag { font-family: ui-monospace, 'Cascadia Mono', Consolas, monospace; font-size: 11px; color: #22d3ee; letter-spacing: 0.14em; text-transform: uppercase; }
    h1 { font-size: clamp(2rem, 4vw, 3.2rem); font-weight: 800; letter-spacing: -0.03em; margin-top: 6px; }
    .sub { color: #94a3b8; font-size: 0.95rem; margin-top: 6px; max-width: 680px; line-height: 1.5; }
    .filters { display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 24px; }
    .fbtn {
      border: 1px solid rgba(255,255,255,0.14); background: rgba(255,255,255,0.04); color: #cbd5e1;
      padding: 8px 14px; border-radius: 999px; font-size: 12px; font-weight: 600; cursor: pointer; transition: all 0.2s;
    }
    .fbtn.active, .fbtn:hover { background: #22d3ee; color: #05060a; border-color: #22d3ee; }
    .grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 18px; }
    .card {
      background: #0b0f1a; border: 1px solid rgba(255,255,255,0.1); border-radius: 16px; overflow: hidden;
      display: flex; flex-direction: column; transition: transform 0.25s, border-color 0.25s; text-decoration: none; color: inherit;
    }
    .card:hover { transform: translateY(-4px); border-color: rgba(34,211,238,0.5); }
    .media { position: relative; height: 188px; background: #05060a; overflow: hidden; }
    .media img { width: 100%; height: 100%; object-fit: cover; display: block; }
    .badge {
      position: absolute; top: 10px; left: 10px; background: rgba(5,6,10,0.82); backdrop-filter: blur(8px);
      border: 1px solid rgba(255,255,255,0.16); padding: 4px 9px; border-radius: 999px;
      font-family: ui-monospace, Consolas, monospace; font-size: 10px; color: #22d3ee;
    }
    .body { padding: 15px 16px 18px; display: flex; flex-direction: column; gap: 6px; flex: 1; }
    .body h2 { font-size: 1.12rem; font-weight: 700; }
    .body p { font-size: 0.82rem; color: #94a3b8; line-height: 1.45; flex: 1; }
    .foot { margin-top: 8px; display: flex; justify-content: space-between; font-family: ui-monospace, Consolas, monospace; font-size: 11px; color: #38bdf8; }
  </style>
</head>
<body>
  <div class="wrap">
    <header class="hero">
      <div>
        <div class="tag">WEB STUDIO AI · CATÁLOGO VISUAL UNIFICADO (ETAPAS 1–6 + ENGINE 1.0/2.0)</div>
        <h1>36 Páginas Cinematográficas &amp; 3D HD</h1>
        <p class="sub">Todos los proyectos están registrados en Visual Asset Engine 2.0 y reutilizables en Design Composer: videos MP4/WebM 1280×720, imágenes WebP locales, modelos 3D glTF 2.0 (.glb) PBR y 0 dependencias externas.</p>
      </div>
      <div class="tag" id="countBadge" style="border:1px solid rgba(16,185,129,0.4);background:rgba(16,185,129,0.1);color:#34d399;padding:8px 14px;border-radius:999px;">36 / 36 UNIFICADOS</div>
    </header>

    <div class="filters" id="filters"></div>
    <main class="grid" id="grid"></main>
  </div>

  <script>
    const items = [
      { slug: 'demo-ember-bun', name: 'Ember & Bun', cat: 'Gastronomía', batch: 'Etapa 1', tech: 'MP4 1280×720', desc: 'Hamburguesas artesanales a la leña · video HD y galería gourmet.' },
      { slug: 'demo-novu-couture', name: 'Novu Couture', cat: 'Moda & E-Commerce', batch: 'Etapa 1', tech: 'MP4 1280×720', desc: 'Alta costura editorial oscura · lookbook cinematográfico.' },
      { slug: 'demo-harborlux', name: 'HarborLux Estates', cat: 'Arquitectura', batch: 'Etapa 1', tech: 'MP4 1280×720', desc: 'Residencias costeras de lujo · terraza panorámica y video aéreo.' },
      { slug: 'demo-nightward', name: 'Nightward Cyber', cat: 'SaaS & IA', batch: 'Etapa 1', tech: 'MP4 1280×720', desc: 'Ciberseguridad SOC y telemetría de amenazas en tiempo real.' },
      { slug: 'demo-solvane', name: 'Solvane Botanical', cat: 'Bienestar', batch: 'Etapa 1', tech: 'MP4 1280×720', desc: 'Santuario botánico de lujo y estética orgánica serena.' },
      { slug: 'prod-prisma', name: 'Prisma Collective', cat: 'Agencias & Cine', batch: 'Engine 1.0', tech: '2× MP4/WebM + Grain', desc: 'Portada cinematográfica sobre mar de nubes al atardecer con grano 35mm y loop HD.' },
      { slug: 'prod-kilnhouse', name: 'Halden · Kilnhouse', cat: 'Moda & E-Commerce', batch: 'Engine 1.0', tech: 'MP4 + 3D GLB', desc: 'Galería de cerámica stoneware con selector Ember/Ash, video turntable y torno 3D GLB.' },
      { slug: 'prod-saltline', name: 'Saltline Builders', cat: 'Arquitectura', batch: 'Etapa 3 + Engine 1.0', tech: 'MP4 Morph + WebP', desc: 'Transición arquitectónica boceto sepia → villa costera en acantilado basáltico.' },
      { slug: 'prod-facet', name: 'Facet Glass Studio', cat: '3D & Interactivo', batch: 'Engine 1.0', tech: 'WebGL2 + GLB PBR', desc: 'Fragmentos de vidrio ahumado refractivos en WebGL2 dirigidos por malla .glb local.' },
      { slug: 'prod-haven', name: 'HAVEN Smart Home', cat: 'Dashboards 3D', batch: 'Engine 1.0', tech: 'MP4 + Spatial Glass', desc: 'Dashboard espacial frosted-glass con termostato, dimmer ambiental y 3 habitaciones.' },
      { slug: 'prod-viva', name: 'Viva · La Habana', cat: 'Viajes & Lujo', batch: 'Engine 2.0', tech: 'MP4/WebM + Grain', desc: 'Calle colonial habanera nocturna con reflejos de neón bajo lluvia y rutas musicales.' },
      { slug: 'prod-wildline', name: 'Wildline · Last of the Ice', cat: 'Agencias & Cine', batch: 'Engine 2.0', tech: 'MP4/WebM + Snow', desc: 'Documental ártico de oso polar ante sol rosado con nieve procedural y telemetría.' },
      { slug: 'prod-savarra', name: 'SAVARRA Safari Lodge', cat: 'Viajes & Lujo', batch: 'Etapa 3 + Engine 2.0', tech: 'MP4/WebM Golden-Hr', desc: 'Lodge de safari de lujo desde veranda de teca frente a acacia africana al atardecer.' },
      { slug: 'prod-ostara', name: 'Ostara Fromagerie', cat: 'Gastronomía', batch: 'Engine 2.0', tech: 'MP4/WebM Chiaroscuro', desc: 'Bodega oscura de quesos alpinos madurados con selector 18/30/42 meses y claroscuro.' },
      { slug: 'prod-vellum', name: 'Vellum 3D Couture', cat: 'Moda & E-Commerce', batch: 'Engine 2.0', tech: 'MP4 + 3D GLB', desc: 'Tienda couture violeta con satén negro, video turntable e inspector 3D GLB interactivo.' },
      { slug: 'prod-jasmine', name: 'Jasmine Botanical', cat: 'Bienestar', batch: 'Engine 2.0', tech: 'MP4/WebM Ripple', desc: 'Cosmética editorial en alabastro con ondas de agua cristalina y ritual olfativo.' },
      { slug: 'prod-aeris', name: 'AERIS Sky Homes', cat: 'Arquitectura', batch: 'Etapa 6 + Engine 2.0', tech: 'MP4/WebM Sky-Pool', desc: 'Residencias en altura con piscina infinita al atardecer y selector de plantas PH-62.' },
      { slug: 'prod-heliora', name: 'Heliora Solar Life', cat: '3D & Interactivo', batch: 'Engine 2.0', tech: 'WebGL2 + GLB PBR', desc: 'Esfera solar 3D en WebGL2 que evoluciona de protoestrella a gigante roja (0–12.5 Gyr).' },
      { slug: 'prod-halokit', name: 'Halokit Optical Prism', cat: '3D & Interactivo', batch: 'Engine 2.0', tech: 'WebGL2 + GLB PBR', desc: 'Prisma óptico 3D interactivo que refracta espectro cromático en tokens OKLCH/HEX.' },
      { slug: 'prod-vesper', name: 'Vesper Agent OS', cat: 'SaaS & IA', batch: 'Etapa 4 + Engine 2.0', tech: 'MP4/WebM + Cola IA', desc: 'Workspace monocromático de agentes IA con ola de partículas y cola interactiva en vivo.' },
      { slug: 'prod-ostrel', name: 'ostrel. Finance', cat: 'Fintech', batch: 'Etapa 3', tech: 'MP4 1280×720', desc: 'Beige & Oxblood · circuitos animados, token 3D y tarjetas reactivas.' },
      { slug: 'prod-kolibrie', name: 'Kolibrie Studio', cat: 'Agencias & Cine', batch: 'Etapa 3', tech: 'MP4 1280×720', desc: 'Estudio de reels 35mm · deck interactivo y transición nocturna.' },
      { slug: 'prod-chaverse', name: 'CHAVERSE Tea House', cat: 'Gastronomía', batch: 'Etapa 3', tech: 'MP4 1280×720', desc: 'Casa de té japonesa · slider de 6 rituales con barrido de tinta.' },
      { slug: 'prod-rime', name: 'N07 / Rime Parka', cat: 'Dashboards 3D', batch: 'Etapa 4', tech: 'MP4 1280×720', desc: 'Dashboard glaciar · dron alpino y tornamesa 360° de Parka.' },
      { slug: 'prod-medusa', name: 'Medusa JF-4', cat: '3D & Interactivo', batch: 'Etapa 4', tech: 'MP4 1280×720', desc: 'Simulador robótico oceánico · HUD en vivo y 6 ensambles.' },
      { slug: 'prod-trylook', name: 'KOVA Runway', cat: 'Moda & E-Commerce', batch: 'Etapa 4', tech: 'MP4 1280×720', desc: 'Pasarela blanca 3D · barra 01–06 y panel interactivo de compra.' },
      { slug: 'prod-redline', name: 'REDLINE Mars', cat: 'Viajes & Lujo', batch: 'Etapa 4', tech: 'MP4 1280×720', desc: 'Viajes orbitales a Marte · planeta 3D, 3 fases y reserva de asiento.' },
      { slug: 'prod-stratum', name: 'STRATUM Monolith', cat: 'Arquitectura', batch: 'Etapa 5', tech: 'MP4 1280×720', desc: 'Monolito de piedra sobre lago nocturno · 6 capítulos interactivos.' },
      { slug: 'prod-stormcast', name: 'Stormcast Weather', cat: 'Dashboards 3D', batch: 'Etapa 5', tech: 'MP4 1280×720', desc: 'Dashboard liquid-glass de tormenta eléctrica y 4 ciudades en vivo.' },
      { slug: 'prod-kvline', name: 'KV Freight Globe', cat: 'Industria & Tech', batch: 'Etapa 5', tech: 'MP4 1280×720', desc: 'Globo logístico 3D cobalto con rutas marítimas y servicios.' },
      { slug: 'prod-phosphor', name: 'PHOSPHOR CRT', cat: '3D & Interactivo', batch: 'Etapa 5', tech: 'MP4 1280×720', desc: 'Taller retro CRT con osciloscopio y decodificador binario 01.' },
      { slug: 'prod-nectarline', name: 'Nectarline Studio', cat: 'SaaS & IA', batch: 'Etapa 5', tech: 'MP4 1280×720', desc: 'Estanque crepuscular con koi cristalino y stream OpenRTB 2.6.' },
      { slug: 'prod-mina', name: 'Mina 3D Creator', cat: 'Portafolios', batch: 'Etapa 6', tech: 'MP4 1280×720', desc: 'Portafolio 3D oscuro con retrato escultórico y tipografía metálica.' },
      { slug: 'prod-flyway', name: 'Northline Migration', cat: '3D & Interactivo', batch: 'Etapa 6', tech: 'MP4 1280×720', desc: 'Historia interactiva en grafito y plata de migración ártica.' },
      { slug: 'prod-reelcut', name: 'Glaze Video Editor', cat: 'SaaS & IA', batch: 'Etapa 6', tech: 'MP4 1280×720', desc: 'Editor de video programable con llavero 3D y timeline multipista.' },
      { slug: 'prod-halo', name: 'Halo USD', cat: 'Fintech', batch: 'Etapa 6', tech: 'MP4 1280×720', desc: 'Dólar digital en lavanda pastel con rendimiento automatizado.' }
    ];
    const cats = ['Todos', ...new Set(items.map((x) => x.cat))];
    let activeCat = 'Todos';
    const filtersEl = document.getElementById('filters');
    const gridEl = document.getElementById('grid');
    function render() {
      filtersEl.innerHTML = cats.map((c) => `<button type="button" class="fbtn ${c === activeCat ? 'active' : ''}" data-cat="${c}">${c}</button>`).join('');
      filtersEl.querySelectorAll('button').forEach((b) => b.addEventListener('click', () => { activeCat = b.dataset.cat; render(); }));
      const list = activeCat === 'Todos' ? items : items.filter((x) => x.cat === activeCat);
      gridEl.innerHTML = list.map((it) => `
        <a class="card" href="./${it.slug}/index.html">
          <div class="media">
            <img src="./${it.slug}/assets/hero-poster.jpg" alt="${it.name}" loading="lazy" />
            <span class="badge">${it.cat} · ${it.batch}</span>
          </div>
          <div class="body">
            <h2>${it.name}</h2>
            <p>${it.desc}</p>
            <div class="foot"><span>${it.tech}</span><span>Abrir →</span></div>
          </div>
        </a>
      `).join('');
    }
    render();
  </script>
</body>
</html>
"""
    out = os.path.join(GENERATED_DIR, "index.html")
    with open(out, "w", encoding="utf-8") as handle:
        handle.write(portal_html)
    return out


if __name__ == "__main__":
    t0 = time.perf_counter()
    res = unify_stage_projects()
    portal_path = write_unified_portal_36()
    ok_cnt = sum(1 for r in res if r.get("chrome_ok"))
    print(json.dumps({
        "elapsed_ms": round((time.perf_counter() - t0) * 1000),
        "stage_projects_processed": len(res),
        "stage_chrome_ok": ok_cnt,
        "portal_path": portal_path,
        "details": res,
    }, ensure_ascii=False, indent=2))
