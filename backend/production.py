import datetime
import html as html_lib
import json
import os
import re
import subprocess
import time
import uuid
from typing import Any, Dict, List, Optional

import httpx

from db import BASE_DIR, PROMPTS_ROOT, THUMBNAILS_DIR, get_conn, init_db
from generator import register_generated_project, slugify
from pathsafe import PathRejected, safe_join, validate_slug

VALIDATOR_SCRIPT = os.path.join(BASE_DIR, "validator.mjs")
PUPPETEER_NODE_PATH = r"C:\Users\user\.gemini\antigravity\brain\ba602a16-084b-46cb-94d1-ed462e4dc4e6\scratch\qa\node_modules"
LOCAL_PREVIEW_BASE = os.environ.get("WEB_STUDIO_PREVIEW_ORIGIN", "http://127.0.0.1:8001")

QUEUE_PAUSED = False

VALID_STATES = ("pending", "queued", "generating", "compiling", "validating", "available", "error")


def _now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def _append_log(conn, job_id: str, message: str, status: Optional[str] = None) -> None:
    row = conn.execute("SELECT logs_json FROM generation_jobs WHERE id = ?", (job_id,)).fetchone()
    logs = json.loads(row["logs_json"]) if row else []
    logs.append({"ts": _now(), "msg": message})
    if status:
        conn.execute(
            "UPDATE generation_jobs SET status = ?, logs_json = ?, updated_at = ? WHERE id = ?",
            (status, json.dumps(logs, ensure_ascii=False), _now(), job_id),
        )
    else:
        conn.execute(
            "UPDATE generation_jobs SET logs_json = ?, updated_at = ? WHERE id = ?",
            (json.dumps(logs, ensure_ascii=False), _now(), job_id),
        )
    conn.commit()


def extract_full_prompt_spec(source_file: str, row: Dict[str, Any]) -> Dict[str, Any]:
    """Read the complete Markdown prompt file (read-only) and extract structured design & functional features."""
    raw_text = ""
    abs_path = ""
    try:
        parts = [part for part in source_file.replace("\\", "/").split("/") if part not in ("", ".")]
        abs_path = safe_join(PROMPTS_ROOT, *parts) if parts else ""
    except PathRejected:
        abs_path = ""
    if abs_path and os.path.isfile(abs_path):
        with open(abs_path, "r", encoding="utf-8", errors="ignore") as f:
            raw_text = f.read()

    body_idx = raw_text.find("## Copy Prompt")
    prompt_body = raw_text[body_idx + 14 :].strip() if body_idx != -1 else raw_text

    # Extract meaningful section headings or bullet titles from the full prompt
    headings = []
    for m in re.finditer(r"(?:^|\n)(?:#{1,4}\s+|(?:\d+\.|[-*])\s+\*\*)([A-Za-z0-9 &/\-–—:+]{3,60})", prompt_body):
        h = m.group(1).strip(" *:-#")
        if h and h.lower() not in {"copy prompt", "overview", "requirements", "rules", "notes"} and h not in headings:
            headings.append(h)
        if len(headings) >= 6:
            break

    # Extract concise feature phrases
    features = []
    for ln in prompt_body.splitlines():
        s = ln.strip(" -*#\t")
        if 22 <= len(s) <= 120 and not s.startswith(("http", "```", "|", "![")) and "cloudfront" not in s.lower():
            if len(features) < 6:
                features.append(s)

    colors = json.loads(row["colors_json"])
    styles = json.loads(row["style_json"])
    typo = json.loads(row["typography_json"])
    anims = json.loads(row["animations_json"])

    is_light = (
        ("Clean Light" in styles or "Editorial" in styles)
        and "Dark Luxury" not in styles
        and "Futuristic / AI" not in styles
        and any(c.upper().startswith(("#F", "#E", "#D")) for c in colors[:3])
    )
    if is_light:
        bg = next((c for c in colors if c.upper().startswith(("#F", "#E"))), "#F7F5F0")
        surface = "#FFFFFF"
        text_color = "#0F172A"
        muted_color = "#475569"
        accent = next((c for c in colors if not c.upper().startswith(("#F", "#E", "#FFF"))), "#0F766E")
    else:
        bg = next((c for c in colors if c.startswith(("#0", "#1"))), "#05060A")
        surface = "#0B0F1A"
        text_color = "#F8FAFC"
        muted_color = "#94A3B8"
        accent = next((c for c in colors if c != bg and c.upper() not in ("#FFFFFF", "#000000", "#05060A")), "#22D3EE")

    is_serif = any(t in ("Playfair Display", "Editorial Serif") for t in typo) or "Editorial" in styles
    heading_font = "Georgia, 'Playfair Display', serif" if is_serif else "'Inter Tight', Inter, system-ui, sans-serif"

    # Choose distinct procedural canvas animation & layout variant based on category/style
    cat_low = row["category"].lower()
    if "3d" in cat_low or "Three.js / WebGL" in json.loads(row["technologies_json"]):
        canvas_motion = "grid3d"
    elif "finanz" in cat_low or "dashboard" in row["resource_type"].lower():
        canvas_motion = "bars"
    elif "moda" in cat_low or "gastronom" in cat_low or is_serif:
        canvas_motion = "wave"
    elif "ia" in cat_low or "saas" in cat_low:
        canvas_motion = "particles"
    else:
        canvas_motion = "orbital"

    # Artistic / human review flagging (honest QA: flag prompts requiring bespoke 3D GLTF / video scrubbing)
    needs_human_review_reasons = []
    if "Three.js / WebGL" in json.loads(row["technologies_json"]):
        needs_human_review_reasons.append("Requiere escena WebGL/3D a medida para fidelidad artística total")
    if "Scroll-Scrubbing" in anims:
        needs_human_review_reasons.append("Especifica video scroll-scrubbing propietario (sustituido por Canvas procedural)")

    return {
        "name": row["name"],
        "category": row["category"],
        "resource_type": row["resource_type"],
        "description": row["description"],
        "prompt_chars": len(prompt_body),
        "technologies": json.loads(row["technologies_json"]),
        "visual_components": json.loads(row["visual_components_json"]),
        "typography": typo,
        "style": styles,
        "animations": anims,
        "bg": bg,
        "surface": surface,
        "text_color": text_color,
        "muted_color": muted_color,
        "accent": accent,
        "is_light": is_light,
        "heading_font": heading_font,
        "canvas_motion": canvas_motion,
        "needs_human_review_reasons": needs_human_review_reasons,
        "headings": headings or ["Overview", "Core Architecture", "Interactive Modules", "Analytics"],
        "features": features or [row["description"]],
    }


