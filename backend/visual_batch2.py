"""Visual Asset Engine 2.0 — Auditoría del Lote Piloto + Producción Real del Segundo Lote (10 proyectos)."""

from __future__ import annotations

import json
import os
import time
from typing import Any, Dict, List

from PIL import Image

from db import THUMBNAILS_DIR, get_conn, init_db
from glb_builder import (
    build_couture_plinth_mesh,
    build_optical_prism_mesh,
    build_solar_sphere_mesh,
    export_glb,
)
from media_adapters import probe_all_adapters
from pathsafe import project_file, safe_join, validate_slug
from ai_editor import _save_new_version, ensure_initial_version
from visual_engine import (
    capture_preview_snapshot,
    ensure_project_asset_tree,
    generate_cinematic_video,
    generate_procedural_texture,
    optimize_image_to_webp,
    probe_hardware,
    register_visual_asset,
    write_project_visual_manifests,
    write_safe_svg_icon,
)
from visual_queue import enqueue_visual_job, run_job_with_handler

SOURCE_ASSETS_DIR = r"C:\Users\user\.cursor\projects\c-Users-user-Desktop-set-de-paginas-web\assets"

PILOT_SLUGS = ("prod-prisma", "prod-kilnhouse", "prod-saltline", "prod-facet", "prod-haven")


def _png_to_webp(png_path: str, webp_path: str, quality: int = 82) -> bool:
    if not os.path.isfile(png_path) or os.path.getsize(png_path) < 1000:
        return False
    with Image.open(png_path) as im:
        im.convert("RGB").save(webp_path, format="WEBP", quality=quality, method=6)
    return True


def _shared_video_script() -> str:
    return """
(function(){
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const vids = document.querySelectorAll('video[data-autoplay-visible]');
  if (reduced) {
    vids.forEach(v => { v.removeAttribute('autoplay'); v.pause(); });
    return;
  }
  const io = new IntersectionObserver(entries => {
    entries.forEach(en => { if (en.isIntersecting) en.target.play().catch(()=>{}); else en.target.pause(); });
  }, { threshold: 0.15 });
  vids.forEach(v => io.observe(v));
})();
"""


# ==================== 10 BESPOKE BATCH-2 HTML EXPERIENCES ====================

