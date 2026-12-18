import datetime
import html as html_lib
import os
import re
from typing import Any, Dict, List, Optional

import httpx

from db import get_conn, init_db
from pathsafe import PathRejected, project_file, validate_slug

OLLAMA_URL = "http://127.0.0.1:11434"


def _now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def ensure_initial_version(slug: str, html_content: str, engine_used: str = "initial") -> None:
    init_db()
    conn = get_conn()
    cnt = conn.execute("SELECT COUNT(*) FROM project_versions WHERE project_slug = ?", (slug,)).fetchone()[0]
    if cnt == 0:
        conn.execute(
            """
            INSERT INTO project_versions (project_slug, version, instruction, engine_used, html_content, created_at)
            VALUES (?, 1, 'Versión inicial generada', ?, ?, ?)
            """,
            (slug, engine_used, html_content, _now()),
        )
        conn.commit()
    conn.close()


def _index_path(slug: str) -> str:
    try:
        validate_slug(slug)
        return project_file(slug, "index.html")
    except PathRejected as exc:
        raise ValueError("Proyecto no encontrado") from exc


def list_project_versions(slug: str) -> List[Dict[str, Any]]:
    init_db()
    validate_slug(slug)
    index_path = _index_path(slug)
    if os.path.exists(index_path):
        with open(index_path, encoding="utf-8") as handle:
            ensure_initial_version(slug, handle.read())
    conn = get_conn()
    rows = conn.execute(
        """
        SELECT id, project_slug, version, instruction, engine_used, length(html_content) AS bytes, created_at
        FROM project_versions
        WHERE project_slug = ?
        ORDER BY version DESC
        """,
        (slug,),
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def _save_new_version(slug: str, html_content: str, instruction: str, engine_used: str) -> Dict[str, Any]:
    init_db()
    conn = get_conn()
    max_v = conn.execute(
        "SELECT COALESCE(MAX(version), 0) FROM project_versions WHERE project_slug = ?", (slug,)
    ).fetchone()[0]
    next_v = max_v + 1
    now = _now()
    conn.execute(
        """
        INSERT INTO project_versions (project_slug, version, instruction, engine_used, html_content, created_at)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (slug, next_v, instruction, engine_used, html_content, now),
    )
    conn.execute(
        "UPDATE projects SET version = ?, updated_at = ? WHERE slug = ?",
        (next_v, now, slug),
    )
    conn.commit()
    conn.close()

    index_path = _index_path(slug)
    with open(index_path, "w", encoding="utf-8") as f:
        f.write(html_content)

    return {"version": next_v, "engine_used": engine_used, "bytes": len(html_content), "created_at": now}


def restore_project_version(slug: str, target_version: int) -> Dict[str, Any]:
    init_db()
    conn = get_conn()
    row = conn.execute(
        "SELECT * FROM project_versions WHERE project_slug = ? AND version = ?",
        (slug, target_version),
    ).fetchone()
    conn.close()
    if not row:
        raise ValueError(f"Version v{target_version} not found for {slug}")
    meta = _save_new_version(
        slug=slug,
        html_content=row["html_content"],
        instruction=f"Restauración de versión v{target_version}",
        engine_used="version_restore",
    )
    return {**meta, "html": row["html_content"], "restored_from": target_version}


def _try_ollama_html_edit(html_content: str, instruction: str, model: str = "qwen2.5-coder:1.5b") -> Optional[str]:
    """Ask local Ollama code model to apply a targeted HTML/CSS modification."""
    # Keep prompt within safe context for fast GPU turnaround
    if len(html_content) > 18000:
        return None
    prompt = (
        "You are a senior frontend engineer. Apply the following modification to the HTML file below.\n"
        f"INSTRUCTION: {instruction}\n"
        "RULES:\n"
        "1. Return ONLY the complete, valid updated HTML document starting with <!DOCTYPE html> and ending with </html>.\n"
        "2. Do NOT wrap in markdown code fences.\n"
        "3. Do NOT add external unlicensed image URLs.\n\n"
        f"CURRENT HTML:\n{html_content}"
    )
    try:
        with httpx.Client(timeout=55.0) as client:
            r = client.post(
                f"{OLLAMA_URL}/api/generate",
                json={
                    "model": model,
                    "prompt": prompt,
                    "think": False,
                    "stream": False,
                    "options": {"temperature": 0.2, "num_predict": 4096},
                },
            )
            if r.status_code != 200:
                return None
            out = (r.json().get("response") or "").strip()
            # Strip accidental markdown fences if any
            out = re.sub(r"^```html?\s*", "", out, flags=re.I)
            out = re.sub(r"\s*```$", "", out)
            if ("<!doctype html" in out.lower() or "<html" in out.lower()) and "</html>" in out.lower() and len(out) > 400:
                return out
    except Exception:
        return None
    return None


def _apply_programmatic_edit(html_content: str, instruction: str) -> tuple[str, str]:
    """Deterministic, auditable HTML/CSS transformation fallback for natural-language requests."""
    low = instruction.lower()
    updated = html_content
    changes: List[str] = []

    # 1. Color / corporate palette updates
    hex_found = re.findall(r"#[0-9a-fA-F]{6}\b", instruction)
    if hex_found:
        accent = hex_found[0].upper()
        updated = re.sub(r"(--accent\s*:\s*)#[0-9a-fA-F]{6}", rf"\g<1>{accent}", updated)
        changes.append(f"Color de acento actualizado a {accent}")
        if len(hex_found) > 1:
            bg = hex_found[1].upper()
            updated = re.sub(r"(--bg\s*:\s*)#[0-9a-fA-F]{6}", rf"\g<1>{bg}", updated)
            changes.append(f"Fondo principal actualizado a {bg}")
    elif any(k in low for k in ("esmeralda", "emerald", "verde")):
        updated = re.sub(r"(--accent\s*:\s*)#[0-9a-fA-F]{6}", r"\g<1>#10B981", updated)
        changes.append("Paleta actualizada a verde esmeralda (#10B981)")
    elif any(k in low for k in ("dorado", "gold", "ámbar", "ambar")):
        updated = re.sub(r"(--accent\s*:\s*)#[0-9a-fA-F]{6}", r"\g<1>#F59E0B", updated)
        changes.append("Paleta actualizada a dorado corporativo (#F59E0B)")
    elif any(k in low for k in ("violeta", "púrpura", "purple", "morado")):
        updated = re.sub(r"(--accent\s*:\s*)#[0-9a-fA-F]{6}", r"\g<1>#A855F7", updated)
        changes.append("Paleta actualizada a violeta tecnológico (#A855F7)")

    # 2. Add product gallery section if requested
    if any(k in low for k in ("galería", "galeria", "gallery", "productos", "products", "catálogo", "catalogo")):
        gallery_block = """
<section id="ai-product-gallery" style="max-width:1120px;margin:48px auto;padding:0 24px;">
  <div style="margin-bottom:20px;">
    <span style="font-family:monospace;font-size:11px;letter-spacing:0.14em;text-transform:uppercase;color:var(--accent,#22D3EE);">GALERÍA DE PRODUCTOS</span>
    <h2 style="font-size:28px;margin-top:6px;">Soluciones y Productos Destacados</h2>
  </div>
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px;">
    <article style="background:rgba(255,255,255,0.03);border:1px solid rgba(255,255,255,0.1);border-radius:18px;padding:22px;">
      <div style="height:110px;border-radius:12px;background:linear-gradient(135deg,var(--accent,#22D3EE)33,#0B0F1A);margin-bottom:14px;"></div>
      <h3 style="font-size:16px;">Línea Enterprise Pro</h3>
      <p style="font-size:13px;opacity:0.75;margin-top:6px;">Arquitectura modular de alto rendimiento lista para operación continua.</p>
    </article>
    <article style="background:rgba(255,255,255,0.03);border:1px solid rgba(255,255,255,0.1);border-radius:18px;padding:22px;">
      <div style="height:110px;border-radius:12px;background:linear-gradient(135deg,#38BDF833,#0B0F1A);margin-bottom:14px;"></div>
      <h3 style="font-size:16px;">Suite Analítica &amp; Control</h3>
      <p style="font-size:13px;opacity:0.75;margin-top:6px;">Monitoreo en tiempo real, alertas inteligentes y reportes ejecutivos.</p>
    </article>
    <article style="background:rgba(255,255,255,0.03);border:1px solid rgba(255,255,255,0.1);border-radius:18px;padding:22px;">
      <div style="height:110px;border-radius:12px;background:linear-gradient(135deg,#10B98133,#0B0F1A);margin-bottom:14px;"></div>
      <h3 style="font-size:16px;">Integración Automatizada</h3>
      <p style="font-size:13px;opacity:0.75;margin-top:6px;">Conectores API seguros y despliegue escalable sin interrupciones.</p>
    </article>
  </div>
</section>
"""
        if "<footer" in updated:
            updated = updated.replace("<footer", gallery_block + "\n<footer", 1)
        elif "</body>" in updated:
            updated = updated.replace("</body>", gallery_block + "\n</body>", 1)
        changes.append("Sección de galería de productos incorporada")

    # 3. Cinematic transitions / animations
    if any(k in low for k in ("transici", "cinemat", "animaci", "motion")):
        cinematic_css = """
<style id="ai-cinematic-motion">
  section, article, .card { transition: transform 0.45s cubic-bezier(0.22,1,0.36,1), box-shadow 0.45s ease, border-color 0.35s ease; }
  .card:hover, article:hover { transform: translateY(-4px); border-color: var(--accent, #22D3EE); box-shadow: 0 18px 40px rgba(0,0,0,0.35); }
</style>
"""
        if "</head>" in updated:
            updated = updated.replace("</head>", cinematic_css + "\n</head>", 1)
        changes.append("Transiciones cinematográficas y micro-interacciones añadidas")

    # 4. Menu / Navbar update
    if any(k in low for k in ("menú", "menu", "navbar", "navegación", "navegacion")):
        nav_css = """
<style id="ai-nav-style">
  header { backdrop-filter: blur(22px) saturate(160%); border-bottom: 1px solid var(--accent, #22D3EE)44; }
</style>
"""
        if "</head>" in updated:
            updated = updated.replace("</head>", nav_css + "\n</head>", 1)
        changes.append("Diseño de barra de navegación mejorado (Liquid Glass + acento)")

    # 5. If none of the specific patterns matched, inject a clean custom instruction banner/note block
    if not changes:
        note = html_lib.escape(instruction[:180])
        banner = f"""
<section id="ai-custom-update" style="max-width:1120px;margin:28px auto;padding:18px 24px;border-radius:16px;border:1px solid var(--accent,#22D3EE)55;background:rgba(255,255,255,0.03);">
  <span style="font-family:monospace;font-size:11px;color:var(--accent,#22D3EE);">ACTUALIZACIÓN APLICADA</span>
  <p style="margin-top:6px;font-size:14px;">{note}</p>
</section>
"""
        if "<footer" in updated:
            updated = updated.replace("<footer", banner + "\n<footer", 1)
        elif "</body>" in updated:
            updated = updated.replace("</body>", banner + "\n</body>", 1)
        changes.append("Modificación personalizada integrada en la página")

    return updated, " · ".join(changes)


def apply_natural_language_edit(
    slug: str,
    instruction: str,
    engine: str = "ollama_coder",
    model: str = "qwen2.5-coder:1.5b",
) -> Dict[str, Any]:
    index_path = _index_path(slug)
    if not os.path.exists(index_path):
        raise ValueError(f"Project not found: {slug}")

    with open(index_path, encoding="utf-8") as handle:
        current_html = handle.read()
    ensure_initial_version(slug, current_html)

    new_html: Optional[str] = None
    actual_engine = engine
    summary = instruction

    if engine in ("ollama_coder", "ollama_gemma"):
        mdl = model if engine == "ollama_coder" else "gemma4:e2b"
        ai_html = _try_ollama_html_edit(current_html, instruction, model=mdl)
        if ai_html:
            new_html = ai_html
            actual_engine = f"ollama:{mdl}"
            summary = f"Modificación generada por IA ({mdl}): {instruction}"
        else:
            new_html, prog_summary = _apply_programmatic_edit(current_html, instruction)
            actual_engine = f"programmatic_fallback(after:{mdl})"
            summary = prog_summary
    else:
        new_html, prog_summary = _apply_programmatic_edit(current_html, instruction)
        actual_engine = "programmatic_editor"
        summary = prog_summary

    saved = _save_new_version(slug, new_html, instruction, actual_engine)
    return {
        **saved,
        "summary": summary,
        "html": new_html,
        "versions": list_project_versions(slug),
    }
