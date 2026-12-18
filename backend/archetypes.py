import html as html_lib
from typing import Any, Dict, Tuple


def _esc(s: Any) -> str:
    return html_lib.escape(str(s or ""))


def choose_archetype(spec: Dict[str, Any]) -> str:
    rtype = spec.get("resource_type", "")
    cat = spec.get("category", "").lower()
    if rtype in ("Componente UI", "Hero section"):
        return "ui_component_showcase"
    if "e-commerce" in cat or "moda" in cat:
        return "ecommerce_lookbook"
    if "3d" in cat or "interactiva" in cat:
        return "interactive_3d_stage"
    if any(k in cat for k in ("saas", "ia ", "finanz", "fintech")):
        return "saas_bento_product"
    if any(k in cat for k in ("restaur", "gastronom", "viaj", "hospital", "salud")):
        return "hospitality_menu"
    if any(k in cat for k in ("portafol", "agenc", "inmob", "arquit")):
        return "portfolio_studio"
    return "saas_bento_product" if not spec.get("is_light") else "portfolio_studio"


def build_archetype_html(spec: Dict[str, Any]) -> Tuple[str, str]:
    """Build genuinely differentiated HTML/CSS/JS per archetype, returning (html, archetype_name)."""
    arch = choose_archetype(spec)
    name = _esc(spec["name"])
    cat = _esc(spec["category"])
    desc = _esc(spec["description"][:190])
    bg = spec["bg"]
    surface = spec.get("surface", "#0B0F1A")
    text_c = spec.get("text_color", "#F8FAFC")
    muted_c = spec.get("muted_color", "#94A3B8")
    accent = spec["accent"]
    is_light = spec.get("is_light", False)
    hfont = spec.get("heading_font", "'Inter Tight', Inter, system-ui, sans-serif")
    border_c = "rgba(15,23,42,0.12)" if is_light else "rgba(255,255,255,0.09)"
    btn_txt = "#FFFFFF" if is_light else "#05060A"
    headings = spec.get("headings") or ["Overview", "Craft", "Architecture", "Experience", "Details", "Contact"]
    feats = spec.get("features") or [spec["description"]]

    base_css = f""":root{{--bg:{bg};--surface:{surface};--accent:{accent};--text:{text_c};--muted:{muted_c};--border:{border_c};}}
*{{box-sizing:border-box;margin:0;padding:0;overflow-wrap:anywhere;}}
body{{font-family:Inter,system-ui,sans-serif;background:var(--bg);color:var(--text);overflow-x:hidden;line-height:1.55;}}
header{{position:sticky;top:0;z-index:20;backdrop-filter:blur(16px);background:{'rgba(255,255,255,0.88)' if is_light else 'rgba(5,6,10,0.84)'};border-bottom:1px solid var(--border);}}
.wrap{{max-width:1180px;margin:0 auto;padding:0 20px;}}
.nav{{display:flex;align-items:center;justify-content:space-between;min-height:66px;gap:12px;}}
.brand{{font-family:{hfont};font-weight:800;font-size:18px;letter-spacing:-0.02em;}}
.btn{{background:var(--accent);color:{btn_txt};border:none;padding:9px 16px;border-radius:10px;font-weight:700;font-size:12px;cursor:pointer;text-decoration:none;}}
.btn-ghost{{background:transparent;color:var(--text);border:1px solid var(--border);padding:8px 14px;border-radius:10px;font-size:12px;cursor:pointer;}}
.btn-ghost.active{{background:var(--accent);color:{btn_txt};border-color:transparent;font-weight:700;}}
.eyebrow{{font-family:monospace;font-size:11px;letter-spacing:0.14em;text-transform:uppercase;color:var(--accent);}}
h1{{font-family:{hfont};font-size:clamp(2rem,4.2vw,3.6rem);line-height:1.06;letter-spacing:-0.03em;}}
.lead{{color:var(--muted);font-size:15px;margin-top:12px;max-width:640px;}}
footer{{border-top:1px solid var(--border);padding:26px 20px;margin-top:48px;text-align:center;font-size:12px;color:var(--muted);}}"""

    if arch == "ecommerce_lookbook":
        items = "".join(
            f"""<article class="prod" data-col="{'new' if i < 3 else 'core'}">
            <div class="swatch" style="background:linear-gradient(135deg,{accent}{30 + i*10:02x},{surface});"><span>0{i+1}</span></div>
            <div class="pbody"><h3>{_esc(headings[i % len(headings)][:34])}</h3>
            <p>{_esc(feats[i % len(feats)][:95])}</p>
            <div class="pfoot"><strong>${120 + i*35}</strong><button type="button" class="btn add-bag">+ Add</button></div></div></article>"""
            for i in range(6)
        )
        html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"/><meta name="viewport" content="width=device-width,initial-scale=1.0"/><link rel="icon" href="data:,"/><title>{name} — Boutique</title><style>
{base_css}
.hero-ec{{padding:48px 0 28px;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:20px;}}
.filters{{display:flex;flex-wrap:wrap;gap:8px;}}
.grid-ec{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;padding:12px 0 40px;}}
.prod{{background:var(--surface);border:1px solid var(--border);border-radius:18px;overflow:hidden;display:flex;flex-direction:column;}}
.swatch{{height:160px;padding:14px;display:flex;align-items:flex-end;font-family:monospace;font-size:12px;color:var(--accent);}}
.pbody{{padding:18px;display:flex;flex-direction:column;gap:8px;flex:1;}}
.pbody h3{{font-family:{hfont};font-size:16px;}}
.pbody p{{font-size:12px;color:var(--muted);flex:1;}}
.pfoot{{display:flex;justify-content:space-between;align-items:center;padding-top:10px;border-top:1px solid var(--border);}}
@media(max-width:860px){{.grid-ec{{grid-template-columns:repeat(2,minmax(0,1fr));}}}}
@media(max-width:540px){{.grid-ec{{grid-template-columns:1fr;}}}}
</style></head><body>
<header><div class="wrap nav"><span class="brand">{name}</span><div class="filters"><button type="button" class="btn-ghost active" data-f="all">All</button><button type="button" class="btn-ghost" data-f="new">New Drop</button><button type="button" class="btn-ghost" data-f="core">Core</button></div><button type="button" class="btn" id="bagBtn">Bag (<span id="bagCnt">0</span>)</button></div></header>
<main class="wrap"><section class="hero-ec"><div><span class="eyebrow">{cat} · E-Commerce Lookbook</span><h1>{name}</h1><p class="lead">{desc}</p></div></section>
<section class="grid-ec">{items}</section></main>
<footer>{name} · Original E-Commerce Archetype · Zero external unlicensed media</footer>
<script>
let cnt=0;
document.querySelectorAll('.add-bag').forEach(b=>b.addEventListener('click',()=>{{cnt++;document.getElementById('bagCnt').textContent=cnt;b.textContent='Added ✓';setTimeout(()=>b.textContent='+ Add',900);}}));
document.querySelectorAll('[data-f]').forEach(b=>b.addEventListener('click',()=>{{document.querySelectorAll('[data-f]').forEach(x=>x.classList.remove('active'));b.classList.add('active');const f=b.dataset.f;document.querySelectorAll('.prod').forEach(p=>p.style.display=(f==='all'||p.dataset.col===f)?'':'none');}}));
</script></body></html>"""
        return html, arch

    if arch == "interactive_3d_stage":
        html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"/><meta name="viewport" content="width=device-width,initial-scale=1.0"/><link rel="icon" href="data:,"/><title>{name} — Interactive Stage</title><style>
{base_css}
.stage-grid{{display:grid;grid-template-columns:1.35fr 0.65fr;gap:20px;padding:36px 0;align-items:start;}}
.stage-box{{background:var(--surface);border:1px solid var(--border);border-radius:22px;padding:16px;}}
canvas{{width:100%;height:340px;display:block;border-radius:16px;background:#04060D;}}
.ctrl{{background:var(--surface);border:1px solid var(--border);border-radius:22px;padding:20px;display:flex;flex-direction:column;gap:14px;}}
.ctrl label{{font-size:12px;color:var(--muted);display:flex;justify-content:space-between;}}
input[type=range]{{width:100%;accent-color:var(--accent);}}
@media(max-width:860px){{.stage-grid{{grid-template-columns:1fr;}}}}
</style></head><body>
<header><div class="wrap nav"><span class="brand">{name}</span><span class="eyebrow">{cat} · Interactive Canvas</span></div></header>
<main class="wrap"><div style="padding-top:32px;"><span class="eyebrow">3D / MOTION LAB</span><h1>{name}</h1><p class="lead">{desc}</p></div>
<section class="stage-grid">
  <div class="stage-box"><canvas id="c" width="680" height="340"></canvas></div>
  <aside class="ctrl">
    <h2 style="font-family:{hfont};font-size:16px;">Interactive Controls</h2>
    <div><label>Velocity <span id="vVal">1.0x</span></label><input id="spd" type="range" min="1" max="5" step="0.5" value="2"/></div>
    <div><label>Node Density <span id="dVal">28</span></label><input id="den" type="range" min="12" max="48" value="28"/></div>
    <button type="button" class="btn" id="modeBtn">Switch Geometry</button>
  </aside>
</section></main>
<footer>{name} · Interactive Procedural Stage</footer>
<script>
const c=document.getElementById('c'),ctx=c.getContext('2d'),acc='{accent}';
let t=0,spd=2,den=28,wire=true;
document.getElementById('spd').oninput=e=>{{spd=+e.target.value;document.getElementById('vVal').textContent=spd.toFixed(1)+'x';}};
document.getElementById('den').oninput=e=>{{den=+e.target.value;document.getElementById('dVal').textContent=den;}};
document.getElementById('modeBtn').onclick=()=>{{wire=!wire;}};
function loop(){{t+=0.012*spd;ctx.fillStyle='#04060D';ctx.fillRect(0,0,c.width,c.height);const cx=c.width/2,cy=c.height/2;
for(let i=0;i<den;i++){{const a=t+i*(Math.PI*2/den);const r=60+Math.sin(t*1.5+i*0.5)*55;const x=cx+Math.cos(a)*r*1.8,y=cy+Math.sin(a)*r*0.9;
ctx.fillStyle=acc;ctx.globalAlpha=0.55;ctx.beginPath();ctx.arc(x,y,wire?3:6,0,Math.PI*2);ctx.fill();
if(wire&&i>0){{ctx.strokeStyle=acc;ctx.globalAlpha=0.18;ctx.beginPath();ctx.moveTo(cx,cy);ctx.lineTo(x,y);ctx.stroke();}}}}
ctx.globalAlpha=1;requestAnimationFrame(loop);}}loop();
</script></body></html>"""
        return html, arch

    if arch == "hospitality_menu":
        tabs_items = "".join(
            f"""<article class="mcard" data-tab="{'a' if i < 2 else ('b' if i < 4 else 'c')}">
            <span class="eyebrow">0{i+1}</span><h3>{_esc(headings[i % len(headings)][:36])}</h3>
            <p>{_esc(feats[i % len(feats)][:110])}</p></article>"""
            for i in range(6)
        )
        html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"/><meta name="viewport" content="width=device-width,initial-scale=1.0"/><link rel="icon" href="data:,"/><title>{name} — {cat}</title><style>
{base_css}
.hero-h{{padding:60px 0 36px;text-align:center;max-width:780px;margin:0 auto;}}
.tabs{{display:flex;justify-content:center;flex-wrap:wrap;gap:8px;margin-bottom:24px;}}
.mgrid{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;}}
.mcard{{background:var(--surface);border:1px solid var(--border);border-radius:18px;padding:22px;}}
.mcard h3{{font-family:{hfont};font-size:18px;margin-top:6px;}}
.mcard p{{font-size:13px;color:var(--muted);margin-top:8px;}}
.book{{margin-top:36px;background:var(--surface);border:1px solid var(--border);border-radius:20px;padding:24px;display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:space-between;}}
@media(max-width:680px){{.mgrid{{grid-template-columns:1fr;}}}}
</style></head><body>
<header><div class="wrap nav"><span class="brand">{name}</span><a class="btn" href="#reserve">Reserve</a></div></header>
<main class="wrap">
  <section class="hero-h"><span class="eyebrow">{cat} · Signature Experience</span><h1 style="margin-top:10px;">{name}</h1><p class="lead" style="margin:14px auto 0;">{desc}</p></section>
  <div class="tabs"><button type="button" class="btn-ghost active" data-t="all">All Offerings</button><button type="button" class="btn-ghost" data-t="a">Signature</button><button type="button" class="btn-ghost" data-t="b">Curated</button><button type="button" class="btn-ghost" data-t="c">Private</button></div>
  <section class="mgrid">{tabs_items}</section>
  <section id="reserve" class="book"><div><strong style="font-family:{hfont};font-size:18px;">Plan your experience with {name}</strong><p style="font-size:13px;color:var(--muted);">Instant confirmation in preview mode.</p></div><button type="button" class="btn" id="resBtn">Request Reservation</button></section>
