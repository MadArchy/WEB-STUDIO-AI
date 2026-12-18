"""Trabajador de la cola de producción, fuera del ciclo de la petición HTTP."""

from __future__ import annotations

import os
import threading
from typing import Any, Dict, Optional

from db import get_conn, init_db
from production import QUEUE_PAUSED, process_queued_jobs

_stop = threading.Event()
_thread: Optional[threading.Thread] = None
_lock = threading.Lock()


def recover_inflight_jobs() -> int:
    """Devuelve a la cola los trabajos que quedaron a medias tras un cierre."""
    init_db()
    conn = get_conn()
    cur = conn.execute(
        """
        UPDATE generation_jobs
        SET status = 'queued', error_message = NULL
        WHERE status IN ('generating', 'compiling', 'validating')
        """
    )
    conn.commit()
    moved = cur.rowcount if cur.rowcount is not None else 0
    conn.close()
    return moved


def worker_status() -> Dict[str, Any]:
    alive = _thread is not None and _thread.is_alive()
    return {
        "running": alive and not _stop.is_set(),
        "paused": QUEUE_PAUSED,
        "mode": "background",
    }


def request_processing() -> Dict[str, Any]:
    """Confirma que la cola sigue a cargo del trabajador. No ejecuta Chrome."""
    return {"accepted": True, **worker_status()}


def _loop() -> None:
    while not _stop.is_set():
        if not QUEUE_PAUSED:
            try:
                process_queued_jobs(max_jobs=1)
            except Exception:
                pass
        _stop.wait(0.5)


def start_worker() -> Dict[str, Any]:
    global _thread
    if os.environ.get("WEB_STUDIO_DISABLE_WORKER") == "1":
        return {"running": False, "paused": QUEUE_PAUSED, "mode": "disabled"}
    with _lock:
        if _thread is not None and _thread.is_alive():
            return worker_status()
        recover_inflight_jobs()
        _stop.clear()
        _thread = threading.Thread(target=_loop, name="web-studio-job-worker", daemon=True)
        _thread.start()
    return worker_status()


def stop_worker() -> None:
    _stop.set()
