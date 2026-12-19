"""Origen separado para HTML generado. No tiene API, cookies ni secreto de operador."""

from __future__ import annotations

import mimetypes
import os

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import FileResponse, JSONResponse, Response

from db import GENERATED_DIR
from pathsafe import PathRejected, safe_join, validate_slug

PREVIEW_CSP = (
    "default-src 'none'; "
    "script-src 'self' 'unsafe-inline'; "
    "style-src 'self' 'unsafe-inline'; "
    "img-src 'self' data: blob:; "
    "media-src 'self'; "
    "font-src 'self' data:; "
    "connect-src 'none'; "
    "form-action 'none'; "
    "base-uri 'none'; "
    "frame-ancestors http://127.0.0.1:5174 http://localhost:5174"
)

mimetypes.add_type("font/woff2", ".woff2")
mimetypes.add_type("font/woff", ".woff")
mimetypes.add_type("image/webp", ".webp")
mimetypes.add_type("video/mp4", ".mp4")
mimetypes.add_type("video/webm", ".webm")
mimetypes.add_type("model/gltf-binary", ".glb")
mimetypes.add_type("model/gltf+json", ".gltf")

_LOCAL_CLIENTS = {"127.0.0.1", "::1"}


def _client_allowed(request: Request) -> bool:
    host = request.client.host if request.client else ""
    if host in _LOCAL_CLIENTS:
        return True
    return host == "testclient" and os.environ.get("WEB_STUDIO_ALLOW_TESTCLIENT") == "1"


def create_preview_app() -> FastAPI:
    app = FastAPI(title="Web Studio AI Previews", docs_url=None, redoc_url=None, openapi_url=None)

    @app.middleware("http")
    async def isolate(request: Request, call_next):
        if not _client_allowed(request):
            return JSONResponse({"detail": "Solo localhost"}, status_code=403)
        if request.method not in ("GET", "HEAD"):
            return JSONResponse({"detail": "Método no permitido"}, status_code=405)
        if request.url.path.startswith("/api"):
            return JSONResponse({"detail": "Este origen no expone la API"}, status_code=404)
        response: Response = await call_next(request)
        response.headers["Content-Security-Policy"] = PREVIEW_CSP
        response.headers["Referrer-Policy"] = "no-referrer"
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["Cross-Origin-Resource-Policy"] = "cross-origin"
        response.headers["Cache-Control"] = "no-store"
        if "set-cookie" in response.headers:
            del response.headers["set-cookie"]
        return response

    @app.get("/favicon.ico")
    def no_favicon():
        return Response(status_code=204)

    @app.get("/p/{slug}/{asset_path:path}")
    def preview_asset(slug: str, asset_path: str):
        try:
            validate_slug(slug)
            segments = [part for part in asset_path.split("/") if part]
            if not segments:
                raise PathRejected("Ruta vacía")
            target = safe_join(GENERATED_DIR, slug, *segments)
        except PathRejected as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc
        if not os.path.isfile(target):
            raise HTTPException(status_code=404, detail="Archivo no encontrado")
        media = mimetypes.guess_type(target)[0] or "application/octet-stream"
        return FileResponse(target, media_type=media)

    return app