def _viva_html() -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Viva — Noche en La Habana</title>
<style>
:root{{--bg:#0b090b;--surface:#151116;--cream:#ebe1d7;--coral:#f05a3b;--teal:#3dd9d6;--muted:rgba(235,225,215,.72);--border:rgba(235,225,215,.15);}}
*{{box-sizing:border-box;margin:0;padding:0;}}
html{{scroll-behavior:smooth;background:var(--bg);color:var(--cream);font-family:'Inter Tight',Inter,system-ui,sans-serif;}}
body{{overflow-x:hidden;line-height:1.5;background:var(--bg);}}
.wrap{{max-width:1240px;margin:0 auto;padding:0 24px;}}
.hero{{position:relative;min-height:100vh;display:flex;flex-direction:column;justify-content:space-between;overflow:hidden;}}
.hero-bg{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:contrast(1.06) saturate(1.08);}}
.hero-scrim{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(11,9,11,.55) 0%,rgba(11,9,11,.22) 45%,rgba(11,9,11,.92) 100%);}}
.grain{{position:absolute;inset:0;background:url('assets/textures/viva-grain.webp') repeat;opacity:.20;mix-blend-mode:overlay;pointer-events:none;}}
.nav{{position:relative;z-index:10;display:flex;justify-content:space-between;align-items:center;padding:24px 0;gap:14px;flex-wrap:wrap;}}
.brand{{display:inline-flex;align-items:center;gap:10px;font-family:Georgia,serif;font-size:22px;letter-spacing:.04em;color:#fff;text-decoration:none;}}
.nav-links{{display:flex;gap:20px;font-size:13px;color:var(--muted);flex-wrap:wrap;}}
.nav-links a{{color:inherit;text-decoration:none;}}
.nav-links a:hover{{color:#fff;}}
.hero-body{{position:relative;z-index:10;padding:40px 0 64px;display:grid;grid-template-columns:1.25fr .75fr;gap:32px;align-items:end;}}
.eyebrow{{font-family:monospace;font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:var(--teal);}}
h1{{font-family:Georgia,'Playfair Display',serif;font-size:clamp(3.2rem,8.4vw,7rem);line-height:.92;letter-spacing:-.03em;margin-top:14px;color:#fff;}}
.lead{{color:var(--muted);font-size:16px;max-width:440px;margin-top:16px;}}
.cta-row{{display:flex;gap:12px;flex-wrap:wrap;margin-top:24px;}}
.btn{{display:inline-flex;align-items:center;gap:8px;padding:12px 22px;border-radius:999px;font-size:13px;font-weight:600;border:1px solid var(--border);color:#fff;background:rgba(255,255,255,.06);cursor:pointer;text-decoration:none;}}
.btn-primary{{background:var(--coral);border-color:transparent;color:#0b090b;}}
.night-card{{background:rgba(21,17,22,.78);backdrop-filter:blur(18px);border:1px solid var(--border);border-radius:22px;padding:22px;}}
.pill-tabs{{display:flex;gap:8px;flex-wrap:wrap;margin-top:14px;}}
.ptab{{border:1px solid var(--border);background:transparent;color:var(--muted);border-radius:999px;padding:6px 14px;font-size:12px;cursor:pointer;}}
.ptab.active{{background:var(--teal);color:#0b090b;border-color:transparent;font-weight:700;}}
.sec{{padding:72px 0;}}
.grid-3{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-top:28px;}}
.card{{background:var(--surface);border:1px solid var(--border);border-radius:20px;padding:24px;}}
.card h3{{font-family:Georgia,serif;font-size:21px;color:#fff;margin-top:8px;}}
.card p{{color:var(--muted);font-size:14px;margin-top:8px;}}
.footer{{border-top:1px solid var(--border);padding:28px 0;font-size:12px;color:var(--muted);display:flex;justify-content:space-between;flex-wrap:wrap;gap:12px;}}
@media(max-width:860px){{.hero-body,.grid-3{{grid-template-columns:1fr;}}}}
</style>
</head>
<body>
<header class="hero">
  <video class="hero-bg" data-autoplay-visible autoplay loop muted playsinline poster="assets/posters/viva-havana-night-poster.webp" aria-label="Rain-slick Old Havana colonial street glowing with vintage neon at night">
    <source src="assets/videos/viva-havana-night.webm" type="video/webm" />
    <source src="assets/videos/viva-havana-night.mp4" type="video/mp4" />
  </video>
  <div class="grain" aria-hidden="true"></div>
  <div class="hero-scrim" aria-hidden="true"></div>
  <div class="wrap nav">
    <a class="brand" href="#top"><img src="assets/icons/viva-mark.svg" width="22" height="22" alt="" /> VIVA · HABANA</a>
    <nav class="nav-links" aria-label="Primary">
      <a href="#districts">Night Districts</a>
      <a href="#itinerary">Curated Routes</a>
      <a href="#reserve">Concierge</a>
    </nav>
  </div>
  <div class="wrap hero-body">
    <div>
      <span class="eyebrow">23.1367° N · OLD HAVANA AFTER RAIN</span>
      <h1>Noche en<br/>La Habana.</h1>
      <p class="lead">Private after-hours journeys through colonial jazz courtyards, neon-lit salsa salons, and rooftop rum terraces across Habana Vieja.</p>
      <div class="cta-row">
        <a class="btn btn-primary" href="#districts">Explore tonight's route</a>
        <button type="button" class="btn" id="ambientBtn">Atmosphere: Rain &amp; Brass</button>
      </div>
    </div>
    <aside class="night-card" id="reserve">
      <span class="eyebrow">TONIGHT'S CURATION</span>
      <h2 id="venueTitle" style="font-family:Georgia,serif;font-size:24px;margin-top:8px;">Salón Obispo · Salsa En Vivo</h2>
      <p id="venueDesc" style="font-size:13px;color:var(--muted);margin-top:8px;">Eleven-piece brass ensemble beneath wrought-iron balconies on wet limestone cobbles. Doors at 21:30.</p>
      <div class="pill-tabs" role="tablist">
        <button type="button" class="ptab active" data-v="salsa">Salsa</button>
        <button type="button" class="ptab" data-v="rumba">Rumba</button>
        <button type="button" class="ptab" data-v="bolero">Bolero</button>
      </div>
    </aside>
  </div>
</header>
<section class="sec" id="districts">
  <div class="wrap">
    <span class="eyebrow">THREE HOURS · THREE SOUNDTRACKS</span>
    <div class="grid-3" id="itinerary">
      <article class="card"><span class="eyebrow">20:00 · MALECÓN</span><h3>Dusk Apertivo</h3><p>Salt spray over the seawall followed by vintage convertible transfer into the colonial quarter.</p></article>
      <article class="card"><span class="eyebrow">22:00 · CALLE OBISPO</span><h3>Neon &amp; Percussion</h3><p>Private table inside a 1948 ballroom lit in crimson tungsten and turquoise glass tubing.</p></article>
      <article class="card"><span class="eyebrow">00:30 · VEDADO</span><h3>Late Courtyard Session</h3><p>Acoustic trio, aged anejo tasting, and quiet terrace views above sleeping rooftops.</p></article>
    </div>
  </div>
</section>
<footer class="wrap footer">
  <span>VIVA · Private Cultural Journeys</span>
  <span>Visual Asset Engine 2.0 · Local MP4/WebM + WebP</span>
</footer>
<script>{_shared_video_script()}
(function(){{
  const venues = {{
    salsa: ['Salón Obispo · Salsa En Vivo', 'Eleven-piece brass ensemble beneath wrought-iron balconies on wet limestone cobbles. Doors at 21:30.'],
    rumba: ['Callejón Hamel · Rumba Nocturna', 'Afro-Cuban congas and acoustic vocals echoing through muraled courtyards under warm lanterns.'],
    bolero: ['Casa Miramar · Bolero &amp; Ron', 'Intimate grand piano and smoky contrabass session on a colonial terrace facing the bay.']
  }};
  document.querySelectorAll('.ptab').forEach(btn => btn.addEventListener('click', () => {{
    document.querySelectorAll('.ptab').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    const [t, d] = venues[btn.dataset.v];
    document.getElementById('venueTitle').innerHTML = t;
    document.getElementById('venueDesc').innerHTML = d;
  }}));
  const modes = ['Atmosphere: Rain & Brass', 'Atmosphere: Midnight Percussion', 'Atmosphere: Quiet Courtyard'];
  let mi = 0;
  document.getElementById('ambientBtn').addEventListener('click', function(){{ mi = (mi + 1) % modes.length; this.textContent = modes[mi]; }});
}})();
</script>
</body>
</html>"""


def _wildline_html() -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Wildline — Last of the Ice</title>
<style>
:root{{--bg:#0d1016;--card:#141923;--rose:#f8806e;--ice:#a9c8ee;--teal:#33d2cf;--ink:#f4f7fb;--muted:rgba(244,247,251,.72);--border:rgba(169,200,238,.18);}}
*{{box-sizing:border-box;margin:0;padding:0;}}
html{{scroll-behavior:smooth;background:var(--bg);color:var(--ink);font-family:Inter,system-ui,sans-serif;}}
body{{overflow-x:hidden;line-height:1.5;background:var(--bg);}}
.wrap{{max-width:1240px;margin:0 auto;padding:0 24px;}}
.hero{{position:relative;min-height:100vh;display:flex;flex-direction:column;justify-content:space-between;overflow:hidden;}}
.hero-bg{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;}}
#snowCanvas{{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;z-index:2;}}
.scrim{{position:absolute;inset:0;z-index:3;background:linear-gradient(90deg,rgba(13,16,22,.86) 0%,rgba(13,16,22,.34) 55%,rgba(13,16,22,.18) 100%);}}
.nav{{position:relative;z-index:10;display:flex;justify-content:space-between;align-items:center;padding:24px 0;gap:14px;flex-wrap:wrap;}}
.logo{{font-weight:700;letter-spacing:.16em;font-size:13px;color:#fff;text-decoration:none;}}
.nav-links{{display:flex;gap:18px;font-size:13px;color:var(--muted);flex-wrap:wrap;}}
.nav-links a{{color:inherit;text-decoration:none;}}
.hero-body{{position:relative;z-index:10;padding:48px 0 72px;max-width:600px;}}
.tag{{display:inline-flex;align-items:center;gap:8px;padding:6px 12px;border-radius:999px;border:1px solid rgba(248,128,110,.38);background:rgba(248,128,110,.12);color:var(--rose);font-family:monospace;font-size:11px;text-transform:uppercase;letter-spacing:.12em;}}
h1{{font-size:clamp(3.2rem,8vw,6.4rem);line-height:.92;letter-spacing:-.04em;margin-top:18px;color:#fff;}}
.lead{{margin-top:18px;color:var(--muted);font-size:16px;}}
.controls{{margin-top:26px;display:flex;gap:10px;flex-wrap:wrap;}}
.btn{{border-radius:999px;padding:11px 20px;font-size:13px;font-weight:600;border:1px solid var(--border);background:rgba(20,25,35,.72);color:#fff;cursor:pointer;text-decoration:none;}}
.btn.primary{{background:var(--rose);color:#0d1016;border-color:transparent;}}
.sec{{padding:72px 0;}}
.telemetry{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:24px;}}
.tcard{{background:var(--card);border:1px solid var(--border);border-radius:18px;padding:22px;}}
.tcard strong{{display:block;font-size:34px;color:var(--ice);font-weight:600;letter-spacing:-.03em;margin-top:6px;}}
.tcard span{{font-family:monospace;font-size:11px;color:var(--rose);text-transform:uppercase;letter-spacing:.14em;}}
.tcard p{{font-size:13px;color:var(--muted);margin-top:8px;}}
.footer{{border-top:1px solid var(--border);padding:26px 0;font-size:12px;color:var(--muted);display:flex;justify-content:space-between;flex-wrap:wrap;gap:12px;}}
@media(max-width:780px){{.telemetry{{grid-template-columns:1fr;}}}}
</style>
</head>
<body>
<section class="hero">
  <video class="hero-bg" data-autoplay-visible autoplay loop muted playsinline poster="assets/posters/wildline-polar-bear-poster.webp" aria-label="Polar bear on fractured Arctic sea ice beneath a rose-pink sun">
    <source src="assets/videos/wildline-polar-bear.webm" type="video/webm" />
    <source src="assets/videos/wildline-polar-bear.mp4" type="video/mp4" />
  </video>
  <canvas id="snowCanvas" aria-hidden="true"></canvas>
  <div class="scrim" aria-hidden="true"></div>
  <div class="wrap nav">
    <a class="logo" href="#top">WILDLINE · ARCTIC SERIES</a>
    <nav class="nav-links"><a href="#episodes">Episodes</a><a href="#telemetry">Ice Telemetry</a></nav>
  </div>
  <div class="wrap hero-body">
    <span class="tag">SVALBARD 78.22° N · 6-PART FILM</span>
    <h1>Last of<br/>the ice.</h1>
    <p class="lead">Filmed across four polar winters on drifting pack ice. Follow the final migration corridors as the rose-tinted polar twilight returns.</p>
    <div class="controls">
      <button type="button" class="btn primary" data-ep="0">Ep 01 · Sea Ice Edge</button>
      <button type="button" class="btn" data-ep="1">Ep 02 · Pink Horizon</button>
      <button type="button" class="btn" data-ep="2">Ep 03 · Open Water</button>
    </div>
    <p id="epNote" style="margin-top:14px;font-size:13px;color:var(--ice);">Episode 01: Tracking a solitary bear across newly fractured pack ice at -26°C.</p>
  </div>
</section>
<section class="sec" id="telemetry">
  <div class="wrap" id="episodes">
    <div class="telemetry">
      <article class="tcard"><span>ARCTIC SEA ICE EXTENT</span><strong>-12.6%</strong><p>Decadal minimum ice contraction measured along primary hunting shelves.</p></article>
      <article class="tcard"><span>SOLAR ELEVATION</span><strong>+2.4°</strong><p>Low-angle scattering creates the brief salmon-pink polar twilight documented on 65mm optics.</p></article>
      <article class="tcard"><span>FIELD EXPEDITION</span><strong>148 Days</strong><p>Zero-emission acoustic sleds and long-lens remote blinds preserving natural behavior.</p></article>
    </div>
  </div>
</section>
<footer class="wrap footer"><span>WILDLINE NATURAL HISTORY</span><span>Local MP4/WebM + Canvas Drift · Reduced-Motion Safe</span></footer>
<script>{_shared_video_script()}
(function(){{
  const notes = [
    'Episode 01: Tracking a solitary bear across newly fractured pack ice at -26°C.',
    'Episode 02: First polar sunrise refracts crimson and coral light across sea mist.',
    'Episode 03: Long-distance swims between shrinking summer floes in the Barents Sea.'
  ];
  document.querySelectorAll('[data-ep]').forEach(btn => btn.addEventListener('click', () => {{
    document.querySelectorAll('[data-ep]').forEach(b => b.classList.remove('primary'));
    btn.classList.add('primary');
    document.getElementById('epNote').textContent = notes[Number(btn.dataset.ep)];
  }}));
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const c = document.getElementById('snowCanvas');
  const ctx = c.getContext('2d');
  function resize(){{ c.width = c.clientWidth; c.height = c.clientHeight; }}
  resize(); window.addEventListener('resize', resize);
  const flakes = Array.from({{length:48}}, () => ({{x:Math.random()*c.width,y:Math.random()*c.height,r:1+Math.random()*1.8,vx:.25+Math.random()*.45,vy:.15+Math.random()*.35}}));
  function tick(){{
    ctx.clearRect(0,0,c.width,c.height);
    ctx.fillStyle = 'rgba(220,235,255,0.45)';
    for (const f of flakes) {{
      f.x += f.vx; f.y += f.vy;
      if (f.x > c.width) f.x = 0;
      if (f.y > c.height) f.y = 0;
      ctx.beginPath(); ctx.arc(f.x, f.y, f.r, 0, Math.PI*2); ctx.fill();
    }}
    requestAnimationFrame(tick);
  }}
  requestAnimationFrame(tick);
}})();
</script>
</body>
</html>"""


def _savarra_html() -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Savarra — Private Safari Lodge Sanctuary</title>
<style>
:root{{--bg:#120c07;--panel:#1f140c;--cream:#f0e2d4;--gold:#d6a172;--muted:rgba(240,226,212,.72);--border:rgba(214,161,114,.22);}}
*{{box-sizing:border-box;margin:0;padding:0;}}
html{{scroll-behavior:smooth;background:var(--bg);color:var(--cream);font-family:Inter,system-ui,sans-serif;}}
body{{overflow-x:hidden;line-height:1.55;background:var(--bg);}}
.wrap{{max-width:1240px;margin:0 auto;padding:0 24px;}}
.hero{{position:relative;min-height:100vh;display:flex;flex-direction:column;justify-content:space-between;overflow:hidden;}}
.hero-bg{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;}}
.scrim{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(18,12,7,.52) 0%,rgba(18,12,7,.16) 45%,rgba(18,12,7,.92) 100%);}}
.nav{{position:relative;z-index:10;display:flex;justify-content:space-between;align-items:center;padding:24px 0;gap:14px;flex-wrap:wrap;}}
.brand{{font-family:Georgia,serif;font-size:20px;letter-spacing:.22em;color:var(--cream);text-decoration:none;}}
.nav-links{{display:flex;gap:22px;font-size:13px;color:var(--muted);flex-wrap:wrap;}}
.nav-links a{{color:inherit;text-decoration:none;}}
.hero-bot{{position:relative;z-index:10;padding:40px 0 64px;display:grid;grid-template-columns:1.2fr .8fr;gap:32px;align-items:end;}}
h1{{font-family:Georgia,'Playfair Display',serif;font-size:clamp(3.6rem,9.5vw,8rem);line-height:.88;letter-spacing:-.02em;background:linear-gradient(180deg,#fff7ec 0%,#d6a172 100%);-webkit-background-clip:text;color:transparent;}}
.eyebrow{{font-family:monospace;font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:var(--gold);}}
.lead{{color:var(--muted);font-size:15px;margin-top:16px;max-width:460px;}}
.tranche{{background:rgba(31,20,12,.82);backdrop-filter:blur(16px);border:1px solid var(--border);border-radius:22px;padding:24px;}}
.trow{{display:flex;gap:8px;flex-wrap:wrap;margin-top:14px;}}
.tbtn{{border:1px solid var(--border);background:transparent;color:var(--cream);border-radius:999px;padding:7px 14px;font-size:12px;cursor:pointer;}}
.tbtn.active{{background:var(--gold);color:#120c07;border-color:transparent;font-weight:700;}}
.sec{{padding:72px 0;}}
.grid-3{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-top:24px;}}
.card{{background:var(--panel);border:1px solid var(--border);border-radius:20px;padding:24px;}}
.card h3{{font-family:Georgia,serif;font-size:22px;margin-top:8px;color:#fff;}}
.card p{{font-size:14px;color:var(--muted);margin-top:8px;}}
.footer{{border-top:1px solid var(--border);padding:26px 0;font-size:12px;color:var(--muted);display:flex;justify-content:space-between;flex-wrap:wrap;gap:12px;}}
@media(max-width:860px){{.hero-bot,.grid-3{{grid-template-columns:1fr;}}}}
</style>
</head>
<body>
<header class="hero">
  <video class="hero-bg" data-autoplay-visible autoplay loop muted playsinline poster="assets/posters/savarra-safari-veranda-poster.webp" aria-label="Handcrafted safari lodge veranda overlooking acacia savannah at sunset">
    <source src="assets/videos/savarra-safari-veranda.webm" type="video/webm" />
    <source src="assets/videos/savarra-safari-veranda.mp4" type="video/mp4" />
  </video>
  <div class="scrim" aria-hidden="true"></div>
  <div class="wrap nav">
    <a class="brand" href="#top">SAVARRA</a>
    <nav class="nav-links"><a href="#sanctuary">Sanctuary</a><a href="#ownership">Co-Ownership</a></nav>
  </div>
  <div class="wrap hero-bot">
    <div>
      <span class="eyebrow">LAIKIPIA PLATEAU · 14,000-ACRE CONSERVANCY</span>
      <h1>Savarra</h1>
      <p class="lead">Twelve timber-and-stone safari pavilions anchored to conservation land. Architectural quiet luxury with audited ecological yield.</p>
    </div>
    <aside class="tranche" id="ownership">
      <span class="eyebrow">FOUNDING ALLOCATION</span>
      <h2 id="trTitle" style="font-family:Georgia,serif;font-size:24px;margin-top:8px;">Acacia Pavilion · 1/8 Deed</h2>
      <p id="trDetail" style="font-size:13px;color:var(--muted);margin-top:8px;">$340,000 · 42 guaranteed sunset nights/year + 7.4% net hospitality yield &amp; wildlife corridor protection.</p>
      <div class="trow">
        <button type="button" class="tbtn active" data-t="p1">1/8 Pavilion</button>
        <button type="button" class="tbtn" data-t="p2">1/4 Ridge Villa</button>
        <button type="button" class="tbtn" data-t="p3">Whole Residence</button>
      </div>
    </aside>
  </div>
</header>
<section class="sec" id="sanctuary">
  <div class="wrap">
    <span class="eyebrow">ARCHITECTURAL MATERIALITY</span>
    <div class="grid-3">
      <article class="card"><span class="eyebrow">01 · TIMBER</span><h3>Reclaimed Teak Verandas</h3><p>Hand-woven shade pergolas framing uninterrupted views across the acacia plain.</p></article>
      <article class="card"><span class="eyebrow">02 · STONE</span><h3>Dry-Laid Basalt Decks</h3><p>Thermal-mass stone terraces lit solely by low-kelvin brass lanterns after twilight.</p></article>
      <article class="card"><span class="eyebrow">03 · IMPACT</span><h3>100% Solar Microgrid</h3><p>Off-grid water harvesting and direct funding for anti-poaching ranger teams.</p></article>
    </div>
  </div>
</section>
<footer class="wrap footer"><span>SAVARRA CONSERVANCY ESTATES</span><span>Visual Asset Engine 2.0 · Golden-Hour Cinema Loop</span></footer>
<script>{_shared_video_script()}
(function(){{
  const data = {{
    p1: ['Acacia Pavilion · 1/8 Deed', '$340,000 · 42 guaranteed sunset nights/year + 7.4% net hospitality yield & wildlife corridor protection.'],
    p2: ['Ridge Villa · 1/4 Deed', '$690,000 · 84 nights/year, private plunge deck, dedicated guide vehicle & conservation seat.'],
    p3: ['Whole Sanctuary Residence', '$2,650,000 · Full freehold pavilion with private landing strip access and bespoke interiors.']
  }};
  document.querySelectorAll('.tbtn').forEach(b => b.addEventListener('click', () => {{
    document.querySelectorAll('.tbtn').forEach(x => x.classList.remove('active'));
    b.classList.add('active');
    const [t, d] = data[b.dataset.t];
    document.getElementById('trTitle').textContent = t;
    document.getElementById('trDetail').textContent = d;
  }}));
}})();
</script>
</body>
</html>"""


def _ostara_html() -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Ostara — Aged in Dark &amp; Quiet</title>
<style>
:root{{--bg:#0b0803;--card:#15110a;--ivory:#f2ebd9;--amber:#d4a853;--muted:rgba(242,235,217,.68);--border:rgba(242,235,217,.14);}}
*{{box-sizing:border-box;margin:0;padding:0;}}
html{{scroll-behavior:smooth;background:var(--bg);color:var(--ivory);font-family:Inter,system-ui,sans-serif;}}
body{{overflow-x:hidden;line-height:1.55;background:var(--bg);}}
.wrap{{max-width:1240px;margin:0 auto;padding:0 24px;}}
.nav{{display:flex;justify-content:space-between;align-items:center;padding:24px 0;border-bottom:1px solid var(--border);gap:14px;flex-wrap:wrap;}}
.brand{{font-family:Georgia,serif;font-size:22px;letter-spacing:.18em;color:var(--ivory);text-decoration:none;}}
.hero{{padding:48px 0 64px;display:grid;grid-template-columns:1.1fr .9fr;gap:36px;align-items:center;}}
.eyebrow{{font-family:monospace;font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:var(--amber);}}
h1{{font-family:Georgia,'Playfair Display',serif;font-size:clamp(3rem,6.4vw,5.4rem);line-height:.96;margin-top:14px;color:#fff;}}
.lead{{color:var(--muted);font-size:15px;margin-top:18px;max-width:480px;}}
.stage{{position:relative;border-radius:26px;overflow:hidden;border:1px solid var(--border);background:#090703;}}
.stage video{{width:100%;aspect-ratio:16/10;object-fit:cover;display:block;}}
.stage-cap{{padding:14px 18px;display:flex;justify-content:space-between;font-family:monospace;font-size:11px;color:var(--muted);border-top:1px solid var(--border);}}
.age-row{{display:flex;gap:10px;flex-wrap:wrap;margin-top:24px;}}
.abtn{{border:1px solid var(--border);background:var(--card);color:var(--ivory);border-radius:999px;padding:9px 16px;font-size:12px;cursor:pointer;}}
.abtn.active{{background:var(--ivory);color:#0b0803;font-weight:700;border-color:transparent;}}
.tasting{{margin-top:22px;background:var(--card);border:1px solid var(--border);border-radius:18px;padding:20px;display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap;}}
.price{{font-family:Georgia,serif;font-size:30px;color:var(--amber);}}
.buy{{background:var(--amber);color:#0b0803;border:none;border-radius:999px;padding:11px 22px;font-weight:700;font-size:13px;cursor:pointer;}}
.footer{{border-top:1px solid var(--border);padding:26px 0;font-size:12px;color:var(--muted);display:flex;justify-content:space-between;flex-wrap:wrap;gap:12px;}}
@media(max-width:880px){{.hero{{grid-template-columns:1fr;}}}}
</style>
</head>
<body>
<div class="wrap">
  <header class="nav">
    <a class="brand" href="#top">OSTARA</a>
    <span style="font-family:monospace;font-size:12px;color:var(--muted);">CELLAR RESERVE · <strong id="cartCount" style="color:var(--amber);">0</strong> WHEELS</span>
  </header>
  <main class="hero">
    <div>
      <span class="eyebrow">CAVE NO. 04 · 11°C · 88% HUMIDITY</span>
      <h1>Aged in Dark<br/>&amp; Quiet.</h1>
      <p class="lead">Raw alpine pasture milk brushed with mountain brine and rested on spruce planks in pitch-black limestone vaults until tyrosine crystals bloom.</p>
      <div class="age-row">
        <button type="button" class="abtn active" data-age="18">18 Months</button>
        <button type="button" class="abtn" data-age="30">30 Months Reserve</button>
        <button type="button" class="abtn" data-age="42">42 Months Vault</button>
      </div>
      <div class="tasting">
        <div>
          <strong id="ageTitle" style="display:block;font-family:Georgia,serif;font-size:20px;">Ostara 18-Month Slate Cut (800g)</strong>
          <span id="ageNotes" style="font-size:13px;color:var(--muted);">Roasted hazelnut, browned butter, delicate crystalline crunch.</span>
        </div>
        <div style="display:flex;align-items:center;gap:14px;">
          <span class="price" id="agePrice">€68</span>
          <button type="button" class="buy" id="addBtn">Reserve Cut</button>
        </div>
      </div>
    </div>
    <figure class="stage">
      <video data-autoplay-visible autoplay loop muted playsinline poster="assets/posters/ostara-aged-cheese-poster.webp" aria-label="Cave-aged alpine cheese wheel on matte black basalt slate">
        <source src="assets/videos/ostara-aged-cheese.webm" type="video/webm" />
        <source src="assets/videos/ostara-aged-cheese.mp4" type="video/mp4" />
      </video>
      <figcaption class="stage-cap"><span>NATURAL BRUSHED RIND · BASALT SLATE</span><span>SPOTLIGHT SWEEP · LOCAL MP4</span></figcaption>
    </figure>
  </main>
  <footer class="footer"><span>OSTARA FROMAGERIE · VALAIS</span><span>Original Chiaroscuro Photography + FFmpeg Loop</span></footer>
</div>
<script>{_shared_video_script()}
(function(){{
  const cuts = {{
    18: ['Ostara 18-Month Slate Cut (800g)', 'Roasted hazelnut, browned butter, delicate crystalline crunch.', '€68'],
    30: ['Ostara 30-Month Reserve (800g)', 'Caramelized fig, toasted walnut, dense tyrosine crystals.', '€96'],
    42: ['Ostara 42-Month Vault Wheel (1.2kg)', 'Deep savory umami, cedar cellar aroma, numbered wax seal.', '€148']
  }};
  let bag = 0;
  document.querySelectorAll('.abtn').forEach(b => b.addEventListener('click', () => {{
    document.querySelectorAll('.abtn').forEach(x => x.classList.remove('active'));
    b.classList.add('active');
    const [t, n, p] = cuts[b.dataset.age];
    document.getElementById('ageTitle').textContent = t;
    document.getElementById('ageNotes').textContent = n;
    document.getElementById('agePrice').textContent = p;
  }}));
  document.getElementById('addBtn').addEventListener('click', () => {{ bag++; document.getElementById('cartCount').textContent = bag; }});
}})();
</script>
</body>
</html>"""


def _vellum_html() -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Vellum — 3D Satin Couture Atelier</title>
<style>
:root{{--bg:#0e091f;--panel:#191136;--violet:#9f6bff;--rose:#d876b8;--ink:#f5f2ff;--muted:rgba(245,242,255,.72);--border:rgba(159,107,255,.24);}}
*{{box-sizing:border-box;margin:0;padding:0;}}
html{{scroll-behavior:smooth;background:radial-gradient(circle at 75% 30%,#2a175a 0%,#0e091f 68%);color:var(--ink);font-family:Inter,system-ui,sans-serif;}}
body{{overflow-x:hidden;line-height:1.5;min-height:100vh;}}
.wrap{{max-width:1240px;margin:0 auto;padding:0 24px;}}
.nav{{display:flex;justify-content:space-between;align-items:center;padding:22px 0;border-bottom:1px solid var(--border);gap:14px;flex-wrap:wrap;}}
.brand{{font-weight:700;letter-spacing:.26em;font-size:15px;color:#fff;text-decoration:none;}}
.grid{{padding:38px 0 64px;display:grid;grid-template-columns:.95fr 1.05fr;gap:32px;align-items:center;}}
.eyebrow{{font-family:monospace;font-size:11px;letter-spacing:.18em;text-transform:uppercase;color:var(--rose);}}
h1{{font-size:clamp(2.6rem,5.5vw,4.5rem);line-height:.98;letter-spacing:-.04em;margin-top:12px;color:#fff;}}
.lead{{color:var(--muted);font-size:15px;margin-top:14px;}}
.opts{{margin-top:22px;display:flex;flex-direction:column;gap:14px;}}
.row{{display:flex;gap:8px;flex-wrap:wrap;align-items:center;}}
.chip{{border:1px solid var(--border);background:rgba(255,255,255,.04);color:var(--ink);border-radius:999px;padding:7px 14px;font-size:12px;cursor:pointer;}}
.chip.active{{background:var(--violet);color:#0e091f;border-color:transparent;font-weight:700;}}
.buy-bar{{margin-top:22px;display:flex;align-items:center;gap:16px;flex-wrap:wrap;}}
.price{{font-size:30px;font-weight:600;color:#fff;}}
.cta{{background:#fff;color:#0e091f;border:none;border-radius:999px;padding:12px 24px;font-weight:700;font-size:13px;cursor:pointer;}}
.stage{{position:relative;border-radius:26px;overflow:hidden;border:1px solid var(--border);background:#0c081a;}}
.stage video,.stage canvas{{width:100%;aspect-ratio:16/10;display:block;object-fit:cover;}}
.stage canvas{{display:none;background:radial-gradient(circle at 50% 60%,#3b1d78,#0a0616);}}
.stage-bar{{display:flex;justify-content:space-between;align-items:center;padding:12px 16px;border-top:1px solid var(--border);font-family:monospace;font-size:11px;color:var(--muted);gap:8px;flex-wrap:wrap;}}
@media(max-width:880px){{.grid{{grid-template-columns:1fr;}}}}
</style>
</head>
<body>
<div class="wrap">
  <header class="nav">
    <a class="brand" href="#top">VELLUM</a>
    <span style="font-family:monospace;font-size:12px;color:var(--muted);">ATELIER BAG · <strong id="bagCount" style="color:var(--rose);">0</strong></span>
  </header>
  <main class="grid">
    <div>
      <span class="eyebrow">AUTUMN COUTURE · TURNTABLE EDITION</span>
      <h1 id="itemTitle">Noir Silk Satin Column Dress</h1>
      <p class="lead">Bias-cut heavy mulberry silk satin sculpted on a live illuminated violet plinth. Switch between studio turntable film and interactive 3D GLB plinth inspection.</p>
      <div class="opts">
        <div class="row">
          <span style="font-size:12px;color:var(--muted);width:54px;">Shade</span>
          <button type="button" class="chip active" data-color="Noir Silk Satin Column Dress" data-price="$1,480">Obsidian Noir</button>
          <button type="button" class="chip" data-color="Amethyst Dusk Satin Dress" data-price="$1,540">Amethyst Dusk</button>
          <button type="button" class="chip" data-color="Silver Mercury Satin Dress" data-price="$1,620">Mercury Pearl</button>
        </div>
        <div class="row">
          <span style="font-size:12px;color:var(--muted);width:54px;">Size</span>
          <button type="button" class="chip sz active">XS</button>
          <button type="button" class="chip sz">S</button>
          <button type="button" class="chip sz">M</button>
          <button type="button" class="chip sz">L</button>
        </div>
      </div>
      <div class="buy-bar">
        <span class="price" id="priceEl">$1,480</span>
        <button type="button" class="cta" id="bagBtn">Add to Atelier Bag</button>
        <button type="button" class="chip" id="modeBtn">Inspect 3D GLB Plinth</button>
      </div>
    </div>
    <figure class="stage">
      <video id="filmEl" data-autoplay-visible autoplay loop muted playsinline poster="assets/posters/vellum-satin-couture-poster.webp" aria-label="Black silk satin couture dress on glowing violet plinth">
        <source src="assets/videos/vellum-satin-couture.webm" type="video/webm" />
        <source src="assets/videos/vellum-satin-couture.mp4" type="video/mp4" />
      </video>
      <canvas id="glbCanvas" aria-label="Interactive 3D GLB Couture Plinth Mesh"></canvas>
      <figcaption class="stage-bar">
        <span>GLB 3D READY · assets/models/vellum-couture-plinth.glb</span>
        <span id="viewLabel">Mode: Studio Turntable Video</span>
      </figcaption>
    </figure>
  </main>
</div>
<script src="assets/models/vellum-couture-plinth.js"></script>
<script>{_shared_video_script()}
(function(){{
  let bag = 0, is3d = false;
  document.querySelectorAll('[data-color]').forEach(b => b.addEventListener('click', () => {{
    document.querySelectorAll('[data-color]').forEach(x => x.classList.remove('active'));
    b.classList.add('active');
    document.getElementById('itemTitle').textContent = b.dataset.color;
    document.getElementById('priceEl').textContent = b.dataset.price;
  }}));
  document.querySelectorAll('.sz').forEach(b => b.addEventListener('click', () => {{
    document.querySelectorAll('.sz').forEach(x => x.classList.remove('active'));
    b.classList.add('active');
  }}));
  document.getElementById('bagBtn').addEventListener('click', () => {{ bag++; document.getElementById('bagCount').textContent = bag; }});

  const canvas = document.getElementById('glbCanvas');
  const film = document.getElementById('filmEl');
  let glReady = false;
  document.getElementById('modeBtn').addEventListener('click', () => {{
    is3d = !is3d;
    film.style.display = is3d ? 'none' : 'block';
    canvas.style.display = is3d ? 'block' : 'none';
    document.getElementById('modeBtn').textContent = is3d ? 'Back to Studio Video' : 'Inspect 3D GLB Plinth';
    document.getElementById('viewLabel').textContent = is3d ? 'Mode: Interactive WebGL2 GLB Mesh' : 'Mode: Studio Turntable Video';
    if (is3d && !glReady) {{ initGL(); glReady = true; }}
  }});

  function initGL(){{
    const mesh = window.__WS_GLB_MESH__;
    const gl = canvas.getContext('webgl2') || canvas.getContext('webgl');
    if (!gl || !mesh) return;
    canvas.width = canvas.clientWidth * 2; canvas.height = canvas.clientHeight * 2;
    gl.viewport(0,0,canvas.width,canvas.height);
    const vs = `attribute vec3 aP; attribute vec3 aN; uniform float uT; uniform float uA; varying vec3 vN;
      void main(){{ float c=cos(uT), s=sin(uT); vec3 p=vec3(aP.x*c-aP.z*s, aP.y, aP.x*s+aP.z*c);
      vN=vec3(aN.x*c-aN.z*s, aN.y, aN.x*s+aN.z*c); gl_Position=vec4(p.x/uA*0.85, p.y*0.85, p.z*0.3, 1.0 - p.z*0.28); }}`;
    const fs = `precision mediump float; varying vec3 vN;
      void main(){{ vec3 n=normalize(vN); float d=max(dot(n, normalize(vec3(.5,.8,.7))), 0.15);
      float rim=pow(1.0-abs(n.z), 2.4); vec3 col=vec3(.16,.09,.30)*d + vec3(.78,.42,.95)*rim; gl_FragColor=vec4(col,1.0); }}`;
    const sh = (t, src) => {{ const s=gl.createShader(t); gl.shaderSource(s,src); gl.compileShader(s); return s; }};
    const pr = gl.createProgram(); gl.attachShader(pr, sh(gl.VERTEX_SHADER,vs)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER,fs)); gl.linkProgram(pr); gl.useProgram(pr);
    const bind = (arr, name) => {{ const b=gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER,b); gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(arr),gl.STATIC_DRAW); const loc=gl.getAttribLocation(pr,name); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc,3,gl.FLOAT,false,0,0); }};
    bind(mesh.positions,'aP'); bind(mesh.normals,'aN');
    const ib=gl.createBuffer(); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,ib); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,new Uint16Array(mesh.indices),gl.STATIC_DRAW);
    gl.enable(gl.DEPTH_TEST);
    const uT=gl.getUniformLocation(pr,'uT'), uA=gl.getUniformLocation(pr,'uA');
    function frame(t){{ gl.clearColor(0.05,0.03,0.12,1); gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT); gl.uniform1f(uT,t*0.0008); gl.uniform1f(uA,canvas.width/Math.max(1,canvas.height)); gl.drawElements(gl.TRIANGLES,mesh.indices.length,gl.UNSIGNED_SHORT,0); requestAnimationFrame(frame); }}
    requestAnimationFrame(frame);
  }}
}})();
</script>
</body>
</html>"""


def _jasmine_html() -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Jasmine — Botanical Hand Ritual</title>
<style>
:root{{--bg:#faf9f6;--surface:#f0ece6;--ink:#2b2622;--muted:#685f57;--gold:#b49154;--border:rgba(43,38,34,.14);}}
*{{box-sizing:border-box;margin:0;padding:0;}}
html{{scroll-behavior:smooth;background:var(--bg);color:var(--ink);font-family:'Inter Tight',Inter,system-ui,sans-serif;}}
body{{overflow-x:hidden;line-height:1.55;background:var(--bg);}}
.wrap{{max-width:1240px;margin:0 auto;padding:0 24px;}}
.hero{{position:relative;min-height:92vh;display:flex;flex-direction:column;justify-content:space-between;overflow:hidden;border-bottom:1px solid var(--border);}}
.hero-bg{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;}}
.scrim{{position:absolute;inset:0;background:linear-gradient(90deg,rgba(250,249,246,.92) 0%,rgba(250,249,246,.52) 48%,rgba(250,249,246,.04) 100%);}}
.nav{{position:relative;z-index:10;display:flex;justify-content:space-between;align-items:center;padding:24px 0;gap:14px;flex-wrap:wrap;}}
.brand{{font-family:Georgia,serif;font-size:22px;letter-spacing:.12em;color:var(--ink);text-decoration:none;}}
.hero-body{{position:relative;z-index:10;padding:48px 0 72px;max-width:520px;}}
.eyebrow{{font-family:monospace;font-size:11px;letter-spacing:.18em;text-transform:uppercase;color:var(--gold);}}
h1{{font-family:Georgia,'Playfair Display',serif;font-size:clamp(2.8rem,6.5vw,5.2rem);line-height:.98;font-weight:400;margin-top:14px;}}
.lead{{color:var(--muted);font-size:15px;margin-top:16px;}}
.btn-row{{display:flex;gap:10px;flex-wrap:wrap;margin-top:24px;}}
.btn{{border-radius:999px;padding:11px 22px;font-size:13px;font-weight:600;border:1px solid var(--border);background:rgba(250,249,246,.85);color:var(--ink);cursor:pointer;}}
.btn.dark{{background:var(--ink);color:#fff;border-color:transparent;}}
.sec{{padding:68px 0;}}
.notes{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-top:24px;}}
.ncard{{background:var(--surface);border:1px solid var(--border);border-radius:20px;padding:24px;}}
.ncard h3{{font-family:Georgia,serif;font-size:20px;margin-top:8px;}}
.ncard p{{color:var(--muted);font-size:14px;margin-top:8px;}}
.footer{{border-top:1px solid var(--border);padding:26px 0;font-size:12px;color:var(--muted);display:flex;justify-content:space-between;flex-wrap:wrap;gap:12px;}}
@media(max-width:780px){{.notes{{grid-template-columns:1fr;}}}}
</style>
</head>
<body>
<header class="hero">
  <video class="hero-bg" data-autoplay-visible autoplay loop muted playsinline poster="assets/posters/jasmine-botanical-cream-poster.webp" aria-label="Matte white jasmine hand cream tube standing in concentric water ripples">
    <source src="assets/videos/jasmine-botanical-cream.webm" type="video/webm" />
    <source src="assets/videos/jasmine-botanical-cream.mp4" type="video/mp4" />
  </video>
  <div class="scrim" aria-hidden="true"></div>
  <div class="wrap nav">
    <a class="brand" href="#top">JASMINE.</a>
    <span style="font-family:monospace;font-size:12px;color:var(--muted);">CART · <strong id="cartEl">0</strong> ITEMS</span>
  </div>
  <div class="wrap hero-body">
    <span class="eyebrow">COLD-PRESSED SAMBAC · 75 ML</span>
    <h1>Morning dew,<br/>bottled calm.</h1>
    <p class="lead">Weightless botanical hand balm infused with dawn-harvested jasmine sambac, oat ceramides, and spring-water hydrosol.</p>
    <div class="btn-row">
      <button type="button" class="btn dark" id="buyBtn">Add 75ml Tube · $42</button>
      <button type="button" class="btn" id="sizeBtn">Switch to 150ml Refill ($68)</button>
    </div>
  </div>
</header>
<section class="sec">
  <div class="wrap">
    <span class="eyebrow">OLFACTORY PYRAMID</span>
    <div class="notes">
      <article class="ncard"><span class="eyebrow">TOP NOTE</span><h3>White Jasmine Petal</h3><p>Fresh green stem and dewy petals picked at first light before noon heat.</p></article>
      <article class="ncard"><span class="eyebrow">HEART</span><h3>Spring Water &amp; Neroli</h3><p>Clean mineral clarity that absorbs in twelve seconds with zero gloss.</p></article>
      <article class="ncard"><span class="eyebrow">BASE</span><h3>Oat Milk &amp; White Cedar</h3><p>Soft skin-barrier nourishment lasting through hand washes.</p></article>
    </div>
  </div>
</section>
<footer class="wrap footer"><span>JASMINE BOTANICALS · GRASSE</span><span>Original Misty Still-Life + Local Ambient Video</span></footer>
<script>{_shared_video_script()}
(function(){{
  let count = 0, big = false;
  document.getElementById('buyBtn').addEventListener('click', () => {{ count++; document.getElementById('cartEl').textContent = count; }});
  document.getElementById('sizeBtn').addEventListener('click', function(){{
    big = !big;
    document.getElementById('buyBtn').textContent = big ? 'Add 150ml Refill · $68' : 'Add 75ml Tube · $42';
    this.textContent = big ? 'Switch to 75ml Tube ($42)' : 'Switch to 150ml Refill ($68)';
  }});
}})();
</script>
</body>
</html>"""


def _aeris_html() -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Aeris — Fall Into the Sky</title>
<style>
:root{{--bg:#0d1420;--panel:rgba(13,20,32,.78);--peach:#f5c2a8;--ink:#f7f9fc;--muted:rgba(247,249,252,.76);--border:rgba(255,255,255,.18);}}
*{{box-sizing:border-box;margin:0;padding:0;}}
html{{scroll-behavior:smooth;background:var(--bg);color:var(--ink);font-family:Inter,system-ui,sans-serif;}}
body{{overflow-x:hidden;line-height:1.5;background:var(--bg);}}
.wrap{{max-width:1240px;margin:0 auto;padding:0 24px;}}
.hero{{position:relative;min-height:100vh;display:flex;flex-direction:column;justify-content:space-between;overflow:hidden;}}
.hero-bg{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;}}
.scrim{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(13,20,32,.52) 0%,rgba(13,20,32,.14) 48%,rgba(13,20,32,.88) 100%);}}
.nav{{position:relative;z-index:10;display:flex;justify-content:space-between;align-items:center;padding:24px 0;gap:14px;flex-wrap:wrap;}}
.brand{{letter-spacing:.26em;font-weight:700;font-size:15px;color:#fff;text-decoration:none;}}
.hero-bot{{position:relative;z-index:10;padding:40px 0 64px;display:grid;grid-template-columns:1.15fr .85fr;gap:28px;align-items:end;}}
.eyebrow{{font-family:monospace;font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:var(--peach);}}
h1{{font-size:clamp(3.2rem,8vw,6.6rem);line-height:.92;letter-spacing:-.04em;margin-top:12px;color:#fff;font-weight:500;}}
.lead{{color:var(--muted);font-size:15px;margin-top:16px;max-width:460px;}}
.res-card{{background:var(--panel);backdrop-filter:blur(20px);border:1px solid var(--border);border-radius:24px;padding:24px;}}
.ftabs{{display:flex;gap:8px;flex-wrap:wrap;margin-top:14px;}}
.ftab{{border:1px solid var(--border);background:rgba(255,255,255,.06);color:#fff;border-radius:999px;padding:7px 14px;font-size:12px;cursor:pointer;}}
.ftab.active{{background:var(--peach);color:#0d1420;border-color:transparent;font-weight:700;}}
.sec{{padding:68px 0;}}
.specs{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;}}
.scard{{background:#131c2b;border:1px solid var(--border);border-radius:20px;padding:22px;}}
.scard strong{{display:block;font-size:32px;color:var(--peach);margin-top:6px;}}
.footer{{border-top:1px solid var(--border);padding:26px 0;font-size:12px;color:var(--muted);display:flex;justify-content:space-between;flex-wrap:wrap;gap:12px;}}
@media(max-width:860px){{.hero-bot,.specs{{grid-template-columns:1fr;}}}}
</style>
</head>
<body>
<header class="hero">
  <video class="hero-bg" data-autoplay-visible autoplay loop muted playsinline poster="assets/posters/aeris-rooftop-sky-poster.webp" aria-label="Rooftop infinity pool reflecting golden lavender sunset above city skyline">
    <source src="assets/videos/aeris-rooftop-sky.webm" type="video/webm" />
    <source src="assets/videos/aeris-rooftop-sky.mp4" type="video/mp4" />
  </video>
  <div class="scrim" aria-hidden="true"></div>
  <div class="wrap nav">
    <a class="brand" href="#top">AERIS SKY RESIDENCES</a>
    <span style="font-family:monospace;font-size:12px;color:var(--peach);">FLOORS 48–62 · PRIVATE ELEVATOR</span>
  </div>
  <div class="wrap hero-bot">
    <div>
      <span class="eyebrow">220 METERS ABOVE HORIZON</span>
      <h1>Fall Into<br/>the Sky.</h1>
      <p class="lead">Cantilevered travertine sky terraces, heated infinity lap pools, and 270-degree coastal sunset views above the metropolitan grid.</p>
    </div>
    <aside class="res-card">
      <span class="eyebrow">AVAILABLE SKYLINE RESIDENCES</span>
      <h2 id="rTitle" style="font-size:24px;margin-top:8px;">PH-62 · Crown Infinity Penthouse</h2>
      <p id="rSpec" style="font-size:13px;color:var(--muted);margin-top:8px;">5,840 sq ft interior · 2,100 sq ft travertine pool deck · 4 Bed · $14.8M</p>
      <div class="ftabs">
        <button type="button" class="ftab active" data-r="ph62">PH-62 Crown</button>
        <button type="button" class="ftab" data-r="sk56">Sky Villa 56</button>
        <button type="button" class="ftab" data-r="gd50">Palm Terrace 50</button>
      </div>
    </aside>
  </div>
</header>
<section class="sec">
  <div class="wrap specs">
    <article class="scard"><span class="eyebrow">INFINITY EDGE</span><strong>28 m</strong><p>Heated saltwater pool aligned directly with the western coastal sunset axis.</p></article>
    <article class="scard"><span class="eyebrow">GLAZING</span><strong>4.2 m</strong><p>Acoustic triple-laminated floor-to-ceiling frameless glass walls.</p></article>
    <article class="scard"><span class="eyebrow">CONCIERGE</span><strong>24/7</strong><p>Private helipad access, subterranean climate-controlled vault parking.</p></article>
  </div>
</section>
<footer class="wrap footer"><span>AERIS ARCHITECTURAL REALTY</span><span>Original Golden-Hour Rooftop Film + WebP</span></footer>
<script>{_shared_video_script()}
(function(){{
  const units = {{
    ph62: ['PH-62 · Crown Infinity Penthouse', '5,840 sq ft interior · 2,100 sq ft travertine pool deck · 4 Bed · $14.8M'],
    sk56: ['Sky Villa 56 · Sunset Duplex', '4,120 sq ft interior · Private plunge terrace & double-height gallery · 3 Bed · $8.9M'],
    gd50: ['Palm Terrace 50 · Corner Residence', '3,280 sq ft interior · Wraparound travertine loggia & ocean views · 3 Bed · $6.4M']
  }};
  document.querySelectorAll('.ftab').forEach(b => b.addEventListener('click', () => {{
    document.querySelectorAll('.ftab').forEach(x => x.classList.remove('active'));
    b.classList.add('active');
    const [t, s] = units[b.dataset.r];
    document.getElementById('rTitle').textContent = t;
    document.getElementById('rSpec').textContent = s;
  }}));
}})();
</script>
</body>
</html>"""


def _heliora_html() -> str:
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Heliora — The 12-Billion-Year Life of the Sun</title>
<style>
:root{--bg:#04050a;--amber:#ff9838;--red:#ff4d2e;--cyan:#8ee8ff;--ink:#f6f7fb;--muted:rgba(246,247,251,.72);--border:rgba(255,255,255,.15);}
*{box-sizing:border-box;margin:0;padding:0;}
html,body{min-height:100%;background:var(--bg);color:var(--ink);font-family:Inter,system-ui,sans-serif;overflow-x:hidden;}
.bg-fallback{position:fixed;inset:0;width:100%;height:100%;object-fit:cover;opacity:.38;z-index:0;}
#sunCanvas{position:fixed;inset:0;width:100%;height:100%;z-index:1;display:block;}
.shell{position:relative;z-index:10;min-height:100vh;padding:24px;display:flex;flex-direction:column;justify-content:space-between;max-width:1260px;margin:0 auto;}
.nav{display:flex;justify-content:space-between;align-items:center;gap:14px;flex-wrap:wrap;}
.brand{font-family:monospace;font-size:13px;letter-spacing:.22em;color:#fff;text-decoration:none;}
.panel{max-width:540px;background:rgba(6,8,16,.72);backdrop-filter:blur(18px);border:1px solid var(--border);border-radius:24px;padding:26px;}
.eyebrow{font-family:monospace;font-size:11px;letter-spacing:.18em;text-transform:uppercase;color:var(--amber);}
h1{font-family:Georgia,serif;font-size:clamp(2.4rem,5.2vw,4.2rem);line-height:.98;margin-top:10px;font-weight:400;}
.lead{font-size:14px;color:var(--muted);margin-top:12px;}
.scrub-box{margin-top:20px;padding-top:16px;border-top:1px solid var(--border);}
.scrub-head{display:flex;justify-content:space-between;font-family:monospace;font-size:12px;margin-bottom:8px;}
input[type=range]{width:100%;accent-color:#ff9838;cursor:pointer;}
.stats{margin-top:14px;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;}
.st{background:rgba(255,255,255,.04);border:1px solid var(--border);border-radius:12px;padding:10px;}
.st span{display:block;font-family:monospace;font-size:10px;color:var(--muted);}
.st strong{font-size:15px;color:#fff;}
.foot{display:flex;justify-content:space-between;font-family:monospace;font-size:11px;color:var(--muted);flex-wrap:wrap;gap:10px;}
@media(max-width:640px){.stats{grid-template-columns:1fr;}}
</style>
</head>
<body>
<img class="bg-fallback" src="assets/images/heliora-solar-core.webp" alt="Luminous solar granulation sphere in deep space" />
<canvas id="sunCanvas" aria-label="Interactive WebGL2 3D Solar Evolution Sphere"></canvas>
<div class="shell">
  <header class="nav">
    <a class="brand" href="#top">HELIORA · ASTROPHYSICS LAB</a>
    <span style="font-family:monospace;font-size:11px;color:var(--amber);">WebGL2 3D · assets/models/heliora-solar-core.glb</span>
  </header>
  <main class="panel">
    <span class="eyebrow" id="phaseTag">MAIN SEQUENCE · G2V YELLOW DWARF</span>
    <h1>Life of the Sun.</h1>
    <p class="lead" id="phaseDesc">Hydrogen fusion balances gravity across 4.6 billion years. Drag the cosmic timeline below to watch the real-time 3D solar mesh expand into a Red Giant and collapse into a White Dwarf.</p>
    <div class="scrub-box">
      <div class="scrub-head">
        <span>SOLAR AGE</span>
        <strong id="ageOut" style="color:var(--amber);">4.6 Billion Years</strong>
      </div>
      <input id="ageSlider" type="range" min="0" max="125" value="46" aria-label="Solar age in hundred million years" />
      <div class="stats">
        <div class="st"><span>RADIUS</span><strong id="radOut">1.00 R☉</strong></div>
        <div class="st"><span>SURFACE TEMP</span><strong id="tempOut">5,778 K</strong></div>
        <div class="st"><span>LUMINOSITY</span><strong id="lumOut">1.00 L☉</strong></div>
      </div>
    </div>
  </main>
  <footer class="foot">
    <span>GLTF 2.0 BINARY MESH + CORONAL PLASMA SHADER</span>
    <span>Move pointer to orbit 3D star · Static WebP fallback active</span>
  </footer>
</div>
<script src="assets/models/heliora-solar-core.js"></script>
<script>
(function(){
  const slider = document.getElementById('ageSlider');
  let ageGyr = 4.6, scaleTarget = 0.65, tint = [1.0, 0.62, 0.16];
  function sync(val){
    ageGyr = val / 10;
    document.getElementById('ageOut').textContent = ageGyr.toFixed(1) + ' Billion Years';
    if (ageGyr < 1.0) {
      document.getElementById('phaseTag').textContent = 'PROTOSTAR · GRAVITATIONAL COLLAPSE';
      document.getElementById('radOut').textContent = '0.88 R☉';
      document.getElementById('tempOut').textContent = '4,400 K';
      document.getElementById('lumOut').textContent = '0.70 L☉';
      scaleTarget = 0.56; tint = [1.0, 0.45, 0.14];
    } else if (ageGyr < 9.5) {
      document.getElementById('phaseTag').textContent = 'MAIN SEQUENCE · G2V YELLOW DWARF';
      document.getElementById('radOut').textContent = (1.0 + (ageGyr-4.6)*0.05).toFixed(2) + ' R☉';
      document.getElementById('tempOut').textContent = '5,778 K';
      document.getElementById('lumOut').textContent = (1.0 + (ageGyr-4.6)*0.12).toFixed(2) + ' L☉';
      scaleTarget = 0.68 + (ageGyr-1)*0.02; tint = [1.0, 0.66, 0.20];
    } else if (ageGyr < 11.6) {
      document.getElementById('phaseTag').textContent = 'RED GIANT · HELIUM SHELL EXPANSION';
      document.getElementById('radOut').textContent = '168 R☉';
      document.getElementById('tempOut').textContent = '3,350 K';
      document.getElementById('lumOut').textContent = '2,400 L☉';
      scaleTarget = 1.05; tint = [1.0, 0.24, 0.08];
    } else {
      document.getElementById('phaseTag').textContent = 'WHITE DWARF · CARBON-OXYGEN CORE';
      document.getElementById('radOut').textContent = '0.01 R☉';
      document.getElementById('tempOut').textContent = '28,000 K';
      document.getElementById('lumOut').textContent = '0.04 L☉';
      scaleTarget = 0.28; tint = [0.68, 0.90, 1.0];
    }
  }
  slider.addEventListener('input', () => sync(Number(slider.value)));
  sync(46);

  const canvas = document.getElementById('sunCanvas');
  const mesh = window.__WS_GLB_MESH__;
  const gl = canvas.getContext('webgl2') || canvas.getContext('webgl');
  if (!gl || !mesh) return;
  const vs = `attribute vec3 aP; attribute vec3 aN; uniform float uT; uniform float uS; uniform vec2 uPtr; uniform float uA; varying vec3 vN; varying vec3 vP;
    void main(){
      float ay = uT*0.28 + uPtr.x*0.9; float ax = uPtr.y*0.5;
      float cy=cos(ay), sy=sin(ay), cx=cos(ax), sx=sin(ax);
      vec3 p = aP * uS;
      p = vec3(p.x*cy - p.z*sy, p.y, p.x*sy + p.z*cy);
      p = vec3(p.x, p.y*cx - p.z*sx, p.y*sx + p.z*cx);
      vec3 n = vec3(aN.x*cy - aN.z*sy, aN.y, aN.x*sy + aN.z*cy);
      vN = normalize(n); vP = aP;
      gl_Position = vec4((p.x + 0.42)/uA, p.y, p.z*0.35, 1.0 - p.z*0.25);
    }`;
  const fs = `precision mediump float; varying vec3 vN; varying vec3 vP; uniform float uT; uniform vec3 uTint;
    void main(){
      vec3 n = normalize(vN);
      float gran = 0.5 + 0.5*sin(vP.x*14.0 + uT*1.8)*cos(vP.y*13.0 - uT*1.3)*sin(vP.z*12.0 + uT);
      float limb = pow(1.0 - max(0.0, n.z), 1.8);
      vec3 core = mix(uTint*0.72, vec3(1.0,0.96,0.82), gran*0.55);
      vec3 col = core + uTint * limb * 1.15;
      gl_FragColor = vec4(col, 0.96);
    }`;
  const sh = (t, src) => { const s=gl.createShader(t); gl.shaderSource(s,src); gl.compileShader(s); return s; };
  const pr = gl.createProgram(); gl.attachShader(pr, sh(gl.VERTEX_SHADER,vs)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER,fs)); gl.linkProgram(pr); gl.useProgram(pr);
  const bind = (arr, name) => { const b=gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER,b); gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(arr),gl.STATIC_DRAW); const loc=gl.getAttribLocation(pr,name); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc,3,gl.FLOAT,false,0,0); };
  bind(mesh.positions,'aP'); bind(mesh.normals,'aN');
  const ib=gl.createBuffer(); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,ib); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,new Uint16Array(mesh.indices),gl.STATIC_DRAW);
  gl.enable(gl.DEPTH_TEST); gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA);
  const uT=gl.getUniformLocation(pr,'uT'), uS=gl.getUniformLocation(pr,'uS'), uPtr=gl.getUniformLocation(pr,'uPtr'), uA=gl.getUniformLocation(pr,'uA'), uTint=gl.getUniformLocation(pr,'uTint');
  let px=0, py=0, curS=0.68;
  window.addEventListener('pointermove', e => { px=(e.clientX/window.innerWidth-.5)*2; py=(e.clientY/window.innerHeight-.5)*2; }, {passive:true});
  function resize(){ const d=Math.min(devicePixelRatio||1,2); canvas.width=Math.max(1,canvas.clientWidth*d); canvas.height=Math.max(1,canvas.clientHeight*d); gl.viewport(0,0,canvas.width,canvas.height); }
  resize(); window.addEventListener('resize', resize);
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function frame(ts){
    curS += (scaleTarget - curS) * 0.08;
    gl.clearColor(0,0,0,0); gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
    gl.uniform1f(uT, reduced ? 0.5 : ts*0.001);
    gl.uniform1f(uS, curS);
    gl.uniform2f(uPtr, px, py);
    gl.uniform1f(uA, canvas.width/Math.max(1,canvas.height));
    gl.uniform3fv(uTint, tint);
    gl.drawElements(gl.TRIANGLES, mesh.indices.length, gl.UNSIGNED_SHORT, 0);
    requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);
})();
</script>
</body>
</html>"""


def _halokit_html() -> str:
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Halokit — Spectral Optical Color System</title>
<style>
:root{--bg:#09090b;--card:rgba(21,21,24,.78);--ink:#ededed;--muted:#9a9aa2;--border:rgba(255,255,255,.14);}
*{box-sizing:border-box;margin:0;padding:0;}
html,body{min-height:100%;background:var(--bg);color:var(--ink);font-family:Inter,system-ui,sans-serif;overflow-x:hidden;}
.bg-img{position:fixed;inset:0;width:100%;height:100%;object-fit:cover;opacity:.52;z-index:0;}
#prismCanvas{position:fixed;inset:0;width:100%;height:100%;z-index:1;display:block;pointer-events:none;}
.shell{position:relative;z-index:10;min-height:100vh;max-width:1240px;margin:0 auto;padding:24px;display:flex;flex-direction:column;justify-content:space-between;}
.nav{display:flex;justify-content:space-between;align-items:center;gap:14px;flex-wrap:wrap;}
.brand{font-family:Georgia,serif;font-size:21px;color:#fff;text-decoration:none;letter-spacing:.04em;}
.hero{max-width:560px;background:var(--card);backdrop-filter:blur(18px);border:1px solid var(--border);border-radius:24px;padding:26px;}
.eyebrow{font-family:monospace;font-size:11px;letter-spacing:.18em;text-transform:uppercase;color:#a7f3d0;}
h1{font-family:Georgia,serif;font-size:clamp(2.4rem,5.4vw,4.3rem);line-height:.98;font-weight:400;margin-top:10px;color:#fff;}
.lead{font-size:14px;color:var(--muted);margin-top:12px;}
.swatches{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:8px;margin-top:20px;}
.sw{border:1px solid rgba(255,255,255,.22);border-radius:12px;height:44px;cursor:pointer;transition:transform .2s;}
.sw:hover{transform:translateY(-2px);}
.tok-readout{margin-top:14px;display:flex;justify-content:space-between;align-items:center;font-family:monospace;font-size:12px;background:rgba(0,0,0,.5);border:1px solid var(--border);border-radius:12px;padding:10px 14px;}
.foot{display:flex;justify-content:space-between;font-family:monospace;font-size:11px;color:var(--muted);flex-wrap:wrap;gap:10px;}
</style>
</head>
<body>
<img class="bg-img" src="assets/images/halokit-optical-prism.webp" alt="Optical triangular crystal glass prism refracting white light into a spectrum" />
<canvas id="prismCanvas" aria-label="Interactive WebGL2 3D Optical Glass Prism"></canvas>
<div class="shell">
  <header class="nav">
    <a class="brand" href="#top">Halokit.</a>
    <span style="font-family:monospace;font-size:11px;color:var(--muted);">WebGL2 PRISM · assets/models/halokit-optical-prism.glb</span>
  </header>
  <main class="hero">
    <span class="eyebrow">PERCEPTUAL OKLCH OPTICAL KIT</span>
    <h1>Refracted light,<br/>precision tokens.</h1>
    <p class="lead">Move your cursor across the glass prism to steer dispersion angle. Click any refracted spectral stop below to inspect its exact OKLCH &amp; HEX design token.</p>
    <div class="swatches" id="swatchRow">
      <button type="button" class="sw" style="background:#ff4d5a" data-hex="#FF4D5A" data-ok="oklch(0.66 0.22 18)" aria-label="Spectral Crimson"></button>
      <button type="button" class="sw" style="background:#ff9f38" data-hex="#FF9F38" data-ok="oklch(0.76 0.18 58)" aria-label="Spectral Amber"></button>
      <button type="button" class="sw" style="background:#f5e663" data-hex="#F5E663" data-ok="oklch(0.91 0.16 102)" aria-label="Spectral Solar"></button>
      <button type="button" class="sw" style="background:#38e8a8" data-hex="#38E8A8" data-ok="oklch(0.84 0.16 164)" aria-label="Spectral Mint"></button>
      <button type="button" class="sw" style="background:#38bdf8" data-hex="#38BDF8" data-ok="oklch(0.76 0.14 230)" aria-label="Spectral Cyan"></button>
      <button type="button" class="sw" style="background:#a855f7" data-hex="#A855F7" data-ok="oklch(0.64 0.24 303)" aria-label="Spectral Violet"></button>
    </div>
    <div class="tok-readout">
      <span id="tokVal">#38BDF8 · oklch(0.76 0.14 230)</span>
      <span id="angleVal" style="color:#a7f3d0;">IOR 1.52</span>
    </div>
  </main>
  <footer class="foot">
    <span>HALOKIT OPTICAL INSTRUMENTS</span>
    <span>GLB Prism Mesh + Real-Time Spectral Shader</span>
  </footer>
</div>
<script src="assets/models/halokit-optical-prism.js"></script>
<script>
(function(){
  document.querySelectorAll('.sw').forEach(btn => btn.addEventListener('click', () => {
    document.getElementById('tokVal').textContent = btn.dataset.hex + ' · ' + btn.dataset.ok;
  }));
  const canvas = document.getElementById('prismCanvas');
  const mesh = window.__WS_GLB_MESH__;
  const gl = canvas.getContext('webgl2') || canvas.getContext('webgl');
  if (!gl || !mesh) return;
  const vs = `attribute vec3 aP; attribute vec3 aN; uniform float uT; uniform vec2 uPtr; uniform float uA; varying vec3 vN;
    void main(){
      float ay = 0.55 + uT*0.25 + uPtr.x*0.95; float ax = 0.22 + uPtr.y*0.45;
      float cy=cos(ay), sy=sin(ay), cx=cos(ax), sx=sin(ax);
      vec3 p = aP * 0.62;
      p = vec3(p.x*cy - p.z*sy, p.y, p.x*sy + p.z*cy);
      p = vec3(p.x, p.y*cx - p.z*sx, p.y*sx + p.z*cx);
      vec3 n = vec3(aN.x*cy - aN.z*sy, aN.y, aN.x*sy + aN.z*cy);
      vN = normalize(n);
      gl_Position = vec4((p.x + 0.44)/uA, p.y, p.z*0.35, 1.0 - p.z*0.28);
    }`;
  const fs = `precision mediump float; varying vec3 vN;
    void main(){
      vec3 n = normalize(vN);
      float fres = pow(1.0 - abs(n.z), 2.1);
      vec3 spec = vec3(0.5+0.5*sin(n.x*5.0), 0.5+0.5*sin(n.y*5.0+2.1), 0.5+0.5*sin(n.z*5.0+4.2));
      vec3 col = mix(vec3(0.08,0.09,0.12), spec, fres*0.88) + vec3(0.32)*pow(max(0.0,n.y),5.0);
      gl_FragColor = vec4(col, 0.76);
    }`;
  const sh = (t, src) => { const s=gl.createShader(t); gl.shaderSource(s,src); gl.compileShader(s); return s; };
  const pr = gl.createProgram(); gl.attachShader(pr, sh(gl.VERTEX_SHADER,vs)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER,fs)); gl.linkProgram(pr); gl.useProgram(pr);
  const bind = (arr, name) => { const b=gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER,b); gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(arr),gl.STATIC_DRAW); const loc=gl.getAttribLocation(pr,name); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc,3,gl.FLOAT,false,0,0); };
  bind(mesh.positions,'aP'); bind(mesh.normals,'aN');
  const ib=gl.createBuffer(); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,ib); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,new Uint16Array(mesh.indices),gl.STATIC_DRAW);
  gl.enable(gl.DEPTH_TEST); gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA);
  const uT=gl.getUniformLocation(pr,'uT'), uPtr=gl.getUniformLocation(pr,'uPtr'), uA=gl.getUniformLocation(pr,'uA');
  let px=0, py=0;
  window.addEventListener('pointermove', e => {
    px=(e.clientX/window.innerWidth-.5)*2; py=(e.clientY/window.innerHeight-.5)*2;
    document.getElementById('angleVal').textContent = 'IOR ' + (1.48 + Math.abs(px)*0.18).toFixed(2);
  }, {passive:true});
  function resize(){ const d=Math.min(devicePixelRatio||1,2); canvas.width=Math.max(1,canvas.clientWidth*d); canvas.height=Math.max(1,canvas.clientHeight*d); gl.viewport(0,0,canvas.width,canvas.height); }
  resize(); window.addEventListener('resize', resize);
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function frame(ts){
    gl.clearColor(0,0,0,0); gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
    gl.uniform1f(uT, reduced ? 0.2 : ts*0.001);
    gl.uniform2f(uPtr, px, py);
    gl.uniform1f(uA, canvas.width/Math.max(1,canvas.height));
    gl.drawElements(gl.TRIANGLES, mesh.indices.length, gl.UNSIGNED_SHORT, 0);
    requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);
})();
</script>
</body>
</html>"""


def _vesper_html() -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Vesper — Monochrome AI Operations Workspace</title>
<style>
:root{{--bg:#040405;--card:rgba(16,16,19,.82);--ink:#ffffff;--muted:#9a9aa0;--border:rgba(255,255,255,.14);}}
*{{box-sizing:border-box;margin:0;padding:0;}}
html,body{{min-height:100%;background:var(--bg);color:var(--ink);font-family:Inter,system-ui,sans-serif;overflow-x:hidden;}}
.wave-bg{{position:fixed;inset:0;width:100%;height:100%;object-fit:cover;opacity:.55;z-index:0;}}
.scrim{{position:fixed;inset:0;background:radial-gradient(circle at 50% 40%,rgba(4,4,5,.2),rgba(4,4,5,.88));z-index:1;pointer-events:none;}}
.wrap{{position:relative;z-index:10;max-width:1240px;margin:0 auto;padding:22px 24px 48px;}}
.topbar{{display:flex;justify-content:space-between;align-items:center;padding:12px 18px;border:1px solid var(--border);border-radius:16px;background:var(--card);backdrop-filter:blur(16px);gap:14px;flex-wrap:wrap;}}
.brand{{font-family:monospace;font-weight:700;letter-spacing:.22em;font-size:13px;}}
.tabs{{display:flex;gap:8px;flex-wrap:wrap;}}
.tab{{border:1px solid var(--border);background:transparent;color:var(--muted);border-radius:999px;padding:6px 14px;font-size:12px;cursor:pointer;}}
.tab.active{{background:#fff;color:#050506;border-color:transparent;font-weight:700;}}
.hero-row{{margin-top:26px;display:grid;grid-template-columns:1.05fr .95fr;gap:22px;align-items:start;}}
.panel{{background:var(--card);backdrop-filter:blur(20px);border:1px solid var(--border);border-radius:22px;padding:24px;}}
.eyebrow{{font-family:monospace;font-size:11px;letter-spacing:.18em;text-transform:uppercase;color:var(--muted);}}
h1{{font-size:clamp(2.2rem,4.8vw,3.6rem);line-height:1.02;letter-spacing:-.04em;margin-top:10px;}}
.kpis{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-top:20px;}}
.kpi{{border:1px solid var(--border);border-radius:14px;padding:14px;background:rgba(255,255,255,.03);}}
.kpi span{{display:block;font-family:monospace;font-size:10px;color:var(--muted);}}
.kpi strong{{font-size:24px;display:block;margin-top:4px;}}
.queue-item{{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:12px 14px;border:1px solid var(--border);border-radius:14px;margin-top:10px;background:rgba(255,255,255,.02);font-size:13px;}}
.pill{{font-family:monospace;font-size:10px;padding:4px 9px;border-radius:999px;border:1px solid var(--border);}}
.cmd-row{{margin-top:16px;display:flex;gap:8px;}}
.cmd-row input{{flex:1;background:#0a0a0c;border:1px solid var(--border);color:#fff;border-radius:12px;padding:10px 14px;font-size:13px;}}
.cmd-row button{{background:#fff;color:#050506;border:none;border-radius:12px;padding:10px 16px;font-weight:700;font-size:12px;cursor:pointer;}}
@media(max-width:860px){{.hero-row,.kpis{{grid-template-columns:1fr;}}}}
</style>
</head>
<body>
<video class="wave-bg" data-autoplay-visible autoplay loop muted playsinline poster="assets/posters/vesper-particle-wave-poster.webp" aria-label="Monochrome glowing particle silk wave undulating in dark void">
  <source src="assets/videos/vesper-particle-wave.webm" type="video/webm" />
  <source src="assets/videos/vesper-particle-wave.mp4" type="video/mp4" />
</video>
<div class="scrim" aria-hidden="true"></div>
<div class="wrap">
  <header class="topbar">
    <span class="brand">VESPER // AGENT OS</span>
    <div class="tabs">
      <button type="button" class="tab active" data-f="all">All Pipelines</button>
      <button type="button" class="tab" data-f="running">Active</button>
      <button type="button" class="tab" data-f="verified">Verified</button>
    </div>
  </header>
  <main class="hero-row">
    <section class="panel">
      <span class="eyebrow">QUIET AUTONOMOUS EXECUTION</span>
      <h1>Orchestrate agents at signal speed.</h1>
      <p style="color:var(--muted);font-size:14px;margin-top:12px;">Zero-noise monochrome telemetry workspace with deterministic sandboxing, real-time queue controls, and audit logs.</p>
      <div class="kpis">
        <div class="kpi"><span>THROUGHPUT</span><strong id="kT">99.94%</strong></div>
        <div class="kpi"><span>MEDIAN LATENCY</span><strong>42 ms</strong></div>
        <div class="kpi"><span>ACTIVE WORKERS</span><strong id="kW">14</strong></div>
      </div>
      <div class="cmd-row">
        <input id="cmdIn" type="text" placeholder="Dispatch task to agent queue..." aria-label="Dispatch task" />
        <button type="button" id="cmdBtn">Run</button>
      </div>
    </section>
    <section class="panel">
      <span class="eyebrow">LIVE WORKSTREAM QUEUE</span>
      <div id="qList"></div>
    </section>
  </main>
</div>
<script>{_shared_video_script()}
(function(){{
  const items = [
    {{name:'Contract Compliance Audit #412', state:'verified', ms:'1.2s'}},
    {{name:'Vector Index Re-ranker · Batch 09', state:'running', ms:'0.4s'}},
    {{name:'Financial Reconciliation Pipeline', state:'verified', ms:'2.1s'}},
    {{name:'Real-Time Anomaly Classifier', state:'running', ms:'0.8s'}}
  ];
  let filter = 'all';
  function render(){{
    const el = document.getElementById('qList');
    const vis = items.filter(i => filter === 'all' || i.state === filter);
    el.innerHTML = vis.map(i => `<div class="queue-item"><span>${{i.name}}</span><span class="pill">${{i.state.toUpperCase()}} · ${{i.ms}}</span></div>`).join('');
    document.getElementById('kW').textContent = String(10 + items.length);
  }}
  document.querySelectorAll('.tab').forEach(b => b.addEventListener('click', () => {{
    document.querySelectorAll('.tab').forEach(x => x.classList.remove('active'));
    b.classList.add('active'); filter = b.dataset.f; render();
  }}));
  document.getElementById('cmdBtn').addEventListener('click', () => {{
    const inp = document.getElementById('cmdIn');
    const v = inp.value.trim();
    if (!v) return;
    items.unshift({{name: v.slice(0,60), state:'running', ms:'0.1s'}});
    inp.value = ''; render();
  }});
  render();
}})();
</script>
</body>
</html>"""


# ==================== SECTION 1: PILOT REVIEW + MOBILE CAPTURES ====================

def review_pilot_batch() -> List[Dict[str, Any]]:
    """Audita los 5 proyectos piloto contra su especificación y agrega capturas móviles 390x844."""
    init_db()
    conn = get_conn()
    reviews: List[Dict[str, Any]] = []
    for slug in PILOT_SLUGS:
        spec_row = conn.execute(
            "SELECT prompt_id, spec_json, priority_tier, quality_status FROM visual_specs WHERE project_slug = ?",
            (slug,),
        ).fetchone()
        assets_rows = conn.execute(
            "SELECT asset_type, format, size_bytes, quality_status FROM visual_assets WHERE project_slug = ?",
            (slug,),
        ).fetchall()
        v_count = conn.execute(
            "SELECT COUNT(*) FROM project_versions WHERE project_slug = ?",
            (slug,),
        ).fetchone()[0]

        after_png = safe_join(THUMBNAILS_DIR, f"{slug}.png")
        mob_png = safe_join(THUMBNAILS_DIR, f"{slug}-mobile.png")
        val = capture_preview_snapshot(slug, after_png, mobile_png_path=mob_png)
        mob_webp = project_file(slug, "assets", "posters", "after-mobile.webp")
        mob_ok = _png_to_webp(mob_png, mob_webp)

        # Update manifest before_after with mobile_poster
        mpath = project_file(slug, "asset_manifest.json")
        if os.path.isfile(mpath):
            with open(mpath, encoding="utf-8") as handle:
                manifest = json.load(handle)
            ba = manifest.get("before_after") or {}
            if mob_ok:
                ba["after_mobile_poster"] = "assets/posters/after-mobile.webp"
            ba["pilot_v2_revalidation"] = {
                "ok": val.get("ok"),
                "console_errors": val.get("console_errors", []),
                "viewports": val.get("viewports", {}),
            }
            manifest["before_after"] = ba
            with open(mpath, "w", encoding="utf-8") as handle:
                json.dump(manifest, handle, ensure_ascii=False, indent=2)

        reviews.append({
            "slug": slug,
            "prompt_id": spec_row["prompt_id"] if spec_row else "",
            "versions_preserved": v_count,
            "assets_count": len(assets_rows),
            "asset_types": sorted({r["asset_type"] for r in assets_rows}),
            "mobile_snapshot_captured": mob_ok,
            "chrome_ok": bool(val.get("ok")),
            "console_errors": val.get("console_errors", []),
            "viewports": val.get("viewports", {}),
        })
    conn.close()
    return reviews


# ==================== SECTION 3-6: BATCH 2 EXECUTION VIA VISUAL QUEUE ====================

BATCH_TWO_TARGETS = [
    {"slug": "prod-viva", "prompt_id": "01-sites__157-viva-havana-nights-v2", "archetype": "cinematic_hero", "src": "viva-havana-night.jpg", "stem": "viva-havana-night", "video_mode": "ambient_pan", "html_fn": _viva_html, "art_prompt": "Rain-slick Old Havana colonial street at night glowing with amber/crimson/turquoise neon signs"},
    {"slug": "prod-wildline", "prompt_id": "01-sites__120-wildline-wildlife-series", "archetype": "cinematic_documentary", "src": "wildline-polar-bear.jpg", "stem": "wildline-polar-bear", "video_mode": "dolly_in", "html_fn": _wildline_html, "art_prompt": "Solitary polar bear on fractured Arctic sea ice facing a glowing rose-pink horizon sun"},
    {"slug": "prod-savarra", "prompt_id": "01-sites__35-savarra-safari-lodge", "archetype": "luxury_hospitality", "src": "savarra-safari-veranda.jpg", "stem": "savarra-safari-veranda", "video_mode": "ambient_pan", "html_fn": _savarra_html, "art_prompt": "Handcrafted teak safari lodge veranda overlooking silhouetted acacia tree at golden-hour sunset"},
    {"slug": "prod-ostara", "prompt_id": "01-sites__143-ostara-aged-cheese", "archetype": "luxury_gastronomy", "src": "ostara-aged-cheese.jpg", "stem": "ostara-aged-cheese", "video_mode": "spotlight_sweep", "html_fn": _ostara_html, "art_prompt": "Cave-aged alpine cheese wheel on matte black basalt slate with tyrosine flakes in chiaroscuro lighting"},
    {"slug": "prod-vellum", "prompt_id": "01-sites__147-vellum-turntable-shop", "archetype": "ecommerce_3d_fashion", "src": "vellum-satin-couture.jpg", "stem": "vellum-satin-couture", "video_mode": "spotlight_sweep", "html_fn": _vellum_html, "glb": ("vellum-couture-plinth", build_couture_plinth_mesh), "art_prompt": "Sculptural black silk satin evening dress on illuminated amethyst-violet turntable plinth + 3D GLB plinth"},
    {"slug": "prod-jasmine", "prompt_id": "01-sites__137-jasmine-jasmine-cream-scroll", "archetype": "ecommerce_beauty", "src": "jasmine-botanical-cream.jpg", "stem": "jasmine-botanical-cream", "video_mode": "ambient_pan", "html_fn": _jasmine_html, "art_prompt": "Matte alabaster jasmine hand cream tube in concentric water ripples beside fresh white jasmine blossom"},
    {"slug": "prod-aeris", "prompt_id": "01-sites__155-aeris-infinity-zoom", "archetype": "real_estate_luxury", "src": "aeris-rooftop-sky.jpg", "stem": "aeris-rooftop-sky", "video_mode": "dolly_in", "html_fn": _aeris_html, "art_prompt": "Sky-high penthouse rooftop infinity pool reflecting golden-peach and lavender sunset horizon"},
    {"slug": "prod-heliora", "prompt_id": "01-sites__185-heliora-lifeline-sun-hero", "archetype": "webgl_3d_science", "src": "heliora-solar-core.jpg", "stem": "heliora-solar-core", "video_mode": None, "html_fn": _heliora_html, "glb": ("heliora-solar-core", build_solar_sphere_mesh), "art_prompt": "Interactive WebGL2 3D solar granulation sphere (GLB mesh) scaling through 12B years of stellar evolution"},
    {"slug": "prod-halokit", "prompt_id": "01-sites__50-halokit-halo-prism", "archetype": "webgl_3d_design", "src": "halokit-optical-prism.jpg", "stem": "halokit-optical-prism", "video_mode": None, "html_fn": _halokit_html, "glb": ("halokit-optical-prism", build_optical_prism_mesh), "art_prompt": "Interactive WebGL2 3D optical triangular crystal prism (GLB mesh) splitting light into real-time spectral tokens"},
    {"slug": "prod-vesper", "prompt_id": "01-sites__272-vesper-agent-wave", "archetype": "interactive_dashboard", "src": "vesper-particle-wave.jpg", "stem": "vesper-particle-wave", "video_mode": "ambient_pan", "html_fn": _vesper_html, "art_prompt": "Moody monochrome luminous particle silk wave powering an interactive AI operations telemetry workspace"},
]


def _process_batch2_item(item: Dict[str, Any]) -> Dict[str, Any]:
    slug = validate_slug(item["slug"])
    prompt_id = item["prompt_id"]
    stem = item["stem"]
    src_abs = os.path.join(SOURCE_ASSETS_DIR, item["src"])
    if not os.path.isfile(src_abs):
        raise FileNotFoundError(f"Imagen fuente no encontrada: {src_abs}")

    ensure_project_asset_tree(slug)
    idx_path = project_file(slug, "index.html")
    before_png = safe_join(THUMBNAILS_DIR, f"{slug}-before.png")
    before_webp = project_file(slug, "assets", "posters", "before-snapshot.webp")

    conn = get_conn()
    v1_row = conn.execute(
        "SELECT html_content FROM project_versions WHERE project_slug = ? AND version = 1",
        (slug,),
    ).fetchone()
    if not v1_row:
        with open(idx_path, encoding="utf-8") as handle:
            v1_html = handle.read()
        ensure_initial_version(slug, v1_html, engine_used="pre_visual_engine_v1")
    else:
        v1_html = v1_row["html_content"]

    if not os.path.isfile(before_webp) or os.path.getsize(before_webp) < 1000:
        with open(idx_path, "w", encoding="utf-8") as handle:
            handle.write(v1_html)
        before_val = capture_preview_snapshot(slug, before_png)
        _png_to_webp(before_png, before_webp)
    else:
        before_val = {"ok": True, "reused_existing_before": True}

    spec_row = conn.execute("SELECT spec_json FROM visual_specs WHERE prompt_id = ?", (prompt_id,)).fetchone()
    spec = json.loads(spec_row["spec_json"]) if spec_row else {"name": slug, "category": item["archetype"]}
    conn.close()

    files_produced: List[str] = []
    # 1. Optimize desktop + mobile WebP
    img_info = optimize_image_to_webp(src_abs, slug, "images", stem, make_mobile=True)
    register_visual_asset(
        asset_id=f"{slug}-hero-img",
        source_prompt_id=prompt_id,
        project_slug=slug,
        asset_type="background",
        generation_prompt=item["art_prompt"],
        engine_used="session_image_gen+pillow_webp",
        model_used="session_image_gen_v1",
        resolution=img_info["resolution"],
        duration_sec=0.0,
        size_bytes=img_info["size_bytes"],
        fmt="WEBP",
        local_path=img_info["local_path"],
        hardware_metrics={"duration_ms": img_info["duration_ms"]},
    )
    files_produced.append(img_info["local_path"])
    if img_info.get("mobile"):
        mob = img_info["mobile"]
        register_visual_asset(
            asset_id=f"{slug}-hero-mob",
            source_prompt_id=prompt_id,
            project_slug=slug,
            asset_type="image",
            generation_prompt=f"Mobile 4:5 editorial crop — {item['art_prompt']}",
            engine_used="pillow_webp",
            model_used="webp_method6",
            resolution=mob["resolution"],
            duration_sec=0.0,
            size_bytes=mob["size_bytes"],
            fmt="WEBP",
            local_path=mob["local_path"],
        )
        files_produced.append(mob["local_path"])

    # 2. Optional FFmpeg cinematic video + WebM + poster
    if item.get("video_mode"):
        vid = generate_cinematic_video(
            src_abs,
            slug,
            stem,
            mode=item["video_mode"],
            duration_sec=6,
            also_webm=True,
        )
        register_visual_asset(
            asset_id=f"{slug}-hero-video",
            source_prompt_id=prompt_id,
            project_slug=slug,
            asset_type="video",
            generation_prompt=f"Cinematic {item['video_mode']} motion loop — {item['art_prompt']}",
            engine_used="ffmpeg_8.1_libx264_vp9",
            model_used=f"{item['video_mode']}_v2",
            resolution=vid["resolution"],
            duration_sec=vid["duration_sec"],
            size_bytes=vid["size_bytes"],
            fmt="MP4",
            local_path=vid["local_path"],
            hardware_metrics={"duration_ms": vid["duration_ms"]},
        )
        register_visual_asset(
            asset_id=f"{slug}-hero-poster",
            source_prompt_id=prompt_id,
            project_slug=slug,
            asset_type="poster",
            generation_prompt=f"Local WebP video poster for {slug}",
            engine_used="pillow_webp",
            model_used="webp_method6",
            resolution=vid["poster"]["resolution"],
            duration_sec=0.0,
            size_bytes=vid["poster"]["size_bytes"],
            fmt="WEBP",
            local_path=vid["poster"]["local_path"],
        )
        files_produced.extend([vid["local_path"], vid["poster"]["local_path"]])
        if vid.get("webm"):
            files_produced.append(vid["webm"]["local_path"])

    # 3. Optional 3D binary GLB PBR model + JS bridge
    if item.get("glb"):
        g_stem, g_builder = item["glb"]
        glb_abs = project_file(slug, "assets", "models", f"{g_stem}.glb")
        js_abs = project_file(slug, "assets", "models", f"{g_stem}.js")
        glb_info = export_glb(g_builder(), glb_abs, js_bridge_path=js_abs)
        register_visual_asset(
            asset_id=f"{slug}-glb-model",
            source_prompt_id=prompt_id,
            project_slug=slug,
            asset_type="model_3d",
            generation_prompt=f"Binary glTF 2.0 PBR 3D mesh for {slug}",
            engine_used="python_numpy_gltf2",
            model_used="procedural_pbr_glb_v2",
            resolution=f"{glb_info['vertices']}v/{glb_info['triangles']}t",
            duration_sec=0.0,
            size_bytes=glb_info["bytes"],
            fmt="GLB",
            local_path=f"assets/models/{g_stem}.glb",
        )
        files_produced.append(f"assets/models/{g_stem}.glb")

    # 4. Dedicated texture & SVG mark where referenced
    if slug == "prod-viva":
        tex = generate_procedural_texture(slug, "viva-grain", style="film_grain")
        icon = write_safe_svg_icon(slug, "viva-mark.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="#3dd9d6" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M8 12h8M12 8v8"/></svg>')
        register_visual_asset(asset_id=f"{slug}-grain-tex", source_prompt_id=prompt_id, project_slug=slug, asset_type="texture", generation_prompt="35mm Cuban night cinema grain overlay", engine_used="python_numpy_pillow", model_used="procedural_grain_v1", resolution=tex["resolution"], duration_sec=0.0, size_bytes=tex["size_bytes"], fmt="WEBP", local_path=tex["local_path"])
        register_visual_asset(asset_id=f"{slug}-mark-icon", source_prompt_id=prompt_id, project_slug=slug, asset_type="icon", generation_prompt="Viva geometric monogram icon", engine_used="svg_sanitizer", model_used="vector_v1", resolution="vector", duration_sec=0.0, size_bytes=icon["size_bytes"], fmt="SVG", local_path=icon["local_path"])
        files_produced.extend([tex["local_path"], icon["local_path"]])

    # 5. Write bespoke standalone HTML & preserve version
    new_html = item["html_fn"]()
    with open(idx_path, "w", encoding="utf-8") as handle:
        handle.write(new_html)
    ver_num = _save_new_version(
        slug,
        new_html,
        instruction="Visual Asset Engine 2.0 — Producción multimedia original (Lote 2)",
        engine_used="visual_asset_engine_v2",
    )

    # 6. Capture AFTER Desktop + AFTER Mobile in Chrome headless
    after_png = safe_join(THUMBNAILS_DIR, f"{slug}.png")
    mob_png = safe_join(THUMBNAILS_DIR, f"{slug}-mobile.png")
    after_val = capture_preview_snapshot(slug, after_png, mobile_png_path=mob_png)
    after_webp = project_file(slug, "assets", "posters", "after-snapshot.webp")
    mob_webp = project_file(slug, "assets", "posters", "after-mobile.webp")
    _png_to_webp(after_png, after_webp)
    _png_to_webp(mob_png, mob_webp)

    comparison = {
        "before_poster": "assets/posters/before-snapshot.webp",
        "after_poster": "assets/posters/after-snapshot.webp",
        "after_mobile_poster": "assets/posters/after-mobile.webp",
        "before_ok": bool(before_val.get("ok")),
        "after_ok": bool(after_val.get("ok")),
        "after_console_errors": after_val.get("console_errors", []),
        "after_viewports": after_val.get("viewports", {}),
        "version": ver_num,
    }
    manifest = write_project_visual_manifests(slug, prompt_id, spec, comparison)

    # Keep explicit pending_human_review status in visual_specs
    conn = get_conn()
    conn.execute(
        "UPDATE visual_specs SET quality_status = 'pending_human_review' WHERE prompt_id = ?",
        (prompt_id,),
    )
    conn.commit()
    conn.close()

    return {
        "slug": slug,
        "prompt_id": prompt_id,
        "archetype": item["archetype"],
        "engine_used": "session_image_gen + ffmpeg_8.1 + python_glb_pbr + webgl2",
        "model_used": "visual_asset_engine_v2",
        "files_produced": files_produced,
        "assets_count": manifest["total_assets"],
        "total_asset_bytes": manifest["total_bytes"],
        "before_ok": comparison["before_ok"],
        "after_ok": comparison["after_ok"],
        "after_console_errors": comparison["after_console_errors"],
        "after_viewports": comparison["after_viewports"],
        "version": ver_num,
    }


def run_v2_pipeline() -> Dict[str, Any]:
    init_db()
    t0 = time.perf_counter()
    hw_start = probe_hardware()
    adapters = probe_all_adapters()
    pilot_review = review_pilot_batch()

    batch2_results: List[Dict[str, Any]] = []
    for item in BATCH_TWO_TARGETS:
        job = enqueue_visual_job(
            project_slug=item["slug"],
            prompt_id=item["prompt_id"],
            artistic_prompt=item["art_prompt"],
            engine_used="visual_asset_engine_v2",
            model_used="hybrid_local_session",
            batch_label="batch_2_premium",
        )
        outcome_holder: Dict[str, Any] = {}

        def _handler(_job, _item=item):
            res = _process_batch2_item(_item)
            outcome_holder.update(res)
            return res

        finished_job = run_job_with_handler(job["id"], _handler)
        batch2_results.append({
            **outcome_holder,
            "job_id": finished_job["id"],
            "job_status": finished_job["status"],
            "job_duration_ms": finished_job["duration_ms"],
            "job_error": finished_job.get("error_message"),
        })

    hw_end = probe_hardware()
    return {
        "total_elapsed_ms": round((time.perf_counter() - t0) * 1000),
        "hardware_before": hw_start,
        "hardware_after": hw_end,
        "adapters_summary": adapters["summary"],
        "pilot_review": pilot_review,
        "batch_two_results": batch2_results,
    }


if __name__ == "__main__":
    print(json.dumps(run_v2_pipeline(), ensure_ascii=False, indent=2))
