"""Cola de producción multimedia con pausa, reanudación, reintento y auditoría (Visual Asset Engine 2.0)."""

from __future__ import annotations

import datetime
import json
import os
import time
import uuid
from typing import Any, Callable, Dict, List, Optional

from db import get_conn, init_db
from pathsafe import validate_slug
from visual_engine import probe_hardware

VISUAL_QUEUE_PAUSED = False


def _now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def set_visual_queue_paused(paused: bool) -> Dict[str, Any]:
    global VISUAL_QUEUE_PAUSED
    VISUAL_QUEUE_PAUSED = bool(paused)
    return {"paused": VISUAL_QUEUE_PAUSED}


def is_visual_queue_paused() -> bool:
    return VISUAL_QUEUE_PAUSED


def enqueue_visual_job(
    *,
    project_slug: str,
    prompt_id: str,
    artistic_prompt: str,
    engine_used: str = "visual_asset_engine_v2",
    model_used: str = "hybrid_local_session",
    batch_label: str = "batch_2",
) -> Dict[str, Any]:
    init_db()
    slug = validate_slug(project_slug)
    job_id = f"vjob-{uuid.uuid4().hex[:10]}"
    now = _now()
    conn = get_conn()
    conn.execute(
        """
        INSERT INTO visual_production_jobs (
            id, project_slug, prompt_id, batch_label, status,
            engine_used, model_used, artistic_prompt, files_produced_json,
            duration_ms, hardware_json, error_message, quality_status,
            provenance_and_rights, created_at, updated_at
        ) VALUES (?, ?, ?, ?, 'queued', ?, ?, ?, '[]', 0, '{}', NULL, 'pending_human_review', ?, ?, ?)
        """,
        (
            job_id,
            slug,
            prompt_id,
            batch_label,
            engine_used,
            model_used,
            artistic_prompt,
            "Activos 100% originales generados con autorización local; prompts originales preservados en privado.",
            now,
            now,
        ),
    )
    conn.commit()
    conn.close()
    return get_visual_job(job_id)


def get_visual_job(job_id: str) -> Dict[str, Any]:
    init_db()
    conn = get_conn()
    row = conn.execute("SELECT * FROM visual_production_jobs WHERE id = ?", (job_id,)).fetchone()
    conn.close()
    if not row:
        raise ValueError("Trabajo visual no encontrado")
    return _row_to_dict(row)


def _row_to_dict(row: Any) -> Dict[str, Any]:
    item = dict(row)
    item["files_produced"] = json.loads(item.pop("files_produced_json") or "[]")
    item["hardware"] = json.loads(item.pop("hardware_json") or "{}")
    return item


def update_visual_job(
    job_id: str,
    *,
    status: Optional[str] = None,
    engine_used: Optional[str] = None,
    model_used: Optional[str] = None,
    files_produced: Optional[List[str]] = None,
    duration_ms: Optional[int] = None,
    hardware: Optional[Dict[str, Any]] = None,
    error_message: Optional[str] = None,
    quality_status: Optional[str] = None,
) -> Dict[str, Any]:
    init_db()
    conn = get_conn()
    row = conn.execute("SELECT * FROM visual_production_jobs WHERE id = ?", (job_id,)).fetchone()
    if not row:
        conn.close()
        raise ValueError("Trabajo visual no encontrado")
    cur = dict(row)
    conn.execute(
        """
        UPDATE visual_production_jobs
        SET status = ?,
            engine_used = ?,
            model_used = ?,
            files_produced_json = ?,
            duration_ms = ?,
            hardware_json = ?,
            error_message = ?,
            quality_status = ?,
            updated_at = ?
        WHERE id = ?
        """,
        (
            status if status is not None else cur["status"],
            engine_used if engine_used is not None else cur["engine_used"],
            model_used if model_used is not None else cur["model_used"],
            json.dumps(files_produced, ensure_ascii=False)
            if files_produced is not None
            else cur["files_produced_json"],
            int(duration_ms) if duration_ms is not None else cur["duration_ms"],
            json.dumps(hardware, ensure_ascii=False)
            if hardware is not None
            else cur["hardware_json"],
            error_message if status == "error" else (None if status in ("queued", "running", "completed") else cur["error_message"]),
            quality_status if quality_status is not None else cur["quality_status"],
            _now(),
            job_id,
        ),
    )
    conn.commit()
    conn.close()
    return get_visual_job(job_id)


def retry_visual_job(job_id: str) -> Dict[str, Any]:
    return update_visual_job(job_id, status="queued", error_message=None)


