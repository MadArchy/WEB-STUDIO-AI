"""Lote 1 de mejora visual real para 5 recursos representativos de Web Studio AI."""

from __future__ import annotations

import json
import os
import shutil
import time
from typing import Any, Dict, List

from ai_editor import _save_new_version, ensure_initial_version
from db import THUMBNAILS_DIR, get_conn, init_db
from glb_builder import build_lathe_vessel_mesh, build_smoked_glass_shards_mesh, export_glb
from pathsafe import project_file, safe_join, validate_slug
from visual_engine import (
    analyze_all_prompts,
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

SOURCE_ASSETS_DIR = r"C:\Users\user\.cursor\projects\c-Users-user-Desktop-set-de-paginas-web\assets"


def _prisma_html() -> str:
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Prisma — Visual Artists &amp; Filmmakers Collective</title>
<style>
:root{--bg:#000000;--card:#101010;--feat:#181818;--cream:#DEDBC8;--ink:#E1E0CC;--muted:rgba(222,219,200,.68);--border:rgba(222,219,200,.14);}
*{box-sizing:border-box;margin:0;padding:0;}
html{scroll-behavior:smooth;background:var(--bg);color:var(--ink);font-family:'Inter Tight',Inter,system-ui,sans-serif;}
body{overflow-x:hidden;line-height:1.5;background:var(--bg);}
a{color:inherit;text-decoration:none;}
.wrap{max-width:1280px;margin:0 auto;padding:0 24px;}
.hero-shell{min-height:100vh;padding:18px;display:flex;flex-direction:column;}
.hero-frame{position:relative;flex:1;min-height:calc(100vh - 36px);border-radius:28px;overflow:hidden;border:1px solid var(--border);background:#0a0908;display:flex;flex-direction:column;justify-content:space-between;}
.hero-media{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:contrast(1.04) saturate(1.02);}
.grain{position:absolute;inset:0;background:url('assets/textures/prisma-grain.webp') repeat;opacity:.22;mix-blend-mode:overlay;pointer-events:none;}
.vignette{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.38) 0%,rgba(0,0,0,.14) 45%,rgba(0,0,0,.78) 100%);pointer-events:none;}
.nav-pill{position:relative;z-index:10;align-self:center;background:#000;border:1px solid var(--border);border-top:none;border-radius:0 0 22px 22px;padding:10px 26px;display:flex;flex-wrap:wrap;gap:24px;font-size:13px;color:rgba(225,224,204,.82);}
.nav-pill a:hover{color:#fff;}
.hero-bottom{position:relative;z-index:10;padding:36px 38px 34px;display:grid;grid-template-columns:1.35fr .65fr;gap:28px;align-items:end;}
.hero-title{font-size:clamp(4.4rem,15vw,11.5rem);font-weight:500;line-height:.84;letter-spacing:-.065em;color:var(--ink);position:relative;display:inline-block;}
.hero-title sup{font-size:.28em;vertical-align:super;margin-left:4px;color:var(--cream);}
.hero-side{display:flex;flex-direction:column;gap:20px;align-items:flex-start;}
.hero-copy{font-size:15px;color:var(--muted);line-height:1.45;max-width:380px;}
.cta-pill{display:inline-flex;align-items:center;gap:14px;background:var(--cream);color:#050505;padding:7px 8px 7px 22px;border-radius:999px;font-weight:600;font-size:14px;transition:gap .25s ease,transform .25s ease;}
.cta-pill:hover{gap:20px;transform:translateY(-2px);}
.cta-dot{width:36px;height:36px;border-radius:999px;background:#000;color:var(--cream);display:grid;place-items:center;}
.section{padding:88px 0;}
.about-card{background:var(--card);border:1px solid var(--border);border-radius:28px;padding:64px 48px;text-align:center;}
.eyebrow{font-family:monospace;font-size:11px;letter-spacing:.18em;text-transform:uppercase;color:var(--cream);opacity:.82;}
.about-h2{margin:20px auto 0;max-width:860px;font-size:clamp(2rem,4.6vw,4rem);font-weight:400;line-height:.98;letter-spacing:-.03em;}
.about-h2 em{font-family:Georgia,'Playfair Display',serif;font-style:italic;color:#fff;}
.scroll-story{margin:34px auto 0;max-width:680px;font-size:16px;line-height:1.7;color:var(--cream);}
.scroll-story span{transition:opacity .25s ease;}
.feat-head{margin-bottom:36px;max-width:740px;}
.feat-head h2{font-size:clamp(1.6rem,3vw,2.6rem);font-weight:400;line-height:1.15;}
.feat-head .dim{color:rgba(222,219,200,.42);}
.feat-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;}
.fcard{position:relative;min-height:420px;border-radius:22px;overflow:hidden;border:1px solid var(--border);background:var(--feat);padding:24px;display:flex;flex-direction:column;justify-content:space-between;}
.fcard-video{padding:0;}
.fcard-video video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;}
.fcard-video .foverlay{position:relative;z-index:2;margin-top:auto;padding:24px;background:linear-gradient(180deg,transparent,rgba(0,0,0,.82));}
.fcard h3{font-size:20px;font-weight:500;color:var(--ink);}
.fcard p{font-size:14px;color:var(--muted);margin-top:8px;}
.metric{font-size:44px;font-weight:500;letter-spacing:-.04em;color:var(--cream);}
.badge-row{display:flex;gap:8px;flex-wrap:wrap;}
.chip{border:1px solid var(--border);border-radius:999px;padding:6px 12px;font-size:12px;color:var(--muted);}
.footer{border-top:1px solid var(--border);padding:34px 0;font-size:13px;color:var(--muted);display:flex;justify-content:space-between;flex-wrap:wrap;gap:14px;}
@media (max-width:1024px){.feat-grid{grid-template-columns:repeat(2,minmax(0,1fr));}.hero-bottom{grid-template-columns:1fr;}}
@media (max-width:640px){.hero-shell{padding:10px;}.hero-frame{min-height:calc(100vh - 20px);border-radius:20px;}.hero-bottom{padding:22px;}.nav-pill{gap:12px;padding:8px 14px;font-size:11px;}.about-card{padding:36px 22px;}.feat-grid{grid-template-columns:1fr;}}
@media (prefers-reduced-motion:reduce){.cta-pill{transition:none;}}
</style>
</head>
<body>
<section class="hero-shell" id="top">
  <div class="hero-frame">
    <video class="hero-media" data-autoplay-visible autoplay loop muted playsinline poster="assets/posters/prisma-hero-cliff-poster.webp" aria-label="Filmmaker working on a cliff above sunlit clouds">
      <source src="assets/videos/prisma-hero-cliff.webm" type="video/webm" />
      <source src="assets/videos/prisma-hero-cliff.mp4" type="video/mp4" />
    </video>
    <div class="grain" aria-hidden="true"></div>
    <div class="vignette" aria-hidden="true"></div>
    <nav class="nav-pill" aria-label="Primary navigation">
      <a href="#about">Our story</a>
      <a href="#features">Collective</a>
      <a href="#features">Workshops</a>
      <a href="#features">Programs</a>
      <a href="#inquiries">Inquiries</a>
    </nav>
    <div class="hero-bottom">
      <h1 class="hero-title">Prisma<sup>*</sup></h1>
      <div class="hero-side">
        <p class="hero-copy">Prisma is a worldwide network of visual artists, filmmakers and storytellers bound not by place, status or labels but by passion and hunger to unlock potential through our unique perspectives.</p>
        <a class="cta-pill" href="#inquiries">
          <span>Join the lab</span>
          <span class="cta-dot" aria-hidden="true"><img src="assets/icons/arrow-right.svg" width="16" height="16" alt="" /></span>
        </a>
      </div>
    </div>
  </div>
</section>

<section class="section" id="about">
  <div class="wrap">
    <div class="about-card">
      <span class="eyebrow">Visual arts · Berlin &amp; Paris</span>
      <h2 class="about-h2">I am Marcus Chen, <em>a self-taught director.</em> I craft color grading, visual effects, and narrative design.</h2>
      <p class="scroll-story" id="scrollStory">Over the last seven years, we have collaborated with independent production houses across Berlin and Paris, shaping cinema, episodic stories, and experimental visual installations built on light, atmosphere, and restraint.</p>
    </div>
  </div>
</section>

<section class="section" id="features">
  <div class="wrap">
    <div class="feat-head">
      <h2>Studio-grade workflows for visionary creators.<br /><span class="dim">Built for pure vision. Powered by craft.</span></h2>
    </div>
    <div class="feat-grid">
      <article class="fcard fcard-video">
        <video data-autoplay-visible autoplay loop muted playsinline poster="assets/posters/prisma-studio-poster.webp" aria-label="Color grading and anamorphic lens table">
          <source src="assets/videos/prisma-studio.webm" type="video/webm" />
          <source src="assets/videos/prisma-studio.mp4" type="video/mp4" />
        </video>
        <div class="foverlay">
          <span class="eyebrow">01 · Cinema Reel</span>
          <h3>Your creative canvas.</h3>
        </div>
      </article>
      <article class="fcard">
        <span class="eyebrow">02 · Color Science</span>
        <div>
          <div class="metric">35mm</div>
          <h3>Filmic tone pipelines</h3>
          <p>Warm shadow roll-off, procedural grain textures, and HDR grading calibrated for theatrical and web delivery.</p>
        </div>
      </article>
      <article class="fcard">
        <span class="eyebrow">03 · Collective</span>
        <div>
          <picture>
            <source media="(max-width:640px)" srcset="assets/images/prisma-studio-mobile.webp" />
            <img src="assets/images/prisma-studio.webp" loading="lazy" alt="Anamorphic cinema lenses in dark studio" style="width:100%;height:180px;object-fit:cover;border-radius:14px;margin-bottom:16px;" />
          </picture>
          <h3>Residency labs</h3>
          <p>Seasonal mentorship cohorts pairing directors, cinematographers, and real-time look-dev artists.</p>
        </div>
      </article>
      <article class="fcard" id="inquiries">
        <span class="eyebrow">04 · Access</span>
        <div>
          <h3>Apply to the next cohort</h3>
          <p>Submit a reel or concept treatment. Selections reviewed monthly by the editorial board.</p>
          <div class="badge-row" style="margin-top:16px;">
            <span class="chip">Directing</span>
            <span class="chip">Color</span>
            <span class="chip">VFX</span>
          </div>
          <button type="button" id="applyBtn" class="cta-pill" style="margin-top:20px;border:none;cursor:pointer;">
            <span>Request dossier</span>
            <span class="cta-dot" aria-hidden="true">→</span>
          </button>
          <p id="applyMsg" style="margin-top:10px;font-size:12px;color:#DEDBC8;"></p>
        </div>
      </article>
    </div>
  </div>
</section>

<footer class="wrap footer">
  <span>Prisma Collective — Original Visual Asset Engine 1.0 Edition</span>
  <span>Self-contained local WebP, MP4 H.264 &amp; WebM media · Zero external hotlinks</span>
</footer>

<script>
(function(){
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const vids = document.querySelectorAll('video[data-autoplay-visible]');
  if (reduced) {
    vids.forEach(v => { v.removeAttribute('autoplay'); v.pause(); });
  } else if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver(entries => {
      entries.forEach(en => {
        if (en.isIntersecting) en.target.play().catch(() => {});
        else en.target.pause();
      });
    }, { threshold: 0.15 });
    vids.forEach(v => io.observe(v));
  }
  const story = document.getElementById('scrollStory');
  if (story && !reduced) {
    const words = story.textContent.trim().split(' ');
    story.innerHTML = words.map(w => '<span style="opacity:0.28">' + w + ' </span>').join('');
    const spans = story.querySelectorAll('span');
    const update = () => {
      const r = story.getBoundingClientRect();
      const prog = Math.min(1, Math.max(0, (window.innerHeight * 0.85 - r.top) / (window.innerHeight * 0.65)));
      spans.forEach((sp, i) => {
        const threshold = i / spans.length;
        sp.style.opacity = prog >= threshold ? '1' : '0.28';
      });
    };
    window.addEventListener('scroll', update, { passive: true });
    update();
  }
  const btn = document.getElementById('applyBtn');
  const msg = document.getElementById('applyMsg');
  if (btn && msg) {
    btn.addEventListener('click', () => {
      msg.textContent = 'Dossier request registered in local preview mode.';
    });
  }
})();
</script>
</body>
</html>
"""


def _kilnhouse_html() -> str:
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Halden. — Kilnhouse Hand-Thrown Stoneware Gallery</title>
<style>
:root{--bg:#0b0a09;--cream:#f3e6da;--muted:rgba(243,230,218,.68);--amber:#e0a149;--ash:#7d736c;--glass:rgba(30,22,17,.66);--border:rgba(243,230,218,.12);}
*{box-sizing:border-box;margin:0;padding:0;}
html,body{min-height:100%;background:var(--bg);color:var(--cream);font-family:Inter,system-ui,sans-serif;overflow-x:hidden;}
a,button{color:inherit;font:inherit;}
.stage{position:relative;min-height:100vh;display:flex;flex-direction:column;justify-content:space-between;overflow:hidden;}
.alcove-layer{position:absolute;inset:-24px;z-index:0;transition:transform .22s ease-out;}
.alcove-layer img{width:100%;height:100%;object-fit:cover;opacity:.58;filter:contrast(1.06) brightness(.78);}
.plaster-grain{position:absolute;inset:0;background:url('assets/textures/kilnhouse-plaster.webp') repeat;opacity:.18;mix-blend-mode:soft-light;pointer-events:none;z-index:1;}
.topbar{position:relative;z-index:10;display:flex;justify-content:space-between;align-items:flex-start;padding:24px 28px;gap:20px;}
.brand{font-family:Georgia,'Playfair Display',serif;font-size:clamp(3.2rem,8vw,6.8rem);line-height:.9;letter-spacing:-.04em;transform:scaleX(.78);transform-origin:left center;font-weight:400;}
.nav-glass{background:var(--glass);backdrop-filter:blur(18px);border:1px solid var(--border);border-radius:18px;padding:14px 16px;min-width:176px;}
.nav-glass .label{font-size:11px;text-transform:uppercase;letter-spacing:.14em;color:var(--muted);margin-bottom:10px;display:block;}
.nav-links{display:flex;flex-direction:column;gap:6px;font-family:Georgia,serif;font-size:20px;}
.nav-links button{background:none;border:none;text-align:left;cursor:pointer;padding:2px 0;opacity:.88;transition:opacity .2s;}
.nav-links button:hover,.nav-links button.active{opacity:1;color:var(--amber);}
.bag-row{margin-top:12px;padding-top:10px;border-top:1px solid var(--border);display:flex;justify-content:space-between;font-size:13px;color:var(--muted);}
.center-grid{position:relative;z-index:10;max-width:1320px;width:100%;margin:0 auto;padding:12px 28px 34px;display:grid;grid-template-columns:1.25fr .75fr;gap:28px;align-items:end;}
.showcase-frame{position:relative;border-radius:26px;overflow:hidden;border:1px solid var(--border);background:rgba(11,10,9,.82);}
.showcase-frame video{width:100%;height:420px;object-fit:cover;display:block;}
.showcase-caption{display:flex;justify-content:space-between;align-items:center;padding:14px 18px;background:rgba(11,10,9,.88);border-top:1px solid var(--border);font-size:12px;color:var(--muted);flex-wrap:wrap;gap:8px;}
.pdp-card{background:var(--glass);backdrop-filter:blur(18px);border:1px solid var(--border);border-radius:22px;padding:28px;display:flex;flex-direction:column;gap:18px;}
.pdp-title{font-family:Georgia,'Playfair Display',serif;font-size:clamp(2.2rem,4vw,3.4rem);line-height:1;font-weight:400;}
.pdp-copy{font-size:14px;line-height:1.65;color:var(--muted);}
.glaze-row{display:flex;gap:18px;align-items:center;}
.glaze-btn{background:transparent;border:1px solid var(--border);border-radius:999px;padding:7px 14px;display:inline-flex;align-items:center;gap:8px;cursor:pointer;font-size:13px;color:var(--muted);}
.glaze-btn[aria-pressed="true"]{border-color:var(--amber);color:var(--cream);background:rgba(224,161,73,.14);}
.dot{width:12px;height:12px;border-radius:50%;display:inline-block;}
.price-row{display:flex;justify-content:space-between;align-items:center;gap:12px;margin-top:4px;}
.price{font-family:Georgia,serif;font-size:38px;}
.cart-btn{background:#fbf3ea;color:#1a120d;border:none;border-radius:999px;padding:11px 22px;font-weight:600;font-size:13px;cursor:pointer;transition:transform .2s ease;}
.cart-btn:hover{transform:scale(1.03);}
.vessel-rail{position:relative;z-index:10;max-width:1320px;width:100%;margin:0 auto;padding:0 28px 34px;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;}
.vtile{background:rgba(22,16,12,.72);border:1px solid var(--border);border-radius:18px;padding:16px;text-align:left;cursor:pointer;transition:border-color .2s,transform .2s;}
.vtile:hover,.vtile.active{border-color:var(--amber);transform:translateY(-3px);}
.vtile h3{font-family:Georgia,serif;font-size:20px;font-weight:400;}
.vtile p{font-size:12px;color:var(--muted);margin-top:4px;}
.vtile .vprice{margin-top:10px;font-family:monospace;font-size:12px;color:var(--amber);}
@media (max-width:960px){.center-grid{grid-template-columns:1fr;}.vessel-rail{grid-template-columns:repeat(2,minmax(0,1fr));}.showcase-frame video{height:300px;}}
@media (max-width:580px){.topbar{flex-direction:column;}.vessel-rail{grid-template-columns:1fr;}.nav-glass{width:100%;}}
</style>
</head>
<body>
<div class="stage">
  <div class="alcove-layer" id="alcoveLayer">
    <picture>
      <source media="(max-width:640px)" srcset="assets/images/kilnhouse-alcove-mobile.webp" />
      <img src="assets/images/kilnhouse-alcove.webp" alt="Dark limewash plaster alcove with oak plinth" />
    </picture>
  </div>
  <div class="plaster-grain" aria-hidden="true"></div>

  <header class="topbar">
    <h1 class="brand">Halden.</h1>
    <nav class="nav-glass" aria-label="Gallery navigation">
      <span class="label">Kilnhouse Studio</span>
      <div class="nav-links" id="catNav">
        <button type="button" class="active" data-idx="0">Sora Vase</button>
        <button type="button" data-idx="1">Ora Jar</button>
        <button type="button" data-idx="2">Vela Urn</button>
        <button type="button" data-idx="3">Nami Bowl</button>
      </div>
      <div class="bag-row">
        <span>Bag</span>
        <strong id="bagCount">0 items</strong>
      </div>
    </nav>
  </header>

  <main class="center-grid">
    <div class="showcase-frame">
      <video data-autoplay-visible autoplay loop muted playsinline poster="assets/posters/kilnhouse-turntable-poster.webp" aria-label="Hand-thrown stoneware ceramic collection in warm studio rim light">
        <source src="assets/videos/kilnhouse-turntable.webm" type="video/webm" />
        <source src="assets/videos/kilnhouse-turntable.mp4" type="video/mp4" />
      </video>
      <div class="showcase-caption">
        <span>3D GLB Asset Ready · assets/models/halden-vessel-turntable.glb</span>
        <span id="glazeStatus">Glaze: Ember (Amber Rim Glow)</span>
      </div>
    </div>

    <section class="pdp-card" aria-live="polite">
      <span style="font-family:monospace;font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:var(--amber);">Hand-Thrown Stoneware</span>
      <h2 class="pdp-title" id="pdpTitle">Sora Vase</h2>
      <p class="pdp-copy" id="pdpCopy">Sora is thrown tall and slender from red terracotta, then burnished by hand until the clay holds a low sheen. Lit from inside, its narrow neck glows like a struck match.</p>
      <div class="glaze-row">
        <button type="button" class="glaze-btn" data-glaze="Ember" aria-pressed="true"><span class="dot" style="background:#e0a149;"></span>Ember</button>
        <button type="button" class="glaze-btn" data-glaze="Ash" aria-pressed="false"><span class="dot" style="background:#7d736c;"></span>Ash</button>
      </div>
      <div class="price-row">
        <span class="price" id="pdpPrice">&pound;180</span>
        <button type="button" class="cart-btn" id="addBagBtn">Add to cart</button>
      </div>
      <p id="cartFeedback" style="font-size:12px;color:var(--amber);min-height:18px;"></p>
    </section>
  </main>

  <section class="vessel-rail" aria-label="Stoneware vessels">
    <button type="button" class="vtile active" data-idx="0"><h3>Sora Vase</h3><p>Burnished terracotta bottle, warm amber neck</p><div class="vprice">&pound;180</div></button>
    <button type="button" class="vtile" data-idx="1"><h3>Ora Jar</h3><p>Iron-speckled moon jar, double-fired stoneware</p><div class="vprice">&pound;240</div></button>
    <button type="button" class="vtile" data-idx="2"><h3>Vela Urn</h3><p>Combed ribbed amphora, tenmoku glaze, two handles</p><div class="vprice">&pound;320</div></button>
    <button type="button" class="vtile" data-idx="3"><h3>Nami Bowl</h3><p>Pinched wavy-rim stoneware vessel, rust drips</p><div class="vprice">&pound;150</div></button>
  </section>
</div>

<script>
(function(){
  const items = [
    { name: 'Sora Vase', price: '£180', copy: 'Sora is thrown tall and slender from red terracotta, then burnished by hand until the clay holds a low sheen. Lit from inside, its narrow neck glows like a struck match.' },
    { name: 'Ora Jar', price: '£240', copy: 'Ora is thrown by hand from iron-flecked stoneware and fired twice until the glaze runs like weather on stone. Warm speckles wake softly under candlelight.' },
    { name: 'Vela Urn', price: '£320', copy: 'Vela is ribbed with a wooden comb while the clay is still soft, then dipped in a tenmoku glaze that pools dark in every groove. Two loop handles made to be carried.' },
    { name: 'Nami Bowl', price: '£150', copy: 'Nami is pinched from a single ball of clay, its rim left to wave the way the hand made it. A low stoneware bowl for fruit, keys, or a soft pool of lamplight.' }
  ];
  let active = 0, glaze = 'Ember', bag = 0;
  const titleEl = document.getElementById('pdpTitle');
  const copyEl = document.getElementById('pdpCopy');
  const priceEl = document.getElementById('pdpPrice');
  const bagEl = document.getElementById('bagCount');
  const feedbackEl = document.getElementById('cartFeedback');
  const glazeStatus = document.getElementById('glazeStatus');

  function selectVessel(idx) {
    active = idx;
    const it = items[idx];
    titleEl.textContent = it.name;
    copyEl.textContent = it.copy;
    priceEl.textContent = it.price;
    document.querySelectorAll('[data-idx]').forEach(el => el.classList.toggle('active', Number(el.dataset.idx) === idx));
  }
  document.querySelectorAll('[data-idx]').forEach(el => el.addEventListener('click', () => selectVessel(Number(el.dataset.idx))));

  document.querySelectorAll('.glaze-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      glaze = btn.dataset.glaze;
      document.querySelectorAll('.glaze-btn').forEach(b => b.setAttribute('aria-pressed', String(b === btn)));
      glazeStatus.textContent = 'Glaze: ' + glaze + (glaze === 'Ember' ? ' (Amber Rim Glow)' : ' (Matte Iron Ash)');
    });
  });

  document.getElementById('addBagBtn').addEventListener('click', () => {
    bag += 1;
    bagEl.textContent = bag + (bag === 1 ? ' item' : ' items');
    feedbackEl.textContent = items[active].name + ' (' + glaze + ') added to bag.';
  });

  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const alcove = document.getElementById('alcoveLayer');
  if (!reduced && alcove) {
    window.addEventListener('pointermove', e => {
      const dx = (e.clientX / window.innerWidth - 0.5) * -18;
      const dy = (e.clientY / window.innerHeight - 0.5) * -12;
      alcove.style.transform = 'translate3d(' + dx.toFixed(1) + 'px,' + dy.toFixed(1) + 'px,0) scale(1.03)';
    }, { passive: true });
  }
  if (reduced) {
    document.querySelectorAll('video').forEach(v => { v.removeAttribute('autoplay'); v.pause(); });
  }
})();
</script>
</body>
</html>
"""


def _saltline_html() -> str:
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Saltline Builders — Cliff House Architecture</title>
<style>
:root{--sand:#EDE3D8;--acc:#C07A58;--ink:#2A211B;--dark:#15120F;--lt:#F2EEE8;--grey:#7E7267;--border:rgba(242,238,232,.14);}
*{box-sizing:border-box;margin:0;padding:0;}
html{scroll-behavior:smooth;background:var(--dark);color:var(--lt);font-family:'Inter Tight',Inter,system-ui,sans-serif;}
body{overflow-x:hidden;line-height:1.55;}
a{color:inherit;text-decoration:none;}
.wrap{max-width:1240px;margin:0 auto;padding:0 24px;}
.pill-nav{position:fixed;top:18px;left:50%;transform:translateX(-50%);z-index:50;display:flex;align-items:center;gap:6px;background:rgba(30,25,21,.92);backdrop-filter:blur(14px);border:1px solid var(--border);border-radius:999px;padding:6px 6px 6px 16px;font-size:13px;white-space:nowrap;}
.pill-nav a{padding:7px 12px;opacity:.84;}
.pill-nav a:hover{opacity:1;}
.pill-cta{background:var(--lt);color:var(--ink)!important;border-radius:999px;font-weight:600;opacity:1!important;}
.hero{position:relative;min-height:94vh;background:var(--sand);color:var(--ink);display:flex;align-items:center;overflow:hidden;padding:110px 0 64px;}
.hero-media{position:absolute;inset:0;z-index:0;}
.hero-layer{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:72% 50%;transition:opacity .25s ease;}
.scrim{position:absolute;inset:0;z-index:1;background:linear-gradient(90deg,rgba(237,227,216,.94) 0%,rgba(237,227,216,.76) 36%,rgba(237,227,216,0) 64%);}
.hero-content{position:relative;z-index:2;max-width:560px;}
.hero-eyebrow{font-family:monospace;font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--acc);}
.hero h1{margin-top:14px;font-size:clamp(2.5rem,5.4vw,4.5rem);font-weight:400;line-height:1.05;letter-spacing:-.03em;}
.hero h1 .l1{color:#7F7368;display:block;font-weight:300;}
.hero h1 .l2{color:var(--ink);display:block;font-weight:500;}
.hero p{margin-top:20px;color:#5D5248;font-size:16px;max-width:440px;}
.morph-box{margin-top:28px;background:rgba(255,255,255,.72);backdrop-filter:blur(12px);border:1px solid rgba(42,33,27,.14);border-radius:16px;padding:14px 16px;max-width:420px;}
.morph-box label{display:flex;justify-content:space-between;font-size:12px;font-weight:600;color:var(--ink);margin-bottom:8px;}
.morph-box input[type=range]{width:100%;accent-color:var(--acc);}
.btn-dark{display:inline-flex;align-items:center;gap:8px;margin-top:22px;background:var(--ink);color:var(--sand);border-radius:999px;padding:12px 22px;font-size:13px;font-weight:600;}
.dark-sec{padding:88px 0;background:var(--dark);}
.stats{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px;margin-top:34px;}
.stat{border:1px solid var(--border);border-radius:18px;padding:24px;background:rgba(255,255,255,.02);}
.stat strong{font-size:36px;color:var(--acc);display:block;letter-spacing:-.03em;}
.stat span{font-size:13px;color:rgba(242,238,232,.72);}
.video-band{margin-top:44px;border-radius:24px;overflow:hidden;border:1px solid var(--border);background:#1c1815;}
.video-band video{width:100%;max-height:520px;object-fit:cover;display:block;}
.video-bar{display:flex;justify-content:space-between;padding:14px 20px;font-size:12px;color:rgba(242,238,232,.72);flex-wrap:wrap;gap:8px;}
.process-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;margin-top:32px;}
.stage-card{border:1px solid var(--border);border-radius:18px;padding:22px;background:#1b1714;}
.stage-num{color:var(--acc);font-family:monospace;font-size:12px;}
.stage-card h3{margin-top:10px;font-size:18px;font-weight:500;}
.stage-card p{margin-top:8px;font-size:13px;color:rgba(242,238,232,.68);}
.footer{border-top:1px solid var(--border);padding:36px 0;font-size:13px;color:rgba(242,238,232,.62);display:flex;justify-content:space-between;flex-wrap:wrap;gap:12px;}
@media (max-width:960px){.stats,.process-grid{grid-template-columns:repeat(2,minmax(0,1fr));}}
@media (max-width:640px){.pill-nav{font-size:11px;padding:4px 6px 4px 10px;}.pill-nav a{padding:6px 8px;}.scrim{background:linear-gradient(180deg,rgba(237,227,216,.92) 0%,rgba(237,227,216,.84) 55%,rgba(237,227,216,.4) 100%);}.stats,.process-grid{grid-template-columns:1fr;}}
</style>
</head>
<body>
<nav class="pill-nav" aria-label="Saltline navigation">
  <img src="assets/icons/saltline-wave.svg" width="24" height="14" alt="Saltline mark" style="margin-right:6px;" />
  <a href="#proof">Services</a>
  <a href="#film">Build Film</a>
  <a href="#process">Process</a>
  <a href="#quote" class="pill-cta">Get a quote</a>
</nav>

<section class="hero">
  <div class="hero-media">
    <picture>
      <source media="(max-width:640px)" srcset="assets/images/saltline-sketch-mobile.webp" />
      <img class="hero-layer" id="sketchImg" src="assets/images/saltline-sketch.webp" alt="Sepia architectural sketch of cantilevered cliff villa under construction" />
    </picture>
    <picture>
      <source media="(max-width:640px)" srcset="assets/images/saltline-finished-mobile.webp" />
      <img class="hero-layer" id="finishedImg" src="assets/images/saltline-finished.webp" style="opacity:0.55;" alt="Completed cantilevered concrete and limestone coastal cliff villa at dawn" />
    </picture>
  </div>
  <div class="scrim" aria-hidden="true"></div>
  <div class="wrap">
    <div class="hero-content">
      <span class="hero-eyebrow">Saltline Builders · Coastal Architecture</span>
      <h1><span class="l1">Walls of stone</span><span class="l2">and open sea — built to endure.</span></h1>
      <p>Custom residences anchored into coastal basalt cliffs. Drag the architectural progress scrubber below to move from structural sketch to illuminated completion.</p>
      <div class="morph-box">
        <label for="buildSlider"><span>Architectural Build Stage</span><span id="stagePct">55% Completed</span></label>
        <input id="buildSlider" type="range" min="0" max="100" value="55" />
      </div>
      <a class="btn-dark" href="#film">Watch cliff-house sequence &rarr;</a>
    </div>
  </div>
</section>

<section class="dark-sec" id="proof">
  <div class="wrap">
    <span class="hero-eyebrow">Engineered for coastal climates</span>
    <h2 style="margin-top:10px;font-size:clamp(1.8rem,3.4vw,2.9rem);font-weight:400;max-width:740px;">From cliffside geotechnical anchoring to hand-dressed limestone, one stage at a time.</h2>
    <div class="stats">
      <div class="stat"><strong>24</strong><span>Coastal cliff villas completed</span></div>
      <div class="stat"><strong>180 km/h</strong><span>Marine wind-load engineering</span></div>
      <div class="stat"><strong>100%</strong><span>Local stone &amp; marine-grade steel</span></div>
      <div class="stat"><strong>14 mo</strong><span>Average turnkey build timeline</span></div>
    </div>

    <div class="video-band" id="film">
      <video data-autoplay-visible autoplay loop muted playsinline poster="assets/posters/saltline-build-poster.webp" aria-label="Transition from coastal villa architectural sketch to finished twilight residence">
        <source src="assets/videos/saltline-build.webm" type="video/webm" />
        <source src="assets/videos/saltline-build.mp4" type="video/mp4" />
      </video>
      <div class="video-bar">
        <span>CLIFF HOUSE BUILD SEQUENCE · SKETCH TO ILLUMINATED COMPLETION</span>
        <span>MP4 H.264 + WebM · Local WebP Poster</span>
      </div>
    </div>
  </div>
</section>

<section class="dark-sec" id="process" style="padding-top:20px;">
  <div class="wrap">
    <span class="hero-eyebrow">Four-stage build process</span>
    <div class="process-grid">
      <article class="stage-card"><span class="stage-num">01 · SITE</span><h3>Cliff Survey &amp; Anchoring</h3><p>Core drilling, tidal mist analysis, and cantilevered structural footings keyed directly into bedrock.</p></article>
      <article class="stage-card"><span class="stage-num">02 · FRAME</span><h3>Board-Formed Concrete</h3><p>Architectural concrete slabs poured with warm sand aggregate to weather gracefully in salt air.</p></article>
      <article class="stage-card"><span class="stage-num">03 · ENVELOPE</span><h3>Limestone &amp; Glazing</h3><p>Acoustic triple-pane ocean walls framed in thermally broken bronze with hand-laid dry stone.</p></article>
      <article class="stage-card" id="quote"><span class="stage-num">04 · LIGHT</span><h3>Interior Warmth</h3><p>Recessed architectural warmth, natural oak joinery, and landscape restoration with native coastal flora.</p></article>
    </div>
  </div>
</section>

<footer class="wrap footer">
  <span>Saltline Builders — Cliff House Edition</span>
  <span>Original local assets · Visual Asset Engine 1.0</span>
</footer>

<script>
(function(){
  const slider = document.getElementById('buildSlider');
  const finished = document.getElementById('finishedImg');
  const pct = document.getElementById('stagePct');
  if (slider && finished && pct) {
    slider.addEventListener('input', () => {
      const v = Number(slider.value);
      finished.style.opacity = String((v / 100).toFixed(2));
      pct.textContent = v === 0 ? 'Architectural Sketch' : v === 100 ? 'Finished Villa' : v + '% Completed';
    });
  }
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const vids = document.querySelectorAll('video[data-autoplay-visible]');
  if (reduced) {
    vids.forEach(v => { v.removeAttribute('autoplay'); v.pause(); });
  } else if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver(entries => {
      entries.forEach(en => en.isIntersecting ? en.target.play().catch(() => {}) : en.target.pause());
    }, { threshold: 0.15 });
    vids.forEach(v => io.observe(v));
  }
})();
</script>
</body>
</html>
"""


def _facet_html() -> str:
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>Facet — Real-Time Smoked Glass 3D Material Studio</title>
<style>
:root{--bg:#050507;--slab:#131318;--text:#ededf2;--muted:rgba(237,237,242,.58);--lav:#b9abff;--green:#36d67e;--border:rgba(255,255,255,.12);}
*{box-sizing:border-box;margin:0;padding:0;}
html,body{min-height:100%;background:var(--bg);color:var(--text);font-family:Inter,system-ui,sans-serif;overflow-x:hidden;}
.stage{position:relative;min-height:100vh;padding:28px;display:flex;flex-direction:column;justify-content:space-between;overflow:hidden;}
.fallback-bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.34;z-index:0;pointer-events:none;}
#glCanvas{position:absolute;inset:0;width:100%;height:100%;z-index:1;display:block;}
.nav-slab{position:relative;z-index:10;max-width:1200px;width:100%;margin:0 auto;display:flex;justify-content:space-between;align-items:center;padding:14px 22px;border-radius:18px;background:rgba(19,19,24,.72);backdrop-filter:blur(16px);border:1px solid var(--border);transition:transform .6s cubic-bezier(.2,.8,.2,1),opacity .45s ease;}
.nav-slab.shattered{transform:translate3d(0,-140px,0) rotateX(22deg);opacity:0;pointer-events:none;}
.brand{display:inline-flex;align-items:center;gap:10px;font-weight:600;letter-spacing:-.02em;}
.nav-links{display:flex;gap:22px;font-size:13px;color:var(--muted);}
.nav-links a{color:inherit;text-decoration:none;}
.nav-links a:hover{color:#fff;}
.hero-slab{position:relative;z-index:10;max-width:1200px;width:100%;margin:24px auto;flex:1;min-height:520px;border-radius:24px;border:1px solid var(--border);background:rgba(15,15,20,.44);backdrop-filter:blur(10px);padding:48px;display:flex;flex-direction:column;justify-content:space-between;transition:transform .65s cubic-bezier(.2,.8,.2,1),opacity .45s ease;}
.hero-slab.shattered{transform:translate3d(-30px,180px,0) scale(.92);opacity:0;pointer-events:none;}
.eyebrow{font-family:monospace;font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:rgba(255,255,255,.45);}
.hero-slab h1{margin-top:16px;font-size:clamp(3rem,7.2vw,6.2rem);font-weight:500;line-height:.95;letter-spacing:-.045em;color:#e6e6ec;}
.sub{margin-top:18px;max-width:460px;font-size:16px;color:var(--muted);line-height:1.55;}
.actions{margin-top:28px;display:flex;align-items:center;gap:20px;flex-wrap:wrap;}
.open-pill{background:#f4f4f8;color:#050507;border:none;border-radius:8px;padding:12px 22px;font-weight:600;font-size:14px;cursor:pointer;transition:background .2s ease;}
.open-pill:hover{background:var(--green);}
.paper-btn{background:transparent;border:none;color:var(--text);font-size:14px;cursor:pointer;padding:8px 0;border-bottom:1px solid rgba(255,255,255,.28);}
.paper-btn:hover{color:var(--lav);border-color:var(--lav);}
.slab-foot{display:flex;justify-content:space-between;font-family:monospace;font-size:11px;color:rgba(255,255,255,.42);flex-wrap:wrap;gap:10px;}
.paper-view{position:fixed;inset:0;z-index:20;display:flex;align-items:center;justify-content:center;padding:32px;background:rgba(5,5,7,.88);backdrop-filter:blur(12px);opacity:0;pointer-events:none;transition:opacity .4s ease;}
.paper-view.open{opacity:1;pointer-events:auto;}
.paper-col{max-width:620px;width:100%;}
.paper-col h2{font-size:clamp(1.6rem,3vw,2.4rem);font-weight:600;letter-spacing:-.02em;margin-bottom:22px;}
.paper-col p{font-size:14px;line-height:1.72;color:var(--muted);margin-bottom:14px;}
.paper-col strong{color:#fff;}
.back-shard{background:rgba(23,23,27,.88);border:1px solid rgba(185,171,255,.35);color:#fff;padding:10px 18px;border-radius:12px;cursor:pointer;margin-bottom:24px;font-size:13px;}
.back-shard:hover{color:var(--lav);}
@media (max-width:640px){.stage{padding:14px;}.hero-slab{padding:24px;min-height:420px;}.nav-links{display:none;}}
</style>
</head>
<body>
<div class="stage">
  <img class="fallback-bg" src="assets/images/facet-smoked-glass.webp" alt="Smoked glass iridescent 3D shards studio backdrop" />
  <canvas id="glCanvas" aria-label="Interactive 3D smoked glass PBR shards WebGL scene"></canvas>

  <header class="nav-slab" id="navSlab">
    <span class="brand"><img src="assets/icons/facet-mark.svg" width="18" height="18" alt="" />Facet</span>
    <nav class="nav-links" aria-label="Facet navigation">
      <a href="#studio">Studio</a>
      <a href="#materials">Materials</a>
      <a href="#pricing">Pricing</a>
    </nav>
    <span style="font-family:monospace;font-size:11px;color:var(--lav);" id="rendererBadge">WebGL2 PBR · GLB Mesh</span>
  </header>

  <main class="hero-slab" id="heroSlab">
    <div>
      <span class="eyebrow">Real-Time Material Studio · glTF 2.0 PBR</span>
      <h1>Designed<br />in glass.</h1>
      <p class="sub">Author dispersion, transmission, and iridescent refraction in real time. Interactive beveled smoked-glass shards driven by a local binary GLB geometry buffer.</p>
      <div class="actions">
        <button type="button" class="open-pill" id="openStudioBtn">Open studio</button>
        <button type="button" class="paper-btn" id="readPaperBtn">Read paper &rarr;</button>
      </div>
      <p id="studioMsg" style="margin-top:14px;font-family:monospace;font-size:12px;color:var(--green);min-height:18px;"></p>
    </div>
    <div class="slab-foot">
      <span>&copy; Facet Lab · assets/models/facet-smoked-shards.glb</span>
      <span>KHR_materials_dispersion · Move pointer to tilt 3D shards</span>
    </div>
  </main>
</div>

<section class="paper-view" id="paperView" aria-hidden="true">
  <div class="paper-col">
    <button type="button" class="back-shard" id="backBtn">&larr; Back &amp; reassemble shards</button>
    <h2>Real-time glass, in five terms.</h2>
    <p><strong>Iridescence</strong> &mdash; Thin-film interference shifts grazing reflections between violet lavender and emerald green as each smoked shard tilts toward the light.</p>
    <p><strong>Index of refraction</strong> &mdash; Controls how sharply light bends across beveled boundaries, creating crisp hairline rims around every cut plane.</p>
    <p><strong>Dispersion</strong> &mdash; Separates spectral channels slightly at oblique angles so thick dark glass reads as physical optical crystal rather than flat alpha.</p>
    <p><strong>Transmission</strong> &mdash; Balances deep obsidian absorption with studio softbox highlights for legibility behind typography.</p>
    <p><strong>Roughness</strong> &mdash; Micro-surface scatter softens reflections while preserving clearcoat edge highlights across the 3D geometry.</p>
  </div>
</section>

<script src="assets/models/facet-smoked-shards.js"></script>
<script>
(function(){
  const canvas = document.getElementById('glCanvas');
  const badge = document.getElementById('rendererBadge');
  const navSlab = document.getElementById('navSlab');
  const heroSlab = document.getElementById('heroSlab');
  const paperView = document.getElementById('paperView');
  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  let pointerX = 0, pointerY = 0, shatter = 0, targetShatter = 0;

  document.getElementById('openStudioBtn').addEventListener('click', () => {
    document.getElementById('studioMsg').textContent = 'PBR Smoked Glass Shader active · 5 beveled shards loaded from local GLB.';
  });
  document.getElementById('readPaperBtn').addEventListener('click', () => {
    targetShatter = 1;
    navSlab.classList.add('shattered');
    heroSlab.classList.add('shattered');
    paperView.classList.add('open');
    paperView.setAttribute('aria-hidden', 'false');
  });
  document.getElementById('backBtn').addEventListener('click', () => {
    targetShatter = 0;
    paperView.classList.remove('open');
    paperView.setAttribute('aria-hidden', 'true');
    navSlab.classList.remove('shattered');
    heroSlab.classList.remove('shattered');
  });

  window.addEventListener('pointermove', e => {
    pointerX = (e.clientX / window.innerWidth) * 2 - 1;
    pointerY = (e.clientY / window.innerHeight) * 2 - 1;
  }, { passive: true });

  const mesh = window.__WS_GLB_MESH__;
  const gl = canvas ? (canvas.getContext('webgl2', { antialias: true, alpha: true }) || canvas.getContext('webgl', { antialias: true, alpha: true })) : null;
  if (!gl || !mesh || reduced) {
    if (badge) badge.textContent = reduced ? 'Reduced Motion · Static Fallback' : 'Static PBR Fallback';
    return;
  }

  const vsSrc = `
    attribute vec3 aPos;
    attribute vec3 aNorm;
    uniform float uTime;
    uniform vec2 uPtr;
    uniform float uShatter;
    uniform float uAspect;
    varying vec3 vNorm;
    varying vec3 vPos;
    void main() {
      vec3 p = aPos;
      p.z += sin(uTime * 0.9 + p.x * 2.2 + p.y * 1.6) * 0.035;
      p += normalize(aPos + vec3(0.01)) * uShatter * 1.85;
      float ry = uPtr.x * 0.28 + sin(uTime * 0.35) * 0.06;
      float rx = -uPtr.y * 0.22 + cos(uTime * 0.3) * 0.04;
      mat3 rotY = mat3(cos(ry),0.0,sin(ry), 0.0,1.0,0.0, -sin(ry),0.0,cos(ry));
      mat3 rotX = mat3(1.0,0.0,0.0, 0.0,cos(rx),-sin(rx), 0.0,sin(rx),cos(rx));
      vec3 wp = rotX * rotY * p;
      vNorm = normalize(rotX * rotY * aNorm);
      vPos = wp;
      float z = wp.z - 2.9;
      float f = 1.65;
      gl_Position = vec4((wp.x * f) / uAspect, wp.y * f, -z * 0.12, -z);
    }
  `;
  const fsSrc = `
    precision mediump float;
    varying vec3 vNorm;
    varying vec3 vPos;
    uniform vec2 uPtr;
    void main() {
      vec3 N = normalize(vNorm);
      vec3 V = normalize(vec3(0.0, 0.0, 3.0) - vPos);
      vec3 L = normalize(vec3(-0.65 + uPtr.x * 0.5, 0.85 - uPtr.y * 0.4, 1.2));
      vec3 H = normalize(L + V);
      float ndotl = max(dot(N, L), 0.0);
      float fresnel = pow(1.0 - max(dot(N, V), 0.0), 3.0);
      float spec = pow(max(dot(N, H), 0.0), 42.0);
      vec3 base = vec3(0.08, 0.08, 0.11);
      vec3 irid = mix(vec3(0.72, 0.67, 1.0), vec3(0.21, 0.84, 0.50), clamp(N.x * 0.5 + 0.5, 0.0, 1.0));
      vec3 col = base * (0.45 + 0.75 * ndotl) + irid * fresnel * 0.95 + vec3(0.92, 0.94, 1.0) * spec * 0.75;
      gl_FragColor = vec4(col, 0.92);
    }
  `;
  function compile(type, src) {
    const s = gl.createShader(type);
    gl.shaderSource(s, src);
    gl.compileShader(s);
    return s;
  }
  const prog = gl.createProgram();
  gl.attachShader(prog, compile(gl.VERTEX_SHADER, vsSrc));
  gl.attachShader(prog, compile(gl.FRAGMENT_SHADER, fsSrc));
  gl.linkProgram(prog);
  gl.useProgram(prog);

  const posBuf = gl.createBuffer();
  gl.bindBuffer(gl.ARRAY_BUFFER, posBuf);
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(mesh.positions), gl.STATIC_DRAW);
  const aPos = gl.getAttribLocation(prog, 'aPos');
  gl.enableVertexAttribArray(aPos);
  gl.vertexAttribPointer(aPos, 3, gl.FLOAT, false, 0, 0);

  const normBuf = gl.createBuffer();
  gl.bindBuffer(gl.ARRAY_BUFFER, normBuf);
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(mesh.normals), gl.STATIC_DRAW);
  const aNorm = gl.getAttribLocation(prog, 'aNorm');
  gl.enableVertexAttribArray(aNorm);
  gl.vertexAttribPointer(aNorm, 3, gl.FLOAT, false, 0, 0);

  const idxBuf = gl.createBuffer();
  gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, idxBuf);
  gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, new Uint16Array(mesh.indices), gl.STATIC_DRAW);

  const uTime = gl.getUniformLocation(prog, 'uTime');
  const uPtr = gl.getUniformLocation(prog, 'uPtr');
  const uShatter = gl.getUniformLocation(prog, 'uShatter');
  const uAspect = gl.getUniformLocation(prog, 'uAspect');

  gl.enable(gl.DEPTH_TEST);
  gl.enable(gl.BLEND);
  gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA);

  function resize() {
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = Math.max(1, Math.floor(canvas.clientWidth * dpr));
    canvas.height = Math.max(1, Math.floor(canvas.clientHeight * dpr));
    gl.viewport(0, 0, canvas.width, canvas.height);
  }
  resize();
  window.addEventListener('resize', resize);

  let sx = 0, sy = 0;
  function frame(ts) {
    sx += (pointerX - sx) * 0.08;
    sy += (pointerY - sy) * 0.08;
    shatter += (targetShatter - shatter) * 0.09;
    gl.clearColor(0, 0, 0, 0);
    gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
    gl.uniform1f(uTime, ts * 0.001);
    gl.uniform2f(uPtr, sx, sy);
    gl.uniform1f(uShatter, shatter);
    gl.uniform1f(uAspect, canvas.width / Math.max(1, canvas.height));
    gl.drawElements(gl.TRIANGLES, mesh.indices.length, gl.UNSIGNED_SHORT, 0);
    requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);
})();
</script>
</body>
</html>
"""


def _haven_html() -> str:
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>HAVEN — Spatial Smart-Home Dashboard</title>
<style>
:root{--grad:linear-gradient(135deg,#e3fbb0 0%,#8ef0d6 45%,#3cc4b4 100%);--m2:#7ee8d0;--m3:#3cc4b4;--glass:rgba(38,42,38,.48);--card:rgba(255,255,255,.10);--border:rgba(255,255,255,.22);--text:#ffffff;--muted:rgba(255,255,255,.72);}
*{box-sizing:border-box;margin:0;padding:0;}
html,body{min-height:100%;background:#181a16;color:var(--text);font-family:Inter,system-ui,sans-serif;overflow-x:hidden;}
.room-bg{position:fixed;inset:-24px;z-index:0;transition:transform .2s ease-out;}
.room-bg video,.room-bg img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;}
.dim-layer{position:fixed;inset:0;z-index:1;background:#161510;opacity:.14;transition:opacity .45s ease;pointer-events:none;}
.sun-glow{position:fixed;inset:0;z-index:1;background:radial-gradient(42% 52% at 18% 28%,rgba(255,236,190,.32),transparent 70%);pointer-events:none;transition:opacity .45s ease;}
.shell{position:relative;z-index:10;min-height:100vh;padding:24px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px;perspective:1600px;}
.glass{background:var(--glass);backdrop-filter:blur(26px) saturate(1.3);border:1px solid var(--border);box-shadow:inset 0 1px 0 rgba(255,255,255,.25);}
.tab-bar{display:flex;flex-wrap:wrap;gap:6px;padding:6px;border-radius:999px;}
.tab-btn{border:none;background:transparent;color:var(--text);padding:10px 18px;border-radius:999px;font-size:13px;font-weight:600;cursor:pointer;transition:background .25s,color .25s;}
.tab-btn.active{background:#fff;color:#1b1d19;}
.window{max-width:1120px;width:100%;border-radius:32px;padding:24px;display:grid;grid-template-columns:1.1fr .9fr .95fr;gap:16px;transition:transform .2s ease-out;}
.tile{background:var(--card);border:1px solid rgba(255,255,255,.15);border-radius:22px;padding:18px;display:flex;flex-direction:column;justify-content:space-between;gap:12px;}
.cam-tile{padding:0;overflow:hidden;position:relative;min-height:240px;}
.cam-tile img{width:100%;height:100%;object-fit:cover;display:block;min-height:240px;}
.cam-badge{position:absolute;top:12px;left:12px;background:rgba(0,0,0,.55);backdrop-filter:blur(8px);padding:5px 10px;border-radius:999px;font-size:11px;display:inline-flex;align-items:center;gap:6px;}
.live-dot{width:7px;height:7px;border-radius:50%;background:#36d67e;}
.dial-wrap{display:flex;flex-direction:column;align-items:center;gap:10px;}
.dial{width:146px;height:146px;border-radius:50%;background:conic-gradient(from 210deg,#e3fbb0 0deg,#3cc4b4 210deg,rgba(255,255,255,.14) 210deg);display:grid;place-items:center;padding:12px;}
.dial-inner{width:100%;height:100%;border-radius:50%;background:rgba(20,24,22,.82);display:flex;flex-direction:column;align-items:center;justify-content:center;}
.dial-val{font-size:36px;font-weight:700;letter-spacing:-.04em;}
.dial-ctrls{display:flex;gap:10px;}
.circle-btn{width:34px;height:34px;border-radius:50%;border:1px solid var(--border);background:rgba(255,255,255,.12);color:#fff;cursor:pointer;font-size:16px;}
.mint-card{background:var(--grad);color:#14201c;border:none;}
.mint-card .muted{color:rgba(20,32,28,.72);font-size:13px;}
.slider{width:100%;accent-color:#14201c;margin-top:8px;}
.music-row{display:flex;align-items:center;justify-content:space-between;gap:10px;}
.play-btn{width:38px;height:38px;border-radius:50%;border:none;background:#fff;color:#14201c;font-weight:700;cursor:pointer;}
.status-pill{align-self:flex-start;border-radius:999px;padding:6px 12px;font-size:12px;background:rgba(255,255,255,.14);}
@media (max-width:960px){.window{grid-template-columns:1fr 1fr;}}
@media (max-width:640px){.shell{padding:14px;}.window{grid-template-columns:1fr;border-radius:24px;padding:16px;}}
</style>
</head>
<body>
<div class="room-bg" id="roomBg">
  <video data-autoplay-visible autoplay loop muted playsinline poster="assets/posters/haven-living-room-poster.webp" aria-label="Sunlit Scandinavian living room ambient video">
    <source src="assets/videos/haven-living-room.webm" type="video/webm" />
    <source src="assets/videos/haven-living-room.mp4" type="video/mp4" />
  </video>
</div>
<div class="sun-glow" id="sunGlow" aria-hidden="true"></div>
<div class="dim-layer" id="dimLayer" aria-hidden="true"></div>

<div class="shell">
  <nav class="glass tab-bar" aria-label="Rooms">
    <button type="button" class="tab-btn active" data-room="living">Living room</button>
    <button type="button" class="tab-btn" data-room="kitchen">Kitchen</button>
    <button type="button" class="tab-btn" data-room="bedroom">Bedroom</button>
  </nav>

  <main class="glass window" id="spatialWindow">
    <article class="tile cam-tile">
      <img id="camImg" src="assets/images/haven-living-room.webp" alt="Live camera feed of selected room" />
      <span class="cam-badge"><span class="live-dot"></span><span id="camLabel">Living room · Live</span></span>
    </article>

    <article class="tile">
      <div style="display:flex;justify-content:space-between;align-items:center;">
        <strong id="dialName">Thermostat</strong>
        <span class="status-pill" id="scenePill">Morning</span>
      </div>
      <div class="dial-wrap">
        <div class="dial">
          <div class="dial-inner">
            <span class="dial-val" id="tempVal">22&deg;</span>
            <span style="font-size:11px;color:var(--muted);">Target</span>
          </div>
        </div>
        <div class="dial-ctrls">
          <button type="button" class="circle-btn" id="tempDown" aria-label="Decrease temperature">&minus;</button>
          <button type="button" class="circle-btn" id="tempUp" aria-label="Increase temperature">+</button>
        </div>
      </div>
    </article>

    <div style="display:flex;flex-direction:column;gap:16px;">
      <article class="tile mint-card">
        <div style="display:flex;justify-content:space-between;align-items:center;">
          <strong id="lightTitle">Ceiling lights</strong>
          <strong id="brightVal">82%</strong>
        </div>
        <p class="muted">Slide to dim the ambient living room lighting behind the glass.</p>
        <input class="slider" id="brightSlider" type="range" min="15" max="100" value="82" aria-label="Room brightness" />
      </article>

      <article class="tile">
        <span style="font-size:11px;text-transform:uppercase;letter-spacing:.12em;color:var(--muted);" id="deviceKind">Robot vacuum</span>
        <strong id="deviceStatus">Docked · 94% charged</strong>
        <div class="music-row" style="margin-top:8px;padding-top:10px;border-top:1px solid rgba(255,255,255,.14);">
          <div>
            <div style="font-size:13px;font-weight:600;" id="trackName">Slow Bloom</div>
            <div style="font-size:11px;color:var(--muted);">Nami · Ambient Morning</div>
          </div>
          <button type="button" class="play-btn" id="playBtn" aria-label="Toggle music">&#9654;</button>
        </div>
      </article>
    </div>
  </main>
</div>

<script>
(function(){
  const rooms = {
    living: { label: 'Living room · Live', img: 'assets/images/haven-living-room.webp', dial: 'Thermostat', temp: 22, scene: 'Morning', light: 'Ceiling lights', devKind: 'Robot vacuum', devStatus: 'Docked · 94% charged' },
    kitchen: { label: 'Kitchen · Live', img: 'assets/images/haven-kitchen.webp', dial: 'Zone Climate', temp: 20, scene: 'Breakfast', light: 'Pendant lights', devKind: 'Dishwasher', devStatus: 'Eco cycle · 32 min left' },
    bedroom: { label: 'Bedroom · Live', img: 'assets/images/haven-bedroom.webp', dial: 'Thermostat', temp: 19, scene: 'Wind down', light: 'Bedside lamps', devKind: 'Air purifier', devStatus: 'Quiet · 12 AQI' }
  };
  let currentTemp = 22, playing = false;
  const camImg = document.getElementById('camImg');
  const camLabel = document.getElementById('camLabel');
  const dialName = document.getElementById('dialName');
  const tempVal = document.getElementById('tempVal');
  const scenePill = document.getElementById('scenePill');
  const lightTitle = document.getElementById('lightTitle');
  const devKind = document.getElementById('deviceKind');
  const devStatus = document.getElementById('deviceStatus');

  document.querySelectorAll('.tab-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      const r = rooms[btn.dataset.room];
      if (!r) return;
      document.querySelectorAll('.tab-btn').forEach(b => b.classList.toggle('active', b === btn));
      camImg.src = r.img;
      camLabel.textContent = r.label;
      dialName.textContent = r.dial;
      currentTemp = r.temp;
      tempVal.textContent = currentTemp + '°';
      scenePill.textContent = r.scene;
      lightTitle.textContent = r.light;
      devKind.textContent = r.devKind;
      devStatus.textContent = r.devStatus;
    });
  });

  document.getElementById('tempDown').addEventListener('click', () => {
    currentTemp = Math.max(16, currentTemp - 1);
    tempVal.textContent = currentTemp + '°';
  });
  document.getElementById('tempUp').addEventListener('click', () => {
    currentTemp = Math.min(30, currentTemp + 1);
    tempVal.textContent = currentTemp + '°';
  });

  const slider = document.getElementById('brightSlider');
  const dim = document.getElementById('dimLayer');
  const glow = document.getElementById('sunGlow');
  const bVal = document.getElementById('brightVal');
  function applyBrightness(v) {
    bVal.textContent = v + '%';
    dim.style.opacity = String(((100 - v) / 100 * 0.62).toFixed(2));
    glow.style.opacity = String((v / 100).toFixed(2));
  }
  slider.addEventListener('input', () => applyBrightness(Number(slider.value)));
  applyBrightness(Number(slider.value));

  const playBtn = document.getElementById('playBtn');
  playBtn.addEventListener('click', () => {
    playing = !playing;
    playBtn.innerHTML = playing ? '&#10074;&#10074;' : '&#9654;';
  });

  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const win = document.getElementById('spatialWindow');
  const bg = document.getElementById('roomBg');
  if (!reduced) {
    window.addEventListener('pointermove', e => {
      const sx = (e.clientX / window.innerWidth - 0.5) * 2;
      const sy = (e.clientY / window.innerHeight - 0.5) * 2;
      win.style.transform = 'rotateY(' + (sx * 2.8).toFixed(2) + 'deg) rotateX(' + (-sy * 2.2).toFixed(2) + 'deg)';
      bg.style.transform = 'translate3d(' + (sx * 14).toFixed(1) + 'px,' + (sy * 10).toFixed(1) + 'px,0) scale(1.04)';
    }, { passive: true });
  } else {
    document.querySelectorAll('video').forEach(v => { v.removeAttribute('autoplay'); v.pause(); });
  }
})();
</script>
</body>
</html>
"""


def run_batch_one() -> Dict[str, Any]:
    """Ejecuta análisis de 388 prompts y mejora visual completa de los 5 recursos representativos."""
    init_db()
    hw_start = probe_hardware()
    analysis = analyze_all_prompts()

    targets = [
        {"slug": "prod-prisma", "prompt_id": "01-sites__54-prisma-prisma-landing", "archetype": "cinematic_hero"},
        {"slug": "prod-kilnhouse", "prompt_id": "01-sites__25-kilnhouse-ceramics-shop", "archetype": "ecommerce"},
        {"slug": "prod-saltline", "prompt_id": "01-sites__15-saltline-cliff-house-build", "archetype": "real_estate"},
        {"slug": "prod-facet", "prompt_id": "01-sites__29-facet-facet-glass-hero", "archetype": "webgl_3d"},
        {"slug": "prod-haven", "prompt_id": "02-dashboards-apps__04-haven-smart-home", "archetype": "dashboard_app"},
    ]

    results: List[Dict[str, Any]] = []
    conn = get_conn()

    for item in targets:
        slug = validate_slug(item["slug"])
        prompt_id = item["prompt_id"]
        t0 = time.perf_counter()

        # 1. Preserve previous HTML in project_versions + capture true BEFORE screenshot
        idx_path = project_file(slug, "index.html")
        ensure_project_asset_tree(slug)
        before_png = safe_join(THUMBNAILS_DIR, f"{slug}-before.png")
        before_webp = project_file(slug, "assets", "posters", "before-snapshot.webp")

        v1_row = conn.execute(
            "SELECT html_content FROM project_versions WHERE project_slug = ? AND version = 1",
            (slug,),
        ).fetchone()
        if not v1_row:
            with open(idx_path, encoding="utf-8") as handle:
                before_html = handle.read()
            ensure_initial_version(slug, before_html, engine_used="pre_visual_engine_v1")
            v1_html = before_html
        else:
            v1_html = v1_row["html_content"]

        if not os.path.isfile(before_webp) or os.path.getsize(before_webp) < 1000:
            # Render true v1 HTML briefly to capture authentic BEFORE screenshot
            with open(idx_path, "w", encoding="utf-8") as handle:
                handle.write(v1_html)
            before_val = capture_preview_snapshot(slug, before_png)
            if os.path.isfile(before_png) and os.path.getsize(before_png) > 0:
                from PIL import Image
                with Image.open(before_png) as bim:
                    bim.convert("RGB").save(before_webp, format="WEBP", quality=82, method=6)
        else:
            before_val = {"ok": True, "reused_existing_before": True}

        spec_row = conn.execute("SELECT spec_json FROM visual_specs WHERE prompt_id = ?", (prompt_id,)).fetchone()
        spec = json.loads(spec_row["spec_json"]) if spec_row else {"name": slug, "category": item["archetype"]}

        created_assets: List[Dict[str, Any]] = []

        if slug == "prod-prisma":
            img_hero = optimize_image_to_webp(os.path.join(SOURCE_ASSETS_DIR, "prisma-hero-cliff.jpg"), slug, "images", "prisma-hero-cliff", make_mobile=True)
            img_studio = optimize_image_to_webp(os.path.join(SOURCE_ASSETS_DIR, "prisma-studio-card.jpg"), slug, "images", "prisma-studio", make_mobile=True)
            vid_hero = generate_cinematic_video(os.path.join(SOURCE_ASSETS_DIR, "prisma-hero-cliff.jpg"), slug, "prisma-hero-cliff", mode="dolly_in", duration_sec=6, also_webm=True)
            vid_studio = generate_cinematic_video(os.path.join(SOURCE_ASSETS_DIR, "prisma-studio-card.jpg"), slug, "prisma-studio", mode="spotlight_sweep", duration_sec=5, also_webm=True)
            tex = generate_procedural_texture(slug, "prisma-grain", style="film_grain")
            icon = write_safe_svg_icon(slug, "arrow-right.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="#DEDBC8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="M13 6l6 6-6 6"/></svg>')

            created_assets.extend([
                register_visual_asset(asset_id=f"{slug}-hero-img", source_prompt_id=prompt_id, project_slug=slug, asset_type="background", generation_prompt="Solo filmmaker with laptop on basalt cliff above sunlit golden clouds", engine_used="ai_image_gen+pillow_webp", model_used="session_image_gen_v1", resolution=img_hero["resolution"], duration_sec=0, size_bytes=img_hero["size_bytes"], fmt="WEBP", local_path=img_hero["local_path"], hardware_metrics={"duration_ms": img_hero["duration_ms"]}),
                register_visual_asset(asset_id=f"{slug}-hero-img-mob", source_prompt_id=prompt_id, project_slug=slug, asset_type="image", generation_prompt="Mobile 4:5 crop of cliffside filmmaker hero", engine_used="pillow_webp", model_used="webp_method6", resolution=img_hero["mobile"]["resolution"], duration_sec=0, size_bytes=img_hero["mobile"]["size_bytes"], fmt="WEBP", local_path=img_hero["mobile"]["local_path"]),
                register_visual_asset(asset_id=f"{slug}-studio-img", source_prompt_id=prompt_id, project_slug=slug, asset_type="image", generation_prompt="Dark color grading studio with anamorphic cinema lenses and glass prism", engine_used="ai_image_gen+pillow_webp", model_used="session_image_gen_v1", resolution=img_studio["resolution"], duration_sec=0, size_bytes=img_studio["size_bytes"], fmt="WEBP", local_path=img_studio["local_path"]),
                register_visual_asset(asset_id=f"{slug}-hero-video", source_prompt_id=prompt_id, project_slug=slug, asset_type="video", generation_prompt="Slow cinematic dolly-in over golden cliff clouds hero loop", engine_used="ffmpeg_8.1_libx264_vp9", model_used="ken_burns_dolly_v1", resolution=vid_hero["resolution"], duration_sec=vid_hero["duration_sec"], size_bytes=vid_hero["size_bytes"], fmt="MP4", local_path=vid_hero["local_path"], hardware_metrics={"duration_ms": vid_hero["duration_ms"]}),
                register_visual_asset(asset_id=f"{slug}-hero-poster", source_prompt_id=prompt_id, project_slug=slug, asset_type="poster", generation_prompt="Local WebP poster for Prisma hero video", engine_used="pillow_webp", model_used="webp_method6", resolution=vid_hero["poster"]["resolution"], duration_sec=0, size_bytes=vid_hero["poster"]["size_bytes"], fmt="WEBP", local_path=vid_hero["poster"]["local_path"]),
                register_visual_asset(asset_id=f"{slug}-studio-video", source_prompt_id=prompt_id, project_slug=slug, asset_type="video", generation_prompt="Cinema lenses spotlight sweep feature card loop", engine_used="ffmpeg_8.1_libx264_vp9", model_used="spotlight_sweep_v1", resolution=vid_studio["resolution"], duration_sec=vid_studio["duration_sec"], size_bytes=vid_studio["size_bytes"], fmt="MP4", local_path=vid_studio["local_path"], hardware_metrics={"duration_ms": vid_studio["duration_ms"]}),
                register_visual_asset(asset_id=f"{slug}-grain-tex", source_prompt_id=prompt_id, project_slug=slug, asset_type="texture", generation_prompt="Tileable 35mm analog film grain overlay texture", engine_used="python_numpy_pillow", model_used="procedural_grain_v1", resolution=tex["resolution"], duration_sec=0, size_bytes=tex["size_bytes"], fmt="WEBP", local_path=tex["local_path"]),
                register_visual_asset(asset_id=f"{slug}-arrow-icon", source_prompt_id=prompt_id, project_slug=slug, asset_type="icon", generation_prompt="Minimal right arrow vector icon", engine_used="svg_sanitizer", model_used="vector_v1", resolution="vector", duration_sec=0, size_bytes=icon["size_bytes"], fmt="SVG", local_path=icon["local_path"]),
            ])
            new_html = _prisma_html()

        elif slug == "prod-kilnhouse":
            img_alc = optimize_image_to_webp(os.path.join(SOURCE_ASSETS_DIR, "kilnhouse-alcove.jpg"), slug, "images", "kilnhouse-alcove", make_mobile=True)
            img_ves = optimize_image_to_webp(os.path.join(SOURCE_ASSETS_DIR, "kilnhouse-vessels.jpg"), slug, "images", "kilnhouse-vessels", make_mobile=True)
            vid_turn = generate_cinematic_video(os.path.join(SOURCE_ASSETS_DIR, "kilnhouse-vessels.jpg"), slug, "kilnhouse-turntable", mode="spotlight_sweep", duration_sec=6, also_webm=True)
            tex = generate_procedural_texture(slug, "kilnhouse-plaster", style="plaster")
            glb_abs = project_file(slug, "assets", "models", "halden-vessel-turntable.glb")
            glb_info = export_glb(build_lathe_vessel_mesh(), glb_abs, js_bridge_path=project_file(slug, "assets", "models", "halden-vessel-turntable.js"))

            created_assets.extend([
                register_visual_asset(asset_id=f"{slug}-alcove-img", source_prompt_id=prompt_id, project_slug=slug, asset_type="background", generation_prompt="Dark charcoal limewash plaster alcove with oak plinth and stone bench", engine_used="ai_image_gen+pillow_webp", model_used="session_image_gen_v1", resolution=img_alc["resolution"], duration_sec=0, size_bytes=img_alc["size_bytes"], fmt="WEBP", local_path=img_alc["local_path"]),
                register_visual_asset(asset_id=f"{slug}-vessels-img", source_prompt_id=prompt_id, project_slug=slug, asset_type="product_photo", generation_prompt="Four hand-thrown stoneware vessels glowing amber on matte slate", engine_used="ai_image_gen+pillow_webp", model_used="session_image_gen_v1", resolution=img_ves["resolution"], duration_sec=0, size_bytes=img_ves["size_bytes"], fmt="WEBP", local_path=img_ves["local_path"]),
                register_visual_asset(asset_id=f"{slug}-turn-video", source_prompt_id=prompt_id, project_slug=slug, asset_type="video", generation_prompt="Warm spotlight sweep over stoneware vessels gallery showcase", engine_used="ffmpeg_8.1_libx264_vp9", model_used="spotlight_sweep_v1", resolution=vid_turn["resolution"], duration_sec=vid_turn["duration_sec"], size_bytes=vid_turn["size_bytes"], fmt="MP4", local_path=vid_turn["local_path"], hardware_metrics={"duration_ms": vid_turn["duration_ms"]}),
                register_visual_asset(asset_id=f"{slug}-turn-poster", source_prompt_id=prompt_id, project_slug=slug, asset_type="poster", generation_prompt="Local WebP poster for Kilnhouse showcase video", engine_used="pillow_webp", model_used="webp_method6", resolution=vid_turn["poster"]["resolution"], duration_sec=0, size_bytes=vid_turn["poster"]["size_bytes"], fmt="WEBP", local_path=vid_turn["poster"]["local_path"]),
                register_visual_asset(asset_id=f"{slug}-vessel-glb", source_prompt_id=prompt_id, project_slug=slug, asset_type="model_3d", generation_prompt="Lathe-turned terracotta stoneware amphora 3D PBR glTF 2.0 binary model", engine_used="python_numpy_gltf2", model_used="procedural_pbr_glb_v1", resolution=f"{glb_info['vertices']}v/{glb_info['triangles']}t", duration_sec=0, size_bytes=glb_info["bytes"], fmt="GLB", local_path="assets/models/halden-vessel-turntable.glb"),
                register_visual_asset(asset_id=f"{slug}-plaster-tex", source_prompt_id=prompt_id, project_slug=slug, asset_type="texture", generation_prompt="Dark mineral limewash plaster surface texture", engine_used="python_numpy_pillow", model_used="procedural_plaster_v1", resolution=tex["resolution"], duration_sec=0, size_bytes=tex["size_bytes"], fmt="WEBP", local_path=tex["local_path"]),
            ])
            new_html = _kilnhouse_html()

        elif slug == "prod-saltline":
            img_sk = optimize_image_to_webp(os.path.join(SOURCE_ASSETS_DIR, "saltline-villa-sketch.jpg"), slug, "images", "saltline-sketch", make_mobile=True)
            img_fin = optimize_image_to_webp(os.path.join(SOURCE_ASSETS_DIR, "saltline-villa-finished.jpg"), slug, "images", "saltline-finished", make_mobile=True)
            vid_build = generate_cinematic_video(
                os.path.join(SOURCE_ASSETS_DIR, "saltline-villa-sketch.jpg"),
                slug,
                "saltline-build",
                mode="morph_transition",
                second_image=os.path.join(SOURCE_ASSETS_DIR, "saltline-villa-finished.jpg"),
                duration_sec=7,
                also_webm=True,
            )
            tex = generate_procedural_texture(slug, "saltline-paper", style="paper_sand")
            icon = write_safe_svg_icon(slug, "saltline-wave.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 26 14" fill="none" stroke="#F2EEE8" stroke-width="1.6" stroke-linecap="round"><path d="M1 9c3-5 5-5 8 0s5 5 8 0 5-5 8 0"/></svg>')

            created_assets.extend([
                register_visual_asset(asset_id=f"{slug}-sketch-img", source_prompt_id=prompt_id, project_slug=slug, asset_type="illustration", generation_prompt="Sepia pencil and wash architectural sketch of coastal cliff villa in scaffolding", engine_used="ai_image_gen+pillow_webp", model_used="session_image_gen_v1", resolution=img_sk["resolution"], duration_sec=0, size_bytes=img_sk["size_bytes"], fmt="WEBP", local_path=img_sk["local_path"]),
                register_visual_asset(asset_id=f"{slug}-finished-img", source_prompt_id=prompt_id, project_slug=slug, asset_type="photography", generation_prompt="Photorealistic cantilevered concrete and limestone coastal cliff villa at dawn", engine_used="ai_image_gen+pillow_webp", model_used="session_image_gen_v1", resolution=img_fin["resolution"], duration_sec=0, size_bytes=img_fin["size_bytes"], fmt="WEBP", local_path=img_fin["local_path"]),
                register_visual_asset(asset_id=f"{slug}-build-video", source_prompt_id=prompt_id, project_slug=slug, asset_type="video", generation_prompt="Architectural cliff villa transition from sepia sketch to warm illuminated residence", engine_used="ffmpeg_8.1_libx264_vp9", model_used="xfade_morph_v1", resolution=vid_build["resolution"], duration_sec=vid_build["duration_sec"], size_bytes=vid_build["size_bytes"], fmt="MP4", local_path=vid_build["local_path"], hardware_metrics={"duration_ms": vid_build["duration_ms"]}),
                register_visual_asset(asset_id=f"{slug}-build-poster", source_prompt_id=prompt_id, project_slug=slug, asset_type="poster", generation_prompt="Local WebP poster for Saltline build video", engine_used="pillow_webp", model_used="webp_method6", resolution=vid_build["poster"]["resolution"], duration_sec=0, size_bytes=vid_build["poster"]["size_bytes"], fmt="WEBP", local_path=vid_build["poster"]["local_path"]),
                register_visual_asset(asset_id=f"{slug}-paper-tex", source_prompt_id=prompt_id, project_slug=slug, asset_type="texture", generation_prompt="Warm sandy architectural drafting paper grain", engine_used="python_numpy_pillow", model_used="procedural_paper_v1", resolution=tex["resolution"], duration_sec=0, size_bytes=tex["size_bytes"], fmt="WEBP", local_path=tex["local_path"]),
                register_visual_asset(asset_id=f"{slug}-wave-icon", source_prompt_id=prompt_id, project_slug=slug, asset_type="icon", generation_prompt="Saltline coastal wave emblem SVG", engine_used="svg_sanitizer", model_used="vector_v1", resolution="vector", duration_sec=0, size_bytes=icon["size_bytes"], fmt="SVG", local_path=icon["local_path"]),
            ])
            new_html = _saltline_html()

        elif slug == "prod-facet":
            img_glass = optimize_image_to_webp(os.path.join(SOURCE_ASSETS_DIR, "facet-smoked-glass.jpg"), slug, "images", "facet-smoked-glass", make_mobile=True)
            glb_abs = project_file(slug, "assets", "models", "facet-smoked-shards.glb")
            glb_info = export_glb(build_smoked_glass_shards_mesh(), glb_abs, js_bridge_path=project_file(slug, "assets", "models", "facet-smoked-shards.js"))
            icon = write_safe_svg_icon(slug, "facet-mark.svg", '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="#b9abff" stroke-width="1.8"><rect x="3" y="3" width="18" height="18" rx="4"/><path d="M3 14l11-11"/></svg>')

            created_assets.extend([
                register_visual_asset(asset_id=f"{slug}-shards-glb", source_prompt_id=prompt_id, project_slug=slug, asset_type="model_3d", generation_prompt="Five beveled smoked-glass extruded 3D shards PBR glTF 2.0 binary model", engine_used="python_numpy_gltf2", model_used="procedural_pbr_glb_v1", resolution=f"{glb_info['vertices']}v/{glb_info['triangles']}t", duration_sec=0, size_bytes=glb_info["bytes"], fmt="GLB", local_path="assets/models/facet-smoked-shards.glb"),
                register_visual_asset(asset_id=f"{slug}-glass-fallback", source_prompt_id=prompt_id, project_slug=slug, asset_type="background", generation_prompt="Photorealistic smoked charcoal glass shards with lavender iridescent rims (reduced-motion & low-GPU fallback)", engine_used="ai_image_gen+pillow_webp", model_used="session_image_gen_v1", resolution=img_glass["resolution"], duration_sec=0, size_bytes=img_glass["size_bytes"], fmt="WEBP", local_path=img_glass["local_path"]),
                register_visual_asset(asset_id=f"{slug}-mark-icon", source_prompt_id=prompt_id, project_slug=slug, asset_type="icon", generation_prompt="Facet prism geometric mark SVG", engine_used="svg_sanitizer", model_used="vector_v1", resolution="vector", duration_sec=0, size_bytes=icon["size_bytes"], fmt="SVG", local_path=icon["local_path"]),
            ])
            new_html = _facet_html()

        else:  # prod-haven
            img_liv = optimize_image_to_webp(os.path.join(SOURCE_ASSETS_DIR, "haven-living-room.jpg"), slug, "images", "haven-living-room", make_mobile=True)
            img_kit = optimize_image_to_webp(os.path.join(SOURCE_ASSETS_DIR, "haven-kitchen.jpg"), slug, "images", "haven-kitchen", make_mobile=False)
            img_bed = optimize_image_to_webp(os.path.join(SOURCE_ASSETS_DIR, "haven-bedroom.jpg"), slug, "images", "haven-bedroom", make_mobile=False)
            vid_room = generate_cinematic_video(os.path.join(SOURCE_ASSETS_DIR, "haven-living-room.jpg"), slug, "haven-living-room", mode="ambient_pan", duration_sec=6, also_webm=True)

            created_assets.extend([
                register_visual_asset(asset_id=f"{slug}-living-img", source_prompt_id=prompt_id, project_slug=slug, asset_type="background", generation_prompt="Sunlit modern Scandinavian living room with boucle sofa and oak flooring", engine_used="ai_image_gen+pillow_webp", model_used="session_image_gen_v1", resolution=img_liv["resolution"], duration_sec=0, size_bytes=img_liv["size_bytes"], fmt="WEBP", local_path=img_liv["local_path"]),
                register_visual_asset(asset_id=f"{slug}-kitchen-img", source_prompt_id=prompt_id, project_slug=slug, asset_type="photography", generation_prompt="High-corner sunlit Scandinavian travertine and oak kitchen camera feed", engine_used="ai_image_gen+pillow_webp", model_used="session_image_gen_v1", resolution=img_kit["resolution"], duration_sec=0, size_bytes=img_kit["size_bytes"], fmt="WEBP", local_path=img_kit["local_path"]),
                register_visual_asset(asset_id=f"{slug}-bedroom-img", source_prompt_id=prompt_id, project_slug=slug, asset_type="photography", generation_prompt="High-corner serene Scandinavian natural linen bedroom camera feed", engine_used="ai_image_gen+pillow_webp", model_used="session_image_gen_v1", resolution=img_bed["resolution"], duration_sec=0, size_bytes=img_bed["size_bytes"], fmt="WEBP", local_path=img_bed["local_path"]),
                register_visual_asset(asset_id=f"{slug}-room-video", source_prompt_id=prompt_id, project_slug=slug, asset_type="video", generation_prompt="Ambient sunlit Scandinavian living room gentle camera glide loop", engine_used="ffmpeg_8.1_libx264_vp9", model_used="ambient_pan_v1", resolution=vid_room["resolution"], duration_sec=vid_room["duration_sec"], size_bytes=vid_room["size_bytes"], fmt="MP4", local_path=vid_room["local_path"], hardware_metrics={"duration_ms": vid_room["duration_ms"]}),
                register_visual_asset(asset_id=f"{slug}-room-poster", source_prompt_id=prompt_id, project_slug=slug, asset_type="poster", generation_prompt="Local WebP poster for Haven ambient living room video", engine_used="pillow_webp", model_used="webp_method6", resolution=vid_room["poster"]["resolution"], duration_sec=0, size_bytes=vid_room["poster"]["size_bytes"], fmt="WEBP", local_path=vid_room["poster"]["local_path"]),
            ])
            new_html = _haven_html()

        # Save new version preserving previous version cleanly
        ver = _save_new_version(slug, new_html, "Visual Asset Engine 1.0: integración de activos propios WebP/MP4/WebM/GLB", "visual_asset_engine_v1")

        # Validate AFTER in headless Chrome against isolated preview origin 127.0.0.1:8001
        after_png = safe_join(THUMBNAILS_DIR, f"{slug}.png")
        after_val = capture_preview_snapshot(slug, after_png)
        after_webp = project_file(slug, "assets", "posters", "after-snapshot.webp")
        if os.path.isfile(after_png):
            from PIL import Image
            with Image.open(after_png) as aim:
                aim.convert("RGB").save(after_webp, format="WEBP", quality=82, method=6)

        comparison = {
            "before_thumbnail": f"/thumbnails/{slug}-before.png",
            "after_thumbnail": f"/thumbnails/{slug}.png",
            "before_poster": "assets/posters/before-snapshot.webp",
            "after_poster": "assets/posters/after-snapshot.webp",
            "before_ok": bool(before_val.get("ok")),
            "after_ok": bool(after_val.get("ok")),
            "after_console_errors": after_val.get("console_errors", []),
            "after_page_errors": after_val.get("page_errors", []),
            "after_viewports": after_val.get("viewports", {}),
            "version_saved": ver["version"],
            "quality_status": "pending_human_review",
        }
        manifest = write_project_visual_manifests(slug, prompt_id, spec, comparison)

        # Update visual_specs status to technically_integrated (NOT visually_approved automatically!)
        conn.execute(
            "UPDATE visual_specs SET quality_status = 'technically_integrated', updated_at = ? WHERE prompt_id = ?",
            (manifest["generated_at"], prompt_id),
        )
        conn.execute(
            "UPDATE projects SET validation_json = ?, quality_status = 'pending_human_review' WHERE slug = ?",
            (json.dumps(after_val, ensure_ascii=False), slug),
        )
        conn.commit()

        results.append({
            "slug": slug,
            "prompt_id": prompt_id,
            "archetype": item["archetype"],
            "assets_count": len(created_assets),
            "total_asset_bytes": manifest["total_bytes"],
            "duration_ms": round((time.perf_counter() - t0) * 1000),
            "before_ok": comparison["before_ok"],
            "after_ok": comparison["after_ok"],
            "after_console_errors": comparison["after_console_errors"],
            "after_viewports": comparison["after_viewports"],
            "version": ver["version"],
            "quality_status": "technically_integrated (pending_human_review)",
        })

    conn.close()
    hw_end = probe_hardware()
    return {
        "hardware_before": hw_start,
        "hardware_after": hw_end,
        "analysis": analysis,
        "batch_one_results": results,
    }


if __name__ == "__main__":
    print(json.dumps(run_batch_one(), ensure_ascii=False, indent=2))