</main>
<footer>{name} · Hospitality &amp; Experience Archetype</footer>
<script>
document.querySelectorAll('[data-t]').forEach(b=>b.addEventListener('click',()=>{{document.querySelectorAll('[data-t]').forEach(x=>x.classList.remove('active'));b.classList.add('active');const t=b.dataset.t;document.querySelectorAll('.mcard').forEach(c=>c.style.display=(t==='all'||c.dataset.tab===t)?'':'none');}}));
document.getElementById('resBtn').onclick=e=>{{e.target.textContent='Request Prepared ✓';}};
</script></body></html>"""
        return html, arch

    if arch == "portfolio_studio":
        cases = "".join(
            f"""<article class="case {'wide' if i in (0, 3) else ''}">
            <span class="eyebrow">Case 0{i+1}</span><h3>{_esc(headings[i % len(headings)][:40])}</h3>
            <p>{_esc(feats[i % len(feats)][:120])}</p></article>"""
            for i in range(4)
        )
        html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"/><meta name="viewport" content="width=device-width,initial-scale=1.0"/><link rel="icon" href="data:,"/><title>{name} — Studio</title><style>
{base_css}
.mast{{padding:64px 0 36px;border-bottom:1px solid var(--border);}}
.asym{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;padding:36px 0;}}
.case{{background:var(--surface);border:1px solid var(--border);border-radius:20px;padding:26px;min-height:190px;display:flex;flex-direction:column;justify-content:space-between;transition:0.25s;}}
.case.wide{{grid-column:span 2;background:radial-gradient(circle at 85% 20%,{accent}22,transparent 55%),var(--surface);}}
.case:hover{{border-color:var(--accent);transform:translateY(-3px);}}
.case h3{{font-family:{hfont};font-size:21px;margin-top:8px;}}
.case p{{font-size:13px;color:var(--muted);margin-top:10px;}}
@media(max-width:780px){{.asym{{grid-template-columns:1fr;}}.case.wide{{grid-column:span 1;}}}}
</style></head><body>
<header><div class="wrap nav"><span class="brand">{name}</span><span class="eyebrow">{cat}</span><a class="btn" href="#work">Selected Work</a></div></header>
<main class="wrap"><section class="mast"><span class="eyebrow">EDITORIAL STUDIO ARCHETYPE</span><h1 style="margin-top:10px;max-width:840px;">{name}</h1><p class="lead">{desc}</p></section>
<section id="work" class="asym">{cases}</section></main>
<footer>{name} · Editorial Portfolio &amp; Architecture Archetype</footer></body></html>"""
        return html, arch

    if arch == "ui_component_showcase":
        tiles = "".join(
            f"""<div class="tile" data-i="{i}"><span class="eyebrow">0{i+1}</span><h3>{_esc(headings[i % len(headings)][:36])}</h3><p>{_esc(feats[i % len(feats)][:95])}</p></div>"""
            for i in range(4)
        )
        html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"/><meta name="viewport" content="width=device-width,initial-scale=1.0"/><link rel="icon" href="data:,"/><title>{name} — UI Component</title><style>
{base_css}
.stage{{margin:32px 0;background:radial-gradient(circle at 85% 15%,{accent}24,transparent 55%),var(--surface);border:1px solid var(--border);border-radius:26px;padding:38px 28px;}}
.tgrid{{margin-top:24px;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;}}
.tile{{background:rgba(127,127,127,0.06);border:1px solid var(--border);border-radius:16px;padding:18px;cursor:pointer;transition:0.2s;}}
.tile.on,.tile:hover{{border-color:var(--accent);transform:translateY(-2px);}}
.tile h3{{font-family:{hfont};font-size:15px;margin-top:6px;}}
.tile p{{font-size:12px;color:var(--muted);margin-top:6px;}}
@media(max-width:860px){{.tgrid{{grid-template-columns:repeat(2,minmax(0,1fr));}}}}
@media(max-width:520px){{.tgrid{{grid-template-columns:1fr;}}}}
</style></head><body>
<header><div class="wrap nav"><span class="brand">{name}</span><button type="button" class="btn" id="swBtn">Variant: Glass</button></div></header>
<main class="wrap"><section class="stage"><span class="eyebrow">{_esc(spec['resource_type'])} · {cat}</span><h1 style="margin-top:10px;">{name}</h1><p class="lead">{desc}</p><div class="tgrid">{tiles}</div></section></main>
<footer>{name} · Reusable UI Component Showcase</footer>
<script>
const vs=['Glass','High Contrast','Minimal'];let vi=0;
document.getElementById('swBtn').onclick=e=>{{vi=(vi+1)%vs.length;e.target.textContent='Variant: '+vs[vi];}};
document.querySelectorAll('.tile').forEach(t=>t.onclick=()=>{{document.querySelectorAll('.tile').forEach(x=>x.classList.remove('on'));t.classList.add('on');}});
</script></body></html>"""
        return html, arch

    # Default: saas_bento_product (with live Monthly/Annual pricing toggle + asymmetric Bento)
    bento = "".join(
        f"""<article class="bcard {'span2' if i == 0 else ''}"><span class="eyebrow">0{i+1}</span><h3>{_esc(headings[i % len(headings)][:38])}</h3><p>{_esc(feats[i % len(feats)][:110])}</p></article>"""
        for i in range(5)
    )
    html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"/><meta name="viewport" content="width=device-width,initial-scale=1.0"/><link rel="icon" href="data:,"/><title>{name} — SaaS Platform</title><style>
{base_css}
.hero-s{{padding:54px 0 30px;display:grid;grid-template-columns:1.2fr 0.8fr;gap:24px;align-items:center;}}
.pcard{{background:var(--surface);border:1px solid var(--border);border-radius:20px;padding:24px;}}
.price{{font-family:{hfont};font-size:38px;font-weight:800;margin:10px 0;color:var(--accent);}}
.bento{{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;padding:24px 0 40px;}}
.bcard{{background:var(--surface);border:1px solid var(--border);border-radius:18px;padding:22px;}}
.bcard.span2{{grid-column:span 2;background:radial-gradient(circle at 80% 20%,{accent}22,transparent 55%),var(--surface);}}
.bcard h3{{font-family:{hfont};font-size:17px;margin-top:6px;}}
.bcard p{{font-size:13px;color:var(--muted);margin-top:8px;}}
@media(max-width:860px){{.hero-s{{grid-template-columns:1fr;}}.bento{{grid-template-columns:repeat(2,minmax(0,1fr));}}.bcard.span2{{grid-column:span 2;}}}}
@media(max-width:560px){{.bento{{grid-template-columns:1fr;}}.bcard.span2{{grid-column:span 1;}}}}
</style></head><body>
<header><div class="wrap nav"><span class="brand">{name}</span><div style="display:flex;gap:8px;"><button type="button" class="btn-ghost active" id="mBtn">Monthly</button><button type="button" class="btn-ghost" id="yBtn">Annual -20%</button></div></div></header>
<main class="wrap"><section class="hero-s"><div><span class="eyebrow">{cat} · SaaS Bento</span><h1 style="margin-top:10px;">{name}</h1><p class="lead">{desc}</p></div>
<div class="pcard"><span class="eyebrow">PRO TIER</span><div class="price" id="pVal">$49<span style="font-size:14px;color:var(--muted);">/mo</span></div><p style="font-size:13px;color:var(--muted);">Full interactive modules, API telemetry and SLA.</p><button type="button" class="btn" style="margin-top:14px;width:100%;" id="startBtn">Start Workspace</button></div></section>
<section class="bento">{bento}</section></main>
<footer>{name} · SaaS Bento Archetype · Zero external unlicensed media</footer>
<script>
document.getElementById('mBtn').onclick=e=>{{e.target.classList.add('active');document.getElementById('yBtn').classList.remove('active');document.getElementById('pVal').innerHTML='$49<span style="font-size:14px;color:var(--muted);">/mo</span>';}};
document.getElementById('yBtn').onclick=e=>{{e.target.classList.add('active');document.getElementById('mBtn').classList.remove('active');document.getElementById('pVal').innerHTML='$39<span style="font-size:14px;color:var(--muted);">/mo</span>';}};
document.getElementById('startBtn').onclick=e=>{{e.target.textContent='Workspace Ready ✓';}};
</script></body></html>"""
    return html, arch
