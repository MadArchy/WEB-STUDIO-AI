"""Arranque local: API en 127.0.0.1:8000 y vistas previas en 127.0.0.1:8001."""

from __future__ import annotations

import os
import threading

import uvicorn

from job_worker import start_worker
from preview_server import create_preview_app


def main() -> None:
    requested = os.environ.get("WEB_STUDIO_BIND_HOST", "127.0.0.1")
    if requested != "127.0.0.1":
        raise SystemExit("Web Studio AI solo puede escuchar en 127.0.0.1")
    start_worker()
    preview = threading.Thread(
        target=lambda: uvicorn.run(
            create_preview_app(),
            host="127.0.0.1",
            port=8001,
            log_level="info",
            access_log=False,
        ),
        name="web-studio-previews",
        daemon=True,
    )
    preview.start()
    uvicorn.run("main:app", host="127.0.0.1", port=8000, log_level="info")


if __name__ == "__main__":
    main()