def _try_ollama_brief_enrichment(spec: Dict[str, Any], model: str = "gemma4:e2b") -> Optional[Dict[str, Any]]:
    """Optionally use local Ollama to generate original domain-specific KPIs/tagline (strict short timeout)."""
    prompt = (
        f"Return compact JSON only (no markdown fences) with keys 'tagline' (max 10 words) and "
        f"'kpis' (array of 4 objects with 'label' and 'value') for a {spec['resource_type']} named "
        f"'{spec['name']}' in category '{spec['category']}'. Description: {spec['description'][:200]}"
    )
    try:
        with httpx.Client(timeout=25.0) as client:
            r = client.post(
                "http://127.0.0.1:11434/api/generate",
                json={
                    "model": model,
                    "prompt": prompt,
                    "think": False,
                    "stream": False,
                    "options": {"temperature": 0.3, "num_predict": 220},
                },
            )
            if r.status_code == 200:
                txt = r.json().get("response", "").strip()
                m = re.search(r"\{.*\}", txt, re.S)
                if m:
                    return json.loads(m.group(0))
    except Exception:
        return None
    return None


def _build_dashboard_html(spec: Dict[str, Any], ai_extra: Optional[Dict[str, Any]] = None) -> str:
    name = html_lib.escape(spec["name"])
    cat = html_lib.escape(spec["category"])
    desc = html_lib.escape((ai_extra or {}).get("tagline") or spec["description"][:180])
    bg = spec["bg"]
    accent = spec["accent"]
    kpis = (ai_extra or {}).get("kpis") or [
        {"label": "Active Streams", "value": "1,482"},
        {"label": "Avg Latency", "value": "18.4 ms"},
        {"label": "Conversion Index", "value": "94.2%"},
        {"label": "System Uptime", "value": "99.98%"},
    ]
    kpi_cards = "".join(
        f"""<div class="kpi"><span class="kpi-label">{html_lib.escape(str(k.get('label', 'Metric')))}</span>
        <strong class="kpi-val" data-base="{html_lib.escape(str(k.get('value', '100')))}">{html_lib.escape(str(k.get('value', '100')))}</strong>
        <span class="kpi-delta">+12.4% vs prev</span></div>"""
        for k in kpis[:4]
    )
    rows_html = "".join(
        f"""<tr data-status="{'active' if i % 2 == 0 else 'review'}">
        <td><strong>{html_lib.escape(h[:38])}</strong></td>
        <td><span class="pill">{'Operational' if i % 2 == 0 else 'Monitoring'}</span></td>
        <td class="mono">{92 + i}%</td>
        <td class="mono">{14 + i * 3} ms</td>
        </tr>"""
        for i, h in enumerate(spec["headings"][:6])
    )
    nav_items = "".join(
        f'<button type="button" class="nav-btn {"active" if i == 0 else ""}" data-tab="{i}">{html_lib.escape(h[:24])}</button>'
        for i, h in enumerate(spec["headings"][:5])
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<link rel="icon" href="data:," />
<title>{name} — Interactive Dashboard</title>
<style>
  :root {{ --bg:{bg}; --surface:#0B0F1A; --accent:{accent}; --text:#F8FAFC; --muted:#94A3B8; }}
  * {{ box-sizing:border-box; margin:0; padding:0; }}
  body {{ font-family:Inter,system-ui,sans-serif; background:var(--bg); color:var(--text); min-height:100vh; overflow-x:hidden; }}
  .shell {{ display:grid; grid-template-columns:240px 1fr; min-height:100vh; }}
  aside {{ background:rgba(11,15,26,0.92); border-right:1px solid rgba(255,255,255,0.08); padding:24px 18px; display:flex; flex-direction:column; gap:18px; }}
  .brand {{ font-size:16px; font-weight:800; letter-spacing:-0.02em; display:flex; align-items:center; gap:10px; }}
  .dot {{ width:10px; height:10px; border-radius:50%; background:var(--accent); box-shadow:0 0 14px var(--accent); }}
  .nav-list {{ display:flex; flex-direction:column; gap:6px; }}
  .nav-btn {{ text-align:left; background:transparent; border:1px solid transparent; color:var(--muted); padding:10px 12px; border-radius:10px; cursor:pointer; font-size:13px; transition:0.2s; }}
  .nav-btn.active, .nav-btn:hover {{ background:rgba(255,255,255,0.05); color:#fff; border-color:rgba(255,255,255,0.1); }}
  main {{ padding:24px 28px; display:flex; flex-direction:column; gap:20px; max-width:100%; overflow:hidden; }}
  header {{ display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:14px; border-bottom:1px solid rgba(255,255,255,0.08); padding-bottom:16px; }}
  .subtitle {{ font-size:13px; color:var(--muted); margin-top:4px; max-width:640px; }}
  .controls {{ display:flex; flex-wrap:wrap; gap:8px; }}
  .tf-btn {{ background:rgba(255,255,255,0.05); border:1px solid rgba(255,255,255,0.1); color:#cbd5e1; padding:7px 12px; border-radius:9px; font-size:12px; cursor:pointer; }}
  .tf-btn.active {{ background:var(--accent); color:#05060A; font-weight:700; border-color:transparent; }}
  .kpis {{ display:grid; grid-template-columns:repeat(4,minmax(0,1fr)); gap:14px; }}
  .kpi {{ background:rgba(11,15,26,0.85); border:1px solid rgba(255,255,255,0.08); border-radius:16px; padding:16px; display:flex; flex-direction:column; gap:6px; }}
  .kpi-label {{ font-size:12px; color:var(--muted); }}
  .kpi-val {{ font-size:24px; font-weight:800; letter-spacing:-0.03em; }}
  .kpi-delta {{ font-size:11px; color:var(--accent); font-family:monospace; }}
  .grid-2 {{ display:grid; grid-template-columns:1.5fr 1fr; gap:16px; }}
  .card {{ background:rgba(11,15,26,0.85); border:1px solid rgba(255,255,255,0.08); border-radius:18px; padding:18px; }}
  .card h2 {{ font-size:14px; font-weight:700; margin-bottom:12px; display:flex; justify-content:space-between; align-items:center; }}
  canvas {{ width:100%; height:220px; display:block; border-radius:12px; background:rgba(0,0,0,0.28); }}
  .table-wrap {{ overflow-x:auto; }}
  table {{ width:100%; border-collapse:collapse; font-size:12px; }}
  th, td {{ text-align:left; padding:10px 8px; border-bottom:1px solid rgba(255,255,255,0.06); }}
  th {{ color:var(--muted); font-weight:600; }}
  .pill {{ background:rgba(34,211,238,0.12); color:var(--accent); padding:3px 8px; border-radius:99px; font-size:11px; }}
  .mono {{ font-family:monospace; color:#cbd5e1; }}
  .search {{ width:100%; background:rgba(0,0,0,0.35); border:1px solid rgba(255,255,255,0.1); color:#fff; padding:8px 10px; border-radius:9px; font-size:12px; margin-bottom:10px; }}
  @media (max-width:980px) {{ .shell {{ grid-template-columns:1fr; }} aside {{ border-right:none; border-bottom:1px solid rgba(255,255,255,0.08); }} .nav-list {{ flex-direction:row; flex-wrap:wrap; }} .kpis {{ grid-template-columns:repeat(2,minmax(0,1fr)); }} .grid-2 {{ grid-template-columns:1fr; }} }}
  @media (max-width:520px) {{ main {{ padding:16px; }} .kpis {{ grid-template-columns:1fr; }} }}
</style>
</head>
<body>
<div class="shell">
  <aside>
    <div class="brand"><span class="dot"></span><span>{name}</span></div>
    <p style="font-size:11px;color:#64748b;font-family:monospace;">{cat} · Dashboard</p>
    <nav class="nav-list">{nav_items}</nav>
  </aside>
  <main>
    <header>
      <div>
        <h1 style="font-size:22px;font-weight:800;">{name} Command Center</h1>
        <p class="subtitle">{desc}</p>
      </div>
      <div class="controls" role="group" aria-label="Timeframe">
        <button type="button" class="tf-btn active" data-tf="24h">24H</button>
        <button type="button" class="tf-btn" data-tf="7d">7D</button>
        <button type="button" class="tf-btn" data-tf="30d">30D</button>
      </div>
    </header>
    <section class="kpis">{kpi_cards}</section>
    <section class="grid-2">
      <div class="card">
        <h2><span>Real-Time Telemetry Stream</span><span class="mono" id="tfLabel">Window: 24H</span></h2>
        <canvas id="chart" width="640" height="220"></canvas>
      </div>
      <div class="card">
        <h2><span>Active Modules</span></h2>
        <input type="search" id="filterInput" class="search" placeholder="Filter modules..." aria-label="Filter modules" />
        <div class="table-wrap">
          <table>
            <thead><tr><th>Module</th><th>Status</th><th>Score</th><th>Latency</th></tr></thead>
            <tbody id="modTable">{rows_html}</tbody>
          </table>
        </div>
      </div>
    </section>
  </main>
</div>
<script>
  const series = {{
    '24h': [38, 44, 41, 56, 62, 59, 71, 68, 79, 85, 81, 92],
    '7d':  [52, 49, 61, 65, 72, 69, 75, 82, 79, 88, 91, 95],
    '30d': [29, 36, 42, 48, 53, 61, 66, 70, 77, 83, 89, 96]
  }};
  const canvas = document.getElementById('chart');
  const ctx = canvas.getContext('2d');
  const accent = getComputedStyle(document.documentElement).getPropertyValue('--accent').trim() || '#22D3EE';

  function drawChart(tf) {{
    const pts = series[tf] || series['24h'];
    const w = canvas.width, h = canvas.height;
    ctx.clearRect(0, 0, w, h);
    ctx.strokeStyle = 'rgba(255,255,255,0.07)';
    for (let y = 30; y < h; y += 45) {{ ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(w, y); ctx.stroke(); }}
    const step = (w - 40) / (pts.length - 1);
    ctx.beginPath();
    pts.forEach((v, i) => {{
      const x = 20 + i * step;
      const y = h - 22 - (v / 100) * (h - 44);
      if (i === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
    }});
    ctx.strokeStyle = accent;
    ctx.lineWidth = 3;
    ctx.stroke();
    pts.forEach((v, i) => {{
      const x = 20 + i * step;
      const y = h - 22 - (v / 100) * (h - 44);
      ctx.fillStyle = accent;
      ctx.beginPath(); ctx.arc(x, y, 4, 0, Math.PI * 2); ctx.fill();
    }});
  }}
  drawChart('24h');

  document.querySelectorAll('.tf-btn').forEach(btn => {{
    btn.addEventListener('click', () => {{
      document.querySelectorAll('.tf-btn').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      const tf = btn.dataset.tf;
      document.getElementById('tfLabel').textContent = 'Window: ' + tf.toUpperCase();
      drawChart(tf);
    }});
  }});

  document.querySelectorAll('.nav-btn').forEach(btn => {{
    btn.addEventListener('click', () => {{
      document.querySelectorAll('.nav-btn').forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
    }});
  }});

  document.getElementById('filterInput').addEventListener('input', (e) => {{
    const q = e.target.value.toLowerCase();
    document.querySelectorAll('#modTable tr').forEach(tr => {{
      tr.style.display = tr.textContent.toLowerCase().includes(q) ? '' : 'none';
    }});
  }});
</script>
</body>
</html>"""


def _build_component_or_hero_html(spec: Dict[str, Any], ai_extra: Optional[Dict[str, Any]] = None) -> str:
    name = html_lib.escape(spec["name"])
    rtype = html_lib.escape(spec["resource_type"])
    tagline = html_lib.escape((ai_extra or {}).get("tagline") or spec["description"][:170])
    bg = spec["bg"]
    accent = spec["accent"]
    cards = "".join(
        f"""<div class="tile" data-idx="{i}">
        <span class="badge">0{i + 1}</span>
        <h3>{html_lib.escape(h[:42])}</h3>
        <p>{html_lib.escape(spec['features'][i % len(spec['features'])][:110])}</p>
        </div>"""
        for i, h in enumerate(spec["headings"][:4])
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<link rel="icon" href="data:," />
<title>{name} — {rtype}</title>
<style>
  :root {{ --bg:{bg}; --accent:{accent}; }}
  * {{ box-sizing:border-box; margin:0; padding:0; }}
  body {{ font-family:Inter,system-ui,sans-serif; background:var(--bg); color:#fff; min-height:100vh; overflow-x:hidden; }}
  .wrap {{ max-width:1180px; margin:0 auto; padding:32px 20px 64px; }}
  .top {{ display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:12px; margin-bottom:36px; }}
  .tag {{ font-family:monospace; font-size:11px; text-transform:uppercase; letter-spacing:0.12em; color:var(--accent); background:rgba(255,255,255,0.05); padding:6px 12px; border-radius:99px; border:1px solid rgba(255,255,255,0.1); }}
  .hero {{ position:relative; border-radius:28px; padding:52px 36px; border:1px solid rgba(255,255,255,0.1); background:radial-gradient(circle at 80% 20%, {accent}26, transparent 55%), #0B0F1A; overflow:hidden; }}
  h1 {{ font-size:clamp(2rem,4.5vw,3.8rem); line-height:1.05; letter-spacing:-0.03em; max-width:760px; }}
  .lead {{ margin-top:16px; max-width:620px; color:#94a3b8; font-size:15px; line-height:1.65; }}
  .actions {{ margin-top:26px; display:flex; flex-wrap:wrap; gap:10px; }}
  .btn {{ padding:11px 20px; border-radius:12px; font-weight:700; font-size:13px; border:1px solid rgba(255,255,255,0.14); background:rgba(255,255,255,0.06); color:#fff; cursor:pointer; transition:0.2s; }}
  .btn.primary {{ background:var(--accent); color:#05060A; border-color:transparent; }}
  .btn:hover {{ transform:translateY(-1px); }}
  .grid {{ margin-top:28px; display:grid; grid-template-columns:repeat(4,minmax(0,1fr)); gap:14px; }}
  .tile {{ background:rgba(255,255,255,0.03); border:1px solid rgba(255,255,255,0.09); border-radius:18px; padding:20px; transition:0.25s; cursor:pointer; }}
  .tile.selected, .tile:hover {{ border-color:var(--accent); background:rgba(255,255,255,0.06); }}
  .badge {{ font-family:monospace; font-size:11px; color:var(--accent); }}
  .tile h3 {{ margin-top:10px; font-size:15px; }}
  .tile p {{ margin-top:8px; font-size:12px; color:#94a3b8; line-height:1.5; }}
  @media (max-width:900px) {{ .grid {{ grid-template-columns:repeat(2,minmax(0,1fr)); }} }}
  @media (max-width:540px) {{ .hero {{ padding:28px 20px; }} .grid {{ grid-template-columns:1fr; }} }}
</style>
</head>
<body>
<div class="wrap">
  <div class="top">
    <span class="tag">{rtype} · {html_lib.escape(spec['category'])}</span>
    <span class="tag" id="modeBadge">Variant: Interactive Glass</span>
  </div>
  <section class="hero">
    <h1>{name}</h1>
    <p class="lead">{tagline}</p>
    <div class="actions">
      <button type="button" class="btn primary" id="toggleVariant">Switch Visual Variant</button>
      <button type="button" class="btn" id="pulseBtn">Trigger Micro-Interaction</button>
    </div>
    <div class="grid">{cards}</div>
  </section>
</div>
<script>
  const variants = ['Interactive Glass', 'High-Contrast Studio', 'Minimalist Grid'];
  let idx = 0;
  document.getElementById('toggleVariant').addEventListener('click', () => {{
    idx = (idx + 1) % variants.length;
    document.getElementById('modeBadge').textContent = 'Variant: ' + variants[idx];
  }});
  document.querySelectorAll('.tile').forEach(t => {{
    t.addEventListener('click', () => {{
      document.querySelectorAll('.tile').forEach(x => x.classList.remove('selected'));
      t.classList.add('selected');
    }});
  }});
  document.getElementById('pulseBtn').addEventListener('click', () => {{
    const tiles = document.querySelectorAll('.tile');
    tiles.forEach((t, i) => setTimeout(() => t.classList.toggle('selected'), i * 80));
  }});
</script>
</body>
</html>"""


def _build_commercial_site_html(spec: Dict[str, Any], ai_extra: Optional[Dict[str, Any]] = None) -> str:
    name = html_lib.escape(spec["name"])
    cat = html_lib.escape(spec["category"])
    tagline = html_lib.escape((ai_extra or {}).get("tagline") or spec["description"][:190])
    bg = spec["bg"]
    surface = spec.get("surface", "#0B0F1A")
    text_c = spec.get("text_color", "#FFFFFF")
    muted_c = spec.get("muted_color", "#94A3B8")
    accent = spec["accent"]
    is_light = spec.get("is_light", False)
    hfont = spec.get("heading_font", "'Inter Tight', Inter, system-ui, sans-serif")
    motion = spec.get("canvas_motion", "orbital")
    border_c = "rgba(15,23,42,0.12)" if is_light else "rgba(255,255,255,0.09)"
    header_bg = "rgba(255,255,255,0.86)" if is_light else "rgba(5,6,10,0.82)"
    canvas_bg = "#F1EFEA" if is_light else "#06080F"
    centered = is_light or "Editorial" in spec.get("style", [])
    hero_cols = "1fr" if centered else "1.18fr 0.82fr"
    hero_align = "text-align:center;max-width:860px;margin:0 auto;" if centered else ""

    cards = "".join(
        f"""<article class="card">
        <span class="num">0{i + 1}</span>
        <h3>{html_lib.escape(h[:44])}</h3>
        <p>{html_lib.escape(spec['features'][i % len(spec['features'])][:130])}</p>
        </article>"""
        for i, h in enumerate(spec["headings"][:6])
    )
    tech_pills = "".join(
        f'<span class="pill">{html_lib.escape(t)}</span>' for t in spec["technologies"][:5]
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<link rel="icon" href="data:," />
<title>{name} — {cat}</title>
<style>
  :root {{ --bg:{bg}; --surface:{surface}; --accent:{accent}; --text:{text_c}; --muted:{muted_c}; --border:{border_c}; }}
  * {{ box-sizing:border-box; margin:0; padding:0; overflow-wrap:anywhere; }}
  body {{ font-family:Inter,system-ui,sans-serif; background:var(--bg); color:var(--text); overflow-x:hidden; }}
  header {{ position:sticky; top:0; z-index:20; backdrop-filter:blur(16px); background:{header_bg}; border-bottom:1px solid var(--border); }}
  .nav {{ max-width:1200px; margin:0 auto; padding:14px 20px; display:flex; align-items:center; justify-content:space-between; gap:12px; }}
  .brand {{ font-family:{hfont}; font-weight:800; letter-spacing:-0.02em; font-size:18px; }}
  .links {{ display:flex; gap:18px; font-size:13px; color:var(--muted); }}
  .links a {{ color:inherit; text-decoration:none; }}
  .cta {{ background:var(--accent); color:{'#FFFFFF' if is_light else '#05060A'}; padding:9px 16px; border-radius:10px; font-weight:700; font-size:12px; text-decoration:none; }}
  .hero {{ max-width:1200px; margin:0 auto; padding:64px 20px 44px; display:grid; grid-template-columns:{hero_cols}; gap:28px; align-items:center; }}
  .hero-copy {{ {hero_align} }}
  .eyebrow {{ font-family:monospace; font-size:11px; text-transform:uppercase; letter-spacing:0.14em; color:var(--accent); }}
  h1 {{ font-family:{hfont}; margin-top:12px; font-size:clamp(2.2rem,4.5vw,4rem); line-height:1.05; letter-spacing:-0.03em; }}
  .lead {{ margin-top:16px; color:var(--muted); font-size:15px; line-height:1.65; }}
  .pills {{ margin-top:20px; display:flex; flex-wrap:wrap; gap:8px; {'justify-content:center;' if centered else ''} }}
  .pill {{ font-family:monospace; font-size:11px; padding:5px 10px; border-radius:99px; background:rgba(127,127,127,0.08); border:1px solid var(--border); color:var(--muted); }}
  .stage {{ border-radius:24px; border:1px solid var(--border); background:var(--surface); padding:16px; }}
  canvas {{ width:100%; height:260px; display:block; border-radius:16px; }}
  .section {{ max-width:1200px; margin:0 auto; padding:32px 20px 64px; }}
  .grid {{ display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:16px; margin-top:20px; }}
  .card {{ background:var(--surface); border:1px solid var(--border); border-radius:18px; padding:22px; transition:transform 0.25s ease, border-color 0.25s ease; }}
  .card:hover {{ transform:translateY(-3px); border-color:var(--accent); }}
  .num {{ font-family:monospace; font-size:11px; color:var(--accent); }}
  .card h3 {{ font-family:{hfont}; margin-top:10px; font-size:17px; }}
  .card p {{ margin-top:8px; font-size:13px; color:var(--muted); line-height:1.55; }}
  footer {{ border-top:1px solid var(--border); padding:24px 20px; text-align:center; font-size:12px; color:var(--muted); }}
  @media (max-width:900px) {{ .hero {{ grid-template-columns:1fr; }} .grid {{ grid-template-columns:repeat(2,minmax(0,1fr)); }} .links {{ display:none; }} }}
  @media (max-width:560px) {{ .grid {{ grid-template-columns:1fr; }} }}
</style>
</head>
<body>
<header>
  <div class="nav">
    <span class="brand">{name}</span>
    <nav class="links"><a href="#features">Architecture</a><a href="#features">Capabilities</a><a href="#contact">Contact</a></nav>
    <a class="cta" href="#contact">Start Now</a>
  </div>
</header>
<section class="hero">
  <div class="hero-copy">
    <span class="eyebrow">{cat} · {html_lib.escape(spec['resource_type'])}</span>
    <h1>{name}</h1>
    <p class="lead">{tagline}</p>
    <div class="pills">{tech_pills}</div>
  </div>
  <div class="stage">
    <canvas id="heroCanvas" width="480" height="260" data-motion="{motion}"></canvas>
  </div>
</section>
<section class="section" id="features">
  <h2 style="font-family:{hfont};font-size:24px;font-weight:800;">Core Modules &amp; Experience</h2>
  <div class="grid">{cards}</div>
</section>
<footer id="contact">{name} · Generated locally by Web Studio AI (Zero external unlicensed media)</footer>
<script>
  const c = document.getElementById('heroCanvas');
  const ctx = c.getContext('2d');
  const accent = getComputedStyle(document.documentElement).getPropertyValue('--accent').trim() || '#22D3EE';
  const mode = c.dataset.motion || 'orbital';
  let t = 0;
  function render() {{
    t += 0.025;
    ctx.fillStyle = '{canvas_bg}';
    ctx.fillRect(0, 0, c.width, c.height);
    if (mode === 'wave') {{
      for (let l = 0; l < 4; l++) {{
        ctx.beginPath();
        for (let x = 0; x <= c.width; x += 12) {{
          const y = c.height / 2 + Math.sin(x * 0.02 + t + l * 0.8) * (24 + l * 10);
          if (x === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
        }}
        ctx.strokeStyle = accent; ctx.globalAlpha = 0.25 + l * 0.16; ctx.lineWidth = 2; ctx.stroke();
      }}
    }} else if (mode === 'grid3d') {{
      ctx.strokeStyle = accent; ctx.globalAlpha = 0.25; ctx.lineWidth = 1;
      for (let i = -6; i <= 6; i++) {{
        ctx.beginPath(); ctx.moveTo(c.width/2 + i*18, 20); ctx.lineTo(c.width/2 + i*58, c.height); ctx.stroke();
      }}
      for (let j = 0; j < 7; j++) {{
        const y = 30 + ((j * 36 + t * 20) % (c.height - 30));
        ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(c.width, y); ctx.stroke();
      }}
    }} else if (mode === 'particles') {{
      for (let i = 0; i < 24; i++) {{
        const x = (i * 53 + Math.sin(t + i) * 28) % c.width;
        const y = (i * 37 + Math.cos(t * 0.8 + i) * 24) % c.height;
        ctx.fillStyle = accent; ctx.globalAlpha = 0.45;
        ctx.beginPath(); ctx.arc(Math.abs(x), Math.abs(y), 3 + (i % 3), 0, Math.PI * 2); ctx.fill();
      }}
    }} else if (mode === 'bars') {{
      for (let i = 0; i < 14; i++) {{
        const h = 40 + Math.abs(Math.sin(t + i * 0.5)) * 150;
        ctx.fillStyle = accent; ctx.globalAlpha = 0.25 + (i % 3) * 0.2;
        ctx.fillRect(28 + i * 31, c.height - h - 20, 18, h);
      }}
    }} else {{
      for (let i = 0; i < 5; i++) {{
        const r = 34 + i * 24 + Math.sin(t + i) * 6;
        ctx.strokeStyle = accent; ctx.globalAlpha = 0.16 + (5 - i) * 0.08; ctx.lineWidth = 1.6;
        ctx.beginPath();
        ctx.arc(c.width / 2 + Math.cos(t * 0.7 + i) * 18, c.height / 2 + Math.sin(t * 0.5 + i) * 12, r, 0, Math.PI * 2);
        ctx.stroke();
      }}
    }}
    ctx.globalAlpha = 1;
    requestAnimationFrame(render);
  }}
  render();
</script>
</body>
</html>"""


def enqueue_job(
    prompt_id: str,
    generation_mode: str = "programmatic_composition",
    force: bool = False,
) -> Dict[str, Any]:
    init_db()
    conn = get_conn()
    row = conn.execute("SELECT * FROM prompts WHERE id = ?", (prompt_id,)).fetchone()
    if not row:
        conn.close()
        raise ValueError(f"Prompt not found: {prompt_id}")

    if row["duplicate_of"] and not force:
        conn.close()
        return {"skipped": True, "reason": f"Duplicate of {row['duplicate_of']}", "prompt_id": prompt_id}

    if row["generation_status"] == "generated" and not force:
        conn.close()
        return {"skipped": True, "reason": "Already available in catalog", "prompt_id": prompt_id, "preview_slug": row["preview_slug"]}

    prev_ver = conn.execute(
        "SELECT MAX(version) FROM generation_jobs WHERE prompt_id = ?", (prompt_id,)
    ).fetchone()[0] or 0

    job_id = f"job-{uuid.uuid4().hex[:10]}"
    now = _now()
    logs = [{"ts": now, "msg": f"Enqueued ({generation_mode}) v{prev_ver + 1}"}]
    conn.execute(
        """
        INSERT INTO generation_jobs (
            id, prompt_id, project_slug, status, generation_mode, version,
            technologies_json, logs_json, evidence_json, error_message, duration_ms, created_at, updated_at
        ) VALUES (?, ?, NULL, 'queued', ?, ?, ?, ?, '{}', NULL, 0, ?, ?)
        """,
        (
            job_id,
            prompt_id,
            generation_mode,
            prev_ver + 1,
            row["technologies_json"],
            json.dumps(logs, ensure_ascii=False),
            now,
            now,
        ),
    )
    conn.commit()
    job = dict(conn.execute("SELECT * FROM generation_jobs WHERE id = ?", (job_id,)).fetchone())
    conn.close()
    return {"skipped": False, "job": _format_job(job)}


def _format_job(row: Dict[str, Any]) -> Dict[str, Any]:
    return {
        "id": row["id"],
        "prompt_id": row["prompt_id"],
        "project_slug": row["project_slug"],
        "status": row["status"],
        "generation_mode": row["generation_mode"],
        "version": row["version"],
        "technologies": json.loads(row["technologies_json"]),
        "logs": json.loads(row["logs_json"]),
        "evidence": json.loads(row["evidence_json"]),
        "error_message": row["error_message"],
        "duration_ms": row["duration_ms"],
        "created_at": row["created_at"],
        "updated_at": row["updated_at"],
    }


def list_jobs(limit: int = 50) -> Dict[str, Any]:
    init_db()
    conn = get_conn()
    rows = conn.execute(
        """
        SELECT j.*, p.name AS prompt_name, p.category AS prompt_category, p.resource_type AS prompt_resource_type
        FROM generation_jobs j
        LEFT JOIN prompts p ON p.id = j.prompt_id
        ORDER BY j.created_at DESC
        LIMIT ?
        """,
        (limit,),
    ).fetchall()
    counts = {s: 0 for s in VALID_STATES}
    for r in conn.execute("SELECT status, COUNT(*) AS c FROM generation_jobs GROUP BY status"):
        counts[r["status"]] = r["c"]
    conn.close()

    items = []
    for r in rows:
        d = _format_job(dict(r))
        d["prompt_name"] = r["prompt_name"]
        d["prompt_category"] = r["prompt_category"]
        d["prompt_resource_type"] = r["prompt_resource_type"]
        items.append(d)

    return {"paused": QUEUE_PAUSED, "counts": counts, "items": items}


def pause_queue() -> Dict[str, Any]:
    global QUEUE_PAUSED
    QUEUE_PAUSED = True
    return {"paused": True}


def resume_queue() -> Dict[str, Any]:
    global QUEUE_PAUSED
    QUEUE_PAUSED = False
    return {"paused": False}


def retry_job(job_id: str) -> Dict[str, Any]:
    init_db()
    conn = get_conn()
    row = conn.execute("SELECT * FROM generation_jobs WHERE id = ?", (job_id,)).fetchone()
    if not row:
        conn.close()
        raise ValueError("Job not found")
    _append_log(conn, job_id, "Job re-queued for retry", status="queued")
    conn.execute("UPDATE generation_jobs SET error_message = NULL WHERE id = ?", (job_id,))
    conn.commit()
    updated = dict(conn.execute("SELECT * FROM generation_jobs WHERE id = ?", (job_id,)).fetchone())
    conn.close()
    return _format_job(updated)


def run_job(job_id: str) -> Dict[str, Any]:
    """Execute the full 7-stage Phase 02 pipeline for a single job."""
    init_db()
    t0 = time.perf_counter()
    conn = get_conn()
    job = conn.execute("SELECT * FROM generation_jobs WHERE id = ?", (job_id,)).fetchone()
    if not job:
        conn.close()
        raise ValueError("Job not found")

    prompt_row = conn.execute("SELECT * FROM prompts WHERE id = ?", (job["prompt_id"],)).fetchone()
    if not prompt_row:
        _append_log(conn, job_id, "Prompt source missing", status="error")
        conn.close()
        raise ValueError("Prompt source missing")

    try:
        # 1-2. Read full prompt & extract features
        _append_log(conn, job_id, f"Reading full prompt ({prompt_row['source_file']}) and extracting features", status="generating")
        spec = extract_full_prompt_spec(prompt_row["source_file"], dict(prompt_row))

        ai_extra = None
        actual_mode = job["generation_mode"]
        if actual_mode == "ai_ollama":
            _append_log(conn, job_id, "Invoking local Ollama (gemma4:e2b) for domain KPIs & tagline")
            ai_extra = _try_ollama_brief_enrichment(spec)
            if ai_extra:
                _append_log(conn, job_id, "Ollama enrichment succeeded")
            else:
                _append_log(conn, job_id, "Ollama timed out/unavailable; continuing with programmatic_composition fallback")
                actual_mode = "programmatic_composition"

        # 3. Generate resource-type specialized HTML
        rtype = spec["resource_type"]
        if rtype in ("Dashboard", "Aplicación"):
            html_out = _build_dashboard_html(spec, ai_extra)
        elif rtype in ("Componente UI", "Hero section"):
            html_out = _build_component_or_hero_html(spec, ai_extra)
        else:
            html_out = _build_commercial_site_html(spec, ai_extra)

        # 4. Compile & structural verification
        _append_log(conn, job_id, "Compiling standalone output and verifying zero external unlicensed media", status="compiling")
        if "<!DOCTYPE html>" not in html_out or "cloudfront.net" in html_out.lower():
            raise RuntimeError("Compilation check failed: invalid HTML or external media detected")

        slug = validate_slug(slugify(f"prod-{spec['name']}"))
        spec_md = (
            f"# {spec['name']} — {spec['resource_type']}\n\n"
            f"- **Prompt ID:** `{prompt_row['id']}`\n"
            f"- **Categoría:** {spec['category']}\n"
            f"- **Tipo de recurso:** {spec['resource_type']}\n"
            f"- **Modo de generación:** `{actual_mode}` (v{job['version']})\n"
            f"- **Longitud del prompt fuente:** {spec['prompt_chars']} caracteres\n"
            f"- **Tecnologías:** {', '.join(spec['technologies'])}\n"
            f"- **Módulos extraídos:** {', '.join(spec['headings'])}\n"
        )
        ag_prompt = (
            f"Build an original {spec['resource_type']} for '{spec['name']}' ({spec['category']}) "
            f"using palette {spec['bg']} / {spec['accent']} and modules: {', '.join(spec['headings'])}."
        )

        # Write project files so FastAPI /previews/<slug>/index.html can serve it for validation
        register_generated_project(
            slug=slug,
            name=spec["name"],
            project_type="production_batch",
            industry=spec["category"],
            html_content=html_out,
            spec_markdown=spec_md,
            antigravity_prompt=ag_prompt,
            references=[{"prompt_id": prompt_row["id"], "name": spec["name"], "category": spec["category"], "traits": ["overall_style", "layout"]}],
            company_brief={"source_prompt": prompt_row["id"], "resource_type": spec["resource_type"]},
            engine_used=actual_mode,
            source_prompt_id=prompt_row["id"],
        )

        # 5-6. Validate in Chrome headless & capture real PNG thumbnail
        _append_log(conn, job_id, "Launching headless Chrome for thumbnail capture & Desktop/Tablet/Mobile validation", status="validating")
        thumb_path = safe_join(THUMBNAILS_DIR, f"{slug}.png")
        preview_url = f"{LOCAL_PREVIEW_BASE}/p/{slug}/index.html"
        env = os.environ.copy()
        env["NODE_PATH"] = PUPPETEER_NODE_PATH

        proc = subprocess.run(
            ["node", VALIDATOR_SCRIPT, preview_url, thumb_path],
            capture_output=True,
            text=True,
            timeout=45,
            env=env,
        )
        val_data = json.loads(proc.stdout.strip().splitlines()[-1]) if proc.stdout.strip() else {"ok": False, "error": proc.stderr[:300]}
        if not val_data.get("ok"):
            raise RuntimeError(f"Validation failed: {val_data.get('error') or val_data.get('console_errors')}")

        val_data["visual_qa"] = {
            "theme_polarity": "light" if spec.get("is_light") else "dark",
            "accent_color": spec.get("accent"),
            "canvas_motion": spec.get("canvas_motion"),
            "heading_font": spec.get("heading_font"),
            "visual_review_status": "needs_human_visual_review" if spec.get("needs_human_review_reasons") else "approved",
            "review_reasons": spec.get("needs_human_review_reasons", []),
        }

        duration_ms = round((time.perf_counter() - t0) * 1000)

        # 7. Register validation evidence & mark available
        conn.execute(
            "UPDATE projects SET generation_mode = ?, version = ?, validation_json = ?, thumbnail_url = ? WHERE slug = ?",
            (actual_mode, job["version"], json.dumps(val_data, ensure_ascii=False), f"/thumbnails/{slug}.png", slug),
        )
        conn.execute(
            "UPDATE prompts SET generation_status = 'generated', preview_slug = ?, thumbnail_url = ? WHERE id = ?",
            (slug, f"/thumbnails/{slug}.png", prompt_row["id"]),
        )
        conn.execute(
            """
            UPDATE generation_jobs
            SET project_slug = ?, status = 'available', generation_mode = ?, evidence_json = ?,
                duration_ms = ?, updated_at = ?
            WHERE id = ?
            """,
            (slug, actual_mode, json.dumps(val_data, ensure_ascii=False), duration_ms, _now(), job_id),
        )
        _append_log(conn, job_id, f"Completed & validated in {duration_ms} ms -> /previews/{slug}/index.html", status="available")

        updated = dict(conn.execute("SELECT * FROM generation_jobs WHERE id = ?", (job_id,)).fetchone())
        conn.close()
        return _format_job(updated)

    except Exception as exc:
        duration_ms = round((time.perf_counter() - t0) * 1000)
        conn.execute(
            "UPDATE generation_jobs SET status = 'error', error_message = ?, duration_ms = ?, updated_at = ? WHERE id = ?",
            (str(exc)[:400], duration_ms, _now(), job_id),
        )
        _append_log(conn, job_id, f"Error: {str(exc)[:300]}", status="error")
        updated = dict(conn.execute("SELECT * FROM generation_jobs WHERE id = ?", (job_id,)).fetchone())
        conn.close()
        return _format_job(updated)


def schedule_job(job_id: str) -> Dict[str, Any]:
    """Marca un trabajo como queued para el trabajador. No ejecuta Chrome."""
    init_db()
    conn = get_conn()
    row = conn.execute("SELECT * FROM generation_jobs WHERE id = ?", (job_id,)).fetchone()
    if not row:
        conn.close()
        raise ValueError("Job not found")
    if row["status"] in ("pending", "error"):
        _append_log(conn, job_id, "Scheduled on background worker", status="queued")
        conn.execute("UPDATE generation_jobs SET error_message = NULL WHERE id = ?", (job_id,))
        conn.commit()
    updated = dict(conn.execute("SELECT * FROM generation_jobs WHERE id = ?", (job_id,)).fetchone())
    conn.close()
    return _format_job(updated)


def process_queued_jobs(max_jobs: int = 10) -> Dict[str, Any]:
    if QUEUE_PAUSED:
        return {"paused": True, "processed": []}
    init_db()
    conn = get_conn()
    queued = conn.execute(
        "SELECT id FROM generation_jobs WHERE status = 'queued' ORDER BY created_at ASC LIMIT ?",
        (max_jobs,),
    ).fetchall()
    conn.close()

    processed = []
    for row in queued:
        if QUEUE_PAUSED:
            break
        processed.append(run_job(row["id"]))
    return {"paused": QUEUE_PAUSED, "processed_count": len(processed), "processed": processed}