def list_visual_jobs(limit: int = 80) -> Dict[str, Any]:
    init_db()
    conn = get_conn()
    rows = conn.execute(
        "SELECT * FROM visual_production_jobs ORDER BY created_at DESC LIMIT ?",
        (max(1, min(limit, 300)),),
    ).fetchall()
    counts_rows = conn.execute(
        "SELECT status, COUNT(*) AS cnt FROM visual_production_jobs GROUP BY status"
    ).fetchall()
    pending_specs = conn.execute(
        """
        SELECT COUNT(*) FROM visual_specs vs
        WHERE vs.project_slug IS NOT NULL
          AND NOT EXISTS (SELECT 1 FROM visual_assets va WHERE va.project_slug = vs.project_slug)
        """
    ).fetchone()[0]
    conn.close()
    counts = {r["status"]: r["cnt"] for r in counts_rows}
    return {
        "paused": VISUAL_QUEUE_PAUSED,
        "counts": counts,
        "pending_projects_without_assets": pending_specs,
        "items": [_row_to_dict(r) for r in rows],
    }


def run_job_with_handler(
    job_id: str,
    handler: Callable[[Dict[str, Any]], Dict[str, Any]],
) -> Dict[str, Any]:
    """Ejecuta un trabajo visual respetando pausa y registrando telemetría completa."""
    if VISUAL_QUEUE_PAUSED:
        return update_visual_job(job_id, status="paused")

    job = get_visual_job(job_id)
    hw_before = probe_hardware()
    update_visual_job(job_id, status="running", hardware={"before": hw_before.get("gpu", {}), "ram_free_mb": hw_before.get("ram_free_mb")})
    t0 = time.perf_counter()
    try:
        outcome = handler(job)
        elapsed_ms = round((time.perf_counter() - t0) * 1000)
        hw_after = probe_hardware()
        return update_visual_job(
            job_id,
            status="completed",
            engine_used=outcome.get("engine_used") or job["engine_used"],
            model_used=outcome.get("model_used") or job["model_used"],
            files_produced=outcome.get("files_produced") or [],
            duration_ms=elapsed_ms,
            hardware={
                "gpu_model": (hw_after.get("gpu") or {}).get("model"),
                "vram_used_mb_before": (hw_before.get("gpu") or {}).get("vram_used_mb"),
                "vram_used_mb_after": (hw_after.get("gpu") or {}).get("vram_used_mb"),
                "ram_free_mb_after": hw_after.get("ram_free_mb"),
            },
            quality_status="pending_human_review",
        )
    except Exception as exc:
        elapsed_ms = round((time.perf_counter() - t0) * 1000)
        return update_visual_job(
            job_id,
            status="error",
            duration_ms=elapsed_ms,
            error_message=str(exc)[:400],
        )


def enqueue_next_pending_batch(limit: int = 5, batch_label: str = "progressive_queue") -> Dict[str, Any]:
    """Encola los siguientes proyectos prioritarios pendientes sin activos aún."""
    init_db()
    conn = get_conn()
    rows = conn.execute(
        """
        SELECT vs.prompt_id, vs.project_slug, vs.priority_tier, vs.spec_json
        FROM visual_specs vs
        WHERE vs.project_slug IS NOT NULL
          AND NOT EXISTS (SELECT 1 FROM visual_assets va WHERE va.project_slug = vs.project_slug)
          AND NOT EXISTS (SELECT 1 FROM visual_production_jobs vj WHERE vj.project_slug = vs.project_slug AND vj.status IN ('queued','running'))
        ORDER BY
          CASE vs.priority_tier
            WHEN 'P1_specialized_media' THEN 1
            WHEN 'P2_human_review' THEN 2
            WHEN 'P2_high_visual_impact' THEN 3
            ELSE 4
          END,
          vs.project_slug ASC
        LIMIT ?
        """,
        (max(1, min(limit, 20)),),
    ).fetchall()
    conn.close()

    created: List[Dict[str, Any]] = []
    for r in rows:
        spec = json.loads(r["spec_json"] or "{}")
        prompt_desc = f"{spec.get('name', r['project_slug'])} — {spec.get('lighting_type', '')} · {', '.join(spec.get('materials') or [])}"
        created.append(
            enqueue_visual_job(
                project_slug=r["project_slug"],
                prompt_id=r["prompt_id"],
                artistic_prompt=prompt_desc,
                batch_label=batch_label,
            )
        )
    return {"enqueued_count": len(created), "jobs": created}
