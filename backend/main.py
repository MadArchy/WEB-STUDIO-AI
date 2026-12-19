import base64
import concurrent.futures
import io
import json
import os
import zipfile
from contextlib import asynccontextmanager
from typing import Any, Dict, List, Optional

from fastapi import FastAPI, HTTPException, Query, Request, Response
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from ingestion import (
    INGEST_TIMEOUT_SECONDS,
    MAX_FILE_BYTES,
    assert_ingest_budget,
    extract_text_from_file,
    structure_corporate_content,
)
from job_worker import request_processing, start_worker, stop_worker
from operator_auth import (
    close_session,
    cookie_name,
    open_session,
    session_alive,
    token_matches,
)
from pathsafe import PathRejected, contained_files, project_dir, project_file, validate_slug

from ai_editor import (
    apply_natural_language_edit,
    ensure_initial_version,
    list_project_versions,
    restore_project_version,
)
from ai_providers import (
    enhance_project_with_external_ai,
    generate_image_with_external_ai,
    list_providers,
    save_provider_config,
    test_provider_connection,
)
from db import THUMBNAILS_DIR, get_conn, init_db
from design_composer import (
    analyze_compatibility,
    apply_visual_editor_update,
    build_composed_project,
    extract_components_from_project,
)
from modular_generator import generate_modular_project
from generator import (
    build_standalone_site_html,
    check_ollama_status,
    generate_five_category_demos,
    register_generated_project,
    slugify,
    try_ollama_copy_enrichment,
)
from indexer import index_all_prompts
from production import (
    enqueue_job,
    list_jobs,
    pause_queue,
    resume_queue,
    retry_job,
    schedule_job,
)
from recommender import ensure_embeddings_indexed, recommend_designs
from content_safety import ContentRejected
from visual_engine import (
    analyze_all_prompts,
    get_project_visual_bundle,
    list_reusable_assets,
    probe_hardware,
    regenerate_visual_asset,
    replace_image_asset,
    update_asset_quality_status,
    update_visual_specification,
)
from media_adapters import probe_all_adapters
from visual_queue import (
    enqueue_next_pending_batch,
    list_visual_jobs,
    retry_visual_job,
    set_visual_queue_paused,
)

ALLOWED_ORIGINS = [
    "http://127.0.0.1:5174",
    "http://localhost:5174",
    "http://127.0.0.1:8000",
    "http://localhost:8000",
]
_PUBLIC_API = {"/api/auth/login", "/api/auth/logout", "/api/auth/session", "/api/live"}
_INGEST_POOL: concurrent.futures.ThreadPoolExecutor | None = None


def _ingest_pool() -> concurrent.futures.ThreadPoolExecutor:
    global _INGEST_POOL
    if _INGEST_POOL is None or getattr(_INGEST_POOL, "_shutdown", False):
        _INGEST_POOL = concurrent.futures.ThreadPoolExecutor(max_workers=2, thread_name_prefix="ingest")
    return _INGEST_POOL


@asynccontextmanager
async def lifespan(_app: FastAPI):
    init_db()
    if os.environ.get("WEB_STUDIO_SKIP_BOOTSTRAP") != "1":
        conn = get_conn()
        cnt = conn.execute("SELECT COUNT(*) FROM prompts").fetchone()[0]
        proj_cnt = conn.execute("SELECT COUNT(*) FROM projects").fetchone()[0]
        conn.close()
        if cnt == 0:
            index_all_prompts()
        if proj_cnt == 0:
            generate_five_category_demos()
        from operator_auth import operator_token
        operator_token()
    start_worker()
    yield
    stop_worker()


app = FastAPI(title="Web Studio AI — Local Engine", version="1.0.0-rc1", lifespan=lifespan)

app.mount("/thumbnails", StaticFiles(directory=THUMBNAILS_DIR), name="thumbnails")


@app.middleware("http")
async def local_guard(request: Request, call_next):
    if request.method == "OPTIONS":
        return await call_next(request)
    client = request.client.host if request.client else ""
    allow_test = os.environ.get("WEB_STUDIO_ALLOW_TESTCLIENT") == "1"
    if client not in {"127.0.0.1", "::1"} and not (allow_test and client == "testclient"):
        return JSONResponse({"detail": "Solo localhost"}, status_code=403)
    host = request.headers.get("host", "").split(":")[0].lower()
    allowed_hosts = {"127.0.0.1", "localhost"}
    if allow_test:
        allowed_hosts.add("testserver")
    if host not in allowed_hosts:
        return JSONResponse({"detail": "Host no permitido"}, status_code=403)
    origin = request.headers.get("origin")
    if origin and origin not in ALLOWED_ORIGINS:
        return JSONResponse({"detail": "Origen no permitido"}, status_code=403)
    if request.headers.get("sec-fetch-site") == "cross-site":
        return JSONResponse({"detail": "Solicitud cruzada rechazada"}, status_code=403)
    path = request.url.path
    if path == "/previews" or path.startswith("/previews/"):
        return JSONResponse({"detail": "Las vistas previas no se sirven desde la API"}, status_code=404)
    needs_auth = path.startswith("/api/") or path.startswith("/thumbnails")
    if needs_auth and path not in _PUBLIC_API:
        if not session_alive(request.cookies.get(cookie_name())):
            return JSONResponse({"detail": "Autenticación requerida"}, status_code=401)
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Referrer-Policy"] = "no-referrer"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Cache-Control"] = "no-store"
    return response


app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["Content-Type"],
)


def row_to_prompt(row) -> Dict[str, Any]:
    keys = row.keys()
    return {
        "id": row["id"],
        "name": row["name"],
        "collection": row["collection"],
        "category": row["category"],
        "resource_type": row["resource_type"] if "resource_type" in keys else "Sitio completo",
        "content_hash": row["content_hash"] if "content_hash" in keys else "",
        "duplicate_of": row["duplicate_of"] if "duplicate_of" in keys else None,
        "all_categories": json.loads(row["all_categories_json"]),
        "source_file": row["source_file"],
        "source_url": row["source_url"],
        "prompt_length": row["prompt_length"],
        "description": row["description"],
        "technologies": json.loads(row["technologies_json"]),
        "visual_components": json.loads(row["visual_components_json"]),
        "colors": json.loads(row["colors_json"]),
        "typography": json.loads(row["typography_json"]),
        "style": json.loads(row["style_json"]),
        "animations": json.loads(row["animations_json"]),
        "dependencies": json.loads(row["dependencies_json"]),
        "generation_status": row["generation_status"],
        "quality_status": row["quality_status"] if "quality_status" in keys else "pending",
        "provenance_and_rights": row["provenance_and_rights"],
        "preview_slug": row["preview_slug"],
        "thumbnail_url": row["thumbnail_url"],
    }


def row_to_project(row) -> Dict[str, Any]:
    keys = row.keys()
    return {
        "slug": row["slug"],
        "name": row["name"],
        "project_type": row["project_type"],
        "industry": row["industry"],
        "source_prompt_id": row["source_prompt_id"],
        "references": json.loads(row["references_json"]),
        "company_brief": json.loads(row["company_brief_json"]),
        "engine_used": row["engine_used"],
        "generation_mode": row["generation_mode"] if "generation_mode" in keys else "programmatic_composition",
        "quality_status": row["quality_status"] if "quality_status" in keys else "technically_approved",
        "version": row["version"] if "version" in keys else 1,
        "validation": json.loads(row["validation_json"]) if "validation_json" in keys and row["validation_json"] else {},
        "preview_url": row["preview_url"],
        "thumbnail_url": row["thumbnail_url"],
        "created_at": row["created_at"],
        "updated_at": row["updated_at"],
    }


class LoginRequest(BaseModel):
    token: str = Field(..., min_length=8, max_length=200)


@app.get("/api/live")
def live():
    return {"status": "ok", "service": "web-studio-ai"}


@app.get("/api/auth/session")
def auth_session(request: Request):
    return {"authenticated": session_alive(request.cookies.get(cookie_name()))}


@app.post("/api/auth/login")
def auth_login(body: LoginRequest, response: Response):
    if not token_matches(body.token):
        raise HTTPException(status_code=401, detail="Credenciales no válidas")
    response.set_cookie(
        cookie_name(),
        open_session(),
        httponly=True,
        samesite="strict",
        path="/",
        max_age=12 * 60 * 60,
    )
    return {"authenticated": True}


@app.post("/api/auth/logout")
def auth_logout(request: Request, response: Response):
    close_session(request.cookies.get(cookie_name()))
    response.delete_cookie(cookie_name(), path="/")
    return {"authenticated": False}


@app.get("/api/health")
async def health():
    conn = get_conn()
    total_prompts = conn.execute("SELECT COUNT(*) FROM prompts").fetchone()[0]
    generated_prompts = conn.execute("SELECT COUNT(*) FROM prompts WHERE generation_status='generated'").fetchone()[0]
    duplicates_count = conn.execute("SELECT COUNT(*) FROM prompts WHERE duplicate_of IS NOT NULL").fetchone()[0]
    total_projects = conn.execute("SELECT COUNT(*) FROM projects").fetchone()[0]
    embeddings_count = conn.execute("SELECT COUNT(*) FROM prompt_embeddings").fetchone()[0]
    cats = [
        {"category": r["category"], "count": r["c"]}
        for r in conn.execute("SELECT category, COUNT(*) AS c FROM prompts GROUP BY category ORDER BY c DESC")
    ]
    rtypes = [
        {"resource_type": r["resource_type"], "count": r["c"]}
        for r in conn.execute("SELECT resource_type, COUNT(*) AS c FROM prompts GROUP BY resource_type ORDER BY c DESC")
    ]
    conn.close()
    ollama = await check_ollama_status()
    return {
        "status": "ok",
        "total_prompts": total_prompts,
        "generated_prompts": generated_prompts,
        "duplicates_count": duplicates_count,
        "total_projects": total_projects,
        "embeddings_count": embeddings_count,
        "categories": cats,
        "resource_types": rtypes,
        "ollama": ollama,
    }


@app.post("/api/reindex")
def reindex():
    return index_all_prompts()


@app.get("/api/prompts")
def list_prompts(
    q: Optional[str] = Query(default=None),
    category: Optional[str] = Query(default=None),
    resource_type: Optional[str] = Query(default=None),
    collection: Optional[str] = Query(default=None),
    technology: Optional[str] = Query(default=None),
    status: Optional[str] = Query(default=None),
    hide_duplicates: bool = Query(default=False),
    limit: int = Query(default=60, ge=1, le=500),
    offset: int = Query(default=0, ge=0),
):
    conn = get_conn()
    clauses = []
    params: List[Any] = []
    if q:
        like = f"%{q.strip()}%"
        clauses.append("(name LIKE ? OR description LIKE ? OR category LIKE ? OR resource_type LIKE ? OR technologies_json LIKE ? OR style_json LIKE ?)")
        params.extend([like, like, like, like, like, like])
    if category and category != "all":
        clauses.append("category = ?")
        params.append(category)
    if resource_type and resource_type != "all":
        clauses.append("resource_type = ?")
        params.append(resource_type)
    if collection and collection != "all":
        clauses.append("collection = ?")
        params.append(collection)
    if technology and technology != "all":
        clauses.append("technologies_json LIKE ?")
        params.append(f'%"{technology}"%')
    if status and status != "all":
        clauses.append("generation_status = ?")
        params.append(status)
    if hide_duplicates:
        clauses.append("duplicate_of IS NULL")

    where = f"WHERE {' AND '.join(clauses)}" if clauses else ""
    total = conn.execute(f"SELECT COUNT(*) FROM prompts {where}", params).fetchone()[0]
    rows = conn.execute(
        f"""
        SELECT * FROM prompts {where}
        ORDER BY CASE WHEN generation_status = 'generated' THEN 0 ELSE 1 END, name ASC
        LIMIT ? OFFSET ?
        """,
        params + [limit, offset],
    ).fetchall()
    conn.close()
    return {"total": total, "items": [row_to_prompt(r) for r in rows]}


@app.get("/api/prompts/{prompt_id}")
def get_prompt(prompt_id: str):
    conn = get_conn()
    row = conn.execute("SELECT * FROM prompts WHERE id = ?", (prompt_id,)).fetchone()
    conn.close()
    if not row:
        raise HTTPException(status_code=404, detail="Prompt not found")
    return row_to_prompt(row)


@app.get("/api/projects")
def list_projects():
    conn = get_conn()
    rows = conn.execute("SELECT * FROM projects ORDER BY updated_at DESC").fetchall()
    conn.close()
    return {"items": [row_to_project(r) for r in rows]}


class ReferenceSelection(BaseModel):
    prompt_id: str
    traits: List[str] = Field(default_factory=lambda: ["cover", "overall_style"])


class UploadedDocument(BaseModel):
    filename: str
    content: str


class ComposeProjectRequest(BaseModel):
    company_name: str = Field(..., min_length=2, max_length=100)
    industry: str = Field(..., min_length=2, max_length=80)
    tagline: str = Field(default="", max_length=140)
    description: str = Field(..., min_length=10, max_length=2000)
    services: List[str] = Field(default_factory=list)
    contact_email: str = Field(default="contacto@empresa.com", max_length=120)
    contact_phone: str = Field(default="+57 300 000 0000", max_length=40)
    primary_color: str = Field(default="#05060A", max_length=16)
    accent_color: str = Field(default="#22D3EE", max_length=16)
    language: str = Field(default="es")
    engine: str = Field(default="antigravity_local")
    ollama_model: Optional[str] = None
    references: List[ReferenceSelection] = Field(default_factory=list, max_length=5)
    documents: List[UploadedDocument] = Field(default_factory=list, max_length=5)


@app.post("/api/projects/compose")
async def compose_project(req: ComposeProjectRequest):
    conn = get_conn()
    enriched_refs = []
    for ref in req.references[:5]:
        row = conn.execute("SELECT * FROM prompts WHERE id = ?", (ref.prompt_id,)).fetchone()
        if row:
            enriched_refs.append(
                {
                    "prompt_id": row["id"],
                    "name": row["name"],
                    "category": row["category"],
                    "traits": ref.traits or ["overall_style"],
                    "colors": json.loads(row["colors_json"]),
                    "style": json.loads(row["style_json"]),
                    "animations": json.loads(row["animations_json"]),
                }
            )
    conn.close()

    # Extract concise highlights from uploaded company documents (.txt, .md, .json, .csv)
    doc_highlights: List[str] = []
    for doc in req.documents[:5]:
        lines = [ln.strip(" -#*\t") for ln in doc.content.splitlines() if len(ln.strip()) > 12]
        for ln in lines[:3]:
            doc_highlights.append(f"[{doc.filename}] {ln[:160]}")

    tagline = req.tagline.strip() or f"{req.company_name} — Innovación en {req.industry}"
    engine_used = "antigravity_local"

    if req.engine == "ollama" and req.ollama_model:
        ollama_tag = await try_ollama_copy_enrichment(
            req.ollama_model, req.company_name, req.industry, req.description, req.language
        )
        if ollama_tag:
            tagline = ollama_tag
            engine_used = f"ollama:{req.ollama_model}+antigravity_local"

    variant = "hex"
    if any(k in req.industry.lower() for k in ("salud", "health", "bio", "clinic")):
        variant = "helix"
    elif any(k in req.industry.lower() for k in ("inmob", "real estate", "arquit")):
        variant = "rain"

    slug = slugify(f"custom-{req.company_name}")
    html_content = build_standalone_site_html(
        brand_name=req.company_name,
        industry=req.industry,
        tagline=tagline,
        description=req.description,
        services=req.services,
        accent=req.accent_color,
        bg=req.primary_color,
        surface="#0B0F1A",
        theme_variant=variant,
        contact_email=req.contact_email,
        contact_phone=req.contact_phone,
        language=req.language,
        selected_references=enriched_refs,
        document_highlights=doc_highlights,
    )

    ref_lines = "\n".join(
        f"- **{r['name']}** (`{r['prompt_id']}` · {r['category']}): aprovechar `{', '.join(r['traits'])}`"
        for r in enriched_refs
    ) or "- Sin referencias seleccionadas (arquitectura base VANTIX / Web Studio AI)."

    doc_lines = "\n".join(f"- {h}" for h in doc_highlights) or "- Sin documentos adjuntos."

    spec_md = f"""# Especificación Unificada — {req.company_name}

## 1. Información Empresarial
- **Empresa:** {req.company_name}
- **Industria:** {req.industry}
- **Titular / Tagline:** {tagline}
- **Idioma:** {req.language.upper()}
- **Contacto:** {req.contact_email} · {req.contact_phone}
- **Paleta:** Fondo `{req.primary_color}` · Acento `{req.accent_color}`

## 2. Descripción y Servicios
{req.description}

**Servicios principales:**
{chr(10).join(f'- {s}' for s in req.services) if req.services else '- Servicios corporativos a medida'}

## 3. Documentos Corporativos Incorporados
{doc_lines}

## 4. Referencias Visuales Seleccionadas (máx. 5)
{ref_lines}

## 5. Política de Privacidad y Recursos
- Los prompts originales de la biblioteca permanecen privados en entorno local.
- El proyecto generado no incorpora medios externos sin licencia (`0` hotlinks a terceros).
"""

    ag_prompt = (
        f"Genera una web moderna responsive en HTML/CSS/JS o React+Tailwind para '{req.company_name}' ({req.industry}). "
        f"Tagline: '{tagline}'. Idioma: {req.language.upper()}. Paleta: fondo {req.primary_color}, acento {req.accent_color}. "
        f"Servicios: {', '.join(req.services)}. "
        f"Referencias de diseño (solo arquitectura/estilo, sin copiar activos externos): "
        + "; ".join(f"{r['name']} ({', '.join(r['traits'])})" for r in enriched_refs)
    )

    meta = register_generated_project(
        slug=slug,
        name=req.company_name,
        project_type="custom_company",
        industry=req.industry,
        html_content=html_content,
        spec_markdown=spec_md,
        antigravity_prompt=ag_prompt,
        references=enriched_refs,
        company_brief=req.model_dump(exclude={"documents"}),
        engine_used=engine_used,
    )
    return {
        "project": meta,
        "specification_markdown": spec_md,
        "antigravity_prompt": ag_prompt,
    }


class UpdateCodeRequest(BaseModel):
    html: str = Field(..., min_length=20)


class ImportProjectRequest(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    industry: str = Field(default="Importado", max_length=80)
    html: str = Field(..., min_length=20)


def _project_html_path(slug: str) -> str:
    try:
        return project_file(validate_slug(slug), "index.html")
    except PathRejected as exc:
        raise HTTPException(status_code=400, detail="Identificador de proyecto rechazado") from exc


@app.get("/api/projects/{slug}/code")
def get_project_code(slug: str):
    index_path = _project_html_path(slug)
    spec_path = project_file(slug, "SPECIFICATION.md")
    prompt_path = project_file(slug, "ANTIGRAVITY_PROMPT.md")
    if not os.path.isfile(index_path):
        raise HTTPException(status_code=404, detail="Project not found")
    with open(index_path, encoding="utf-8") as handle:
        html = handle.read()
    specification = ""
    antigravity_prompt = ""
    if os.path.isfile(spec_path):
        with open(spec_path, encoding="utf-8") as handle:
            specification = handle.read()
    if os.path.isfile(prompt_path):
        with open(prompt_path, encoding="utf-8") as handle:
            antigravity_prompt = handle.read()
    return {
        "slug": slug,
        "html": html,
        "specification": specification,
        "antigravity_prompt": antigravity_prompt,
    }


@app.put("/api/projects/{slug}/code")
def update_project_code(slug: str, req: UpdateCodeRequest):
    index_path = _project_html_path(slug)
    if not os.path.isfile(index_path):
        raise HTTPException(status_code=404, detail="Project not found")
    with open(index_path, encoding="utf-8") as handle:
        current_html = handle.read()
    ensure_initial_version(slug, current_html)
    with open(index_path, "w", encoding="utf-8") as f:
        f.write(req.html)
    from ai_editor import _save_new_version
    ver = _save_new_version(slug, req.html, "Edición manual en editor de código", "manual_code_edit")
    return {"ok": True, "slug": slug, "bytes": len(req.html), "version": ver["version"]}


@app.post("/api/projects/import")
def import_project(req: ImportProjectRequest):
    slug = slugify(f"imported-{req.name}")
    meta = register_generated_project(
        slug=slug,
        name=req.name,
        project_type="imported",
        industry=req.industry,
        html_content=req.html,
        spec_markdown=f"# Proyecto Importado — {req.name}\n\nImportado manualmente a Web Studio AI.",
        antigravity_prompt=f"Proyecto importado: {req.name}",
        references=[],
        company_brief={"company_name": req.name, "industry": req.industry},
        engine_used="manual_import",
    )
    return {"project": meta}


@app.get("/api/projects/{slug}/export")
def export_project_zip(slug: str):
    try:
        proj_dir = project_dir(validate_slug(slug))
    except PathRejected as exc:
        raise HTTPException(status_code=400, detail="Identificador de proyecto rechazado") from exc
    if not os.path.isdir(proj_dir):
        raise HTTPException(status_code=404, detail="Project not found")
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zf:
        for rel, fpath in contained_files(proj_dir):
            zf.write(fpath, arcname=f"{slug}/{rel}")
    buf.seek(0)
    return StreamingResponse(
        buf,
        media_type="application/zip",
        headers={"Content-Disposition": f'attachment; filename="{slug}.zip"'},
    )


# ==================== PHASE 02: PRODUCTION ENGINE & RECOMMENDER ====================

class EnqueueJobRequest(BaseModel):
    prompt_id: str
    generation_mode: str = Field(default="programmatic_composition")
    force: bool = False
    run_now: bool = False


class ProcessQueueRequest(BaseModel):
    max_jobs: int = Field(default=10, ge=1, le=50)


class RecommendationRequest(BaseModel):
    description: str = Field(..., min_length=5, max_length=2000)
    sector: str = Field(..., min_length=2, max_length=100)
    target_audience: str = Field(default="", max_length=200)
    visual_identity: str = Field(default="", max_length=200)
    required_features: List[str] = Field(default_factory=list)
    technologies: List[str] = Field(default_factory=list)
    animation_preference: str = Field(default="", max_length=120)
    exclude_ids: List[str] = Field(default_factory=list)
    scope: str = Field(default="all")
    top_k: int = Field(default=5, ge=1, le=10)


@app.get("/api/jobs")
def api_list_jobs(limit: int = Query(default=50, ge=1, le=200)):
    return list_jobs(limit=limit)


@app.post("/api/jobs/enqueue")
def api_enqueue_job(req: EnqueueJobRequest):
    try:
        res = enqueue_job(req.prompt_id, generation_mode=req.generation_mode, force=req.force)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    if not res.get("skipped") and req.run_now:
        res["accepted"] = True
        res["deferred"] = True
    return res


@app.post("/api/jobs/process")
def api_process_jobs(req: ProcessQueueRequest):
    payload = request_processing()
    payload["max_jobs"] = req.max_jobs
    return payload


@app.post("/api/jobs/pause")
def api_pause_jobs():
    return pause_queue()


@app.post("/api/jobs/resume")
def api_resume_jobs():
    return resume_queue()


@app.post("/api/jobs/{job_id}/retry")
def api_retry_job(job_id: str):
    try:
        return {"job": retry_job(job_id)}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@app.post("/api/jobs/{job_id}/run")
def api_run_job(job_id: str):
    try:
        return {"accepted": True, "job": schedule_job(job_id)}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@app.post("/api/embeddings/index")
def api_index_embeddings():
    return ensure_embeddings_indexed()


@app.post("/api/recommendations")
def api_recommendations(req: RecommendationRequest):
    return recommend_designs(
        description=req.description,
        sector=req.sector,
        target_audience=req.target_audience,
        visual_identity=req.visual_identity,
        required_features=req.required_features,
        technologies=req.technologies,
        animation_preference=req.animation_preference,
        exclude_ids=req.exclude_ids,
        scope=req.scope,
        top_k=req.top_k,
    )


# ==================== PHASE 03: SMART INGESTION & AI EDITOR + VERSIONS ====================

class IngestFileItem(BaseModel):
    filename: str
    content_base64: str


class IngestAnalyzeRequest(BaseModel):
    files: List[IngestFileItem] = Field(..., min_length=1, max_length=8)


class AiEditRequest(BaseModel):
    instruction: str = Field(..., min_length=4, max_length=1000)
    engine: str = Field(default="ollama_coder")
    model: str = Field(default="qwen2.5-coder:7b")


@app.post("/api/ingest/analyze")
def api_ingest_analyze(req: IngestAnalyzeRequest):
    decoded = []
    for item in req.files:
        safe_name = os.path.basename(item.filename)
        if len(item.content_base64) > int(MAX_FILE_BYTES * 1.4) + 1024:
            raise HTTPException(status_code=413, detail=f"{safe_name}: supera el límite por archivo")
        try:
            raw = base64.b64decode(item.content_base64, validate=True)
        except Exception as exc:
            raise HTTPException(status_code=400, detail=f"{safe_name}: contenido no válido") from exc
        decoded.append((safe_name, raw))
    try:
        assert_ingest_budget(decoded)
    except ValueError as exc:
        raise HTTPException(status_code=413, detail=str(exc)) from exc
    extracted = []
    for name, raw in decoded:
        future = _ingest_pool().submit(extract_text_from_file, name, raw)
        try:
            extracted.append(future.result(timeout=INGEST_TIMEOUT_SECONDS))
        except concurrent.futures.TimeoutError as exc:
            raise HTTPException(status_code=408, detail=f"{name}: tiempo máximo de procesamiento agotado") from exc
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
    return structure_corporate_content(extracted)


@app.get("/api/projects/{slug}/versions")
def api_project_versions(slug: str):
    return {"slug": slug, "versions": list_project_versions(slug)}


@app.post("/api/projects/{slug}/ai-edit")
def api_project_ai_edit(slug: str, req: AiEditRequest):
    try:
        return apply_natural_language_edit(
            slug=slug,
            instruction=req.instruction,
            engine=req.engine,
            model=req.model,
        )
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc))


@app.post("/api/projects/{slug}/versions/{version}/restore")
def api_restore_version(slug: str, version: int):
    try:
        return restore_project_version(slug, version)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc))


# ==================== PHASE 04: MODULAR 10-COMPONENT GENERATION ====================

class ModularProjectRequest(BaseModel):
    company_name: str
    tagline: str
    sector: str
    short_description: str
    long_description: str
    services: List[Dict[str, str]]
    sectors: List[Dict[str, str]]
    differentiators: List[Dict[str, str]]
    publications: List[Dict[str, str]]
    references: List[Dict[str, Any]] = Field(default_factory=list)
    palette: Dict[str, str] = Field(default_factory=dict)
    contact_policy_note: str = ""
    official_contact_confirmed: bool = False
    ai_model: str = "gemma4:e2b"


@app.post("/api/projects/compose-modular")
def api_compose_modular(req: ModularProjectRequest):
    return generate_modular_project(**req.model_dump())


@app.get("/api/projects/{slug}/manifest")
def api_project_manifest(slug: str):
    try:
        mpath = project_file(validate_slug(slug), "GENERATIVE_MANIFEST.json")
    except PathRejected as exc:
        raise HTTPException(status_code=400, detail="Identificador de proyecto rechazado") from exc
    if not os.path.isfile(mpath):
        raise HTTPException(status_code=404, detail="Generative manifest not found")
    with open(mpath, encoding="utf-8") as handle:
        return json.loads(handle.read())


# ==================== PHASE 07: DESIGN COMPOSER ====================

class ComposerCompatRequest(BaseModel):
    reference_slugs: List[str] = Field(..., min_length=1, max_length=5)
    component_map: Dict[str, str] = Field(default_factory=dict)


class ComposerBuildRequest(BaseModel):
    reference_slugs: List[str] = Field(..., min_length=1, max_length=5)
    component_map: Dict[str, str] = Field(default_factory=dict)
    company_name: str = Field(..., min_length=2, max_length=120)
    tagline: str = Field(..., min_length=2, max_length=180)
    sector: str = Field(..., min_length=2, max_length=100)
    description: str = Field(..., min_length=10, max_length=2000)
    services: List[str] = Field(default_factory=list)
    products: List[str] = Field(default_factory=list)
    cta_label: str = Field(default="Solicitar Propuesta", max_length=60)
    cta_href: str = Field(default="#contacto", max_length=160)
    logo_data_uri: str = Field(default="")
    contact_email: str = Field(default="")
    contact_phone: str = Field(default="")
    missing_fields: List[str] = Field(default_factory=list)
    visual_overrides: Dict[str, Any] = Field(default_factory=dict)


class VisualEditorUpdateRequest(BaseModel):
    company_name: Optional[str] = None
    tagline: Optional[str] = None
    description: Optional[str] = None
    cta_label: Optional[str] = None
    cta_href: Optional[str] = None
    logo_data_uri: Optional[str] = None
    section_order: Optional[List[str]] = None
    animation_level: Optional[str] = None
    tokens: Optional[Dict[str, Any]] = None
    change_summary: Optional[str] = None


@app.get("/api/composer/inspect/{slug}")
def api_composer_inspect(slug: str):
    try:
        return extract_components_from_project(slug)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc))


@app.post("/api/composer/analyze-compatibility")
def api_composer_compat(req: ComposerCompatRequest):
    try:
        return analyze_compatibility(req.reference_slugs, req.component_map)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc))


@app.post("/api/composer/build")
def api_composer_build(req: ComposerBuildRequest):
    try:
        return build_composed_project(req.model_dump())
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@app.post("/api/composer/visual-update/{slug}")
def api_composer_visual_update(slug: str, req: VisualEditorUpdateRequest):
    try:
        return apply_visual_editor_update(slug, req.model_dump(exclude_none=True))
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc))


# ==================== STAGE 02: EXTERNAL AI PROVIDERS (BYOK) ====================

class SaveProviderRequest(BaseModel):
    provider_id: str = Field(..., min_length=2, max_length=40)
    api_key: Optional[str] = None
    clear_key: bool = False
    code_model: Optional[str] = None
    image_model: Optional[str] = None
    base_url: Optional[str] = None
    enabled: Optional[bool] = None


class ExternalEnhanceRequest(BaseModel):
    provider_id: str = Field(..., min_length=2, max_length=40)
    instruction: str = Field(..., min_length=5, max_length=2000)
    model_override: Optional[str] = None


class ExternalImageRequest(BaseModel):
    provider_id: str = Field(..., min_length=2, max_length=40)
    prompt: str = Field(..., min_length=8, max_length=1200)
    filename: str = Field(default="ai-editorial.png", max_length=80)


@app.get("/api/providers")
def api_list_providers():
    return {"items": list_providers()}


@app.post("/api/providers/save")
def api_save_provider(req: SaveProviderRequest):
    try:
        item = save_provider_config(
            req.provider_id,
            api_key=req.api_key,
            clear_key=req.clear_key,
            code_model=req.code_model,
            image_model=req.image_model,
            base_url=req.base_url,
            enabled=req.enabled,
        )
        return {"provider": item}
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc))


@app.post("/api/providers/{provider_id}/test")
def api_test_provider(provider_id: str):
    try:
        return test_provider_connection(provider_id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc))


@app.post("/api/projects/{slug}/enhance-external")
def api_enhance_external(slug: str, req: ExternalEnhanceRequest):
    try:
        safe_slug = validate_slug(slug)
        return enhance_project_with_external_ai(
            slug=safe_slug,
            provider_id=req.provider_id,
            instruction=req.instruction,
            model_override=req.model_override,
        )
    except PathRejected as exc:
        raise HTTPException(status_code=400, detail="Identificador de proyecto rechazado") from exc
    except (ValueError, RuntimeError) as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@app.post("/api/projects/{slug}/generate-image")
def api_generate_image_external(slug: str, req: ExternalImageRequest):
    try:
        safe_slug = validate_slug(slug)
        return generate_image_with_external_ai(
            slug=safe_slug,
            provider_id=req.provider_id,
            prompt=req.prompt,
            filename=req.filename,
        )
    except PathRejected as exc:
        raise HTTPException(status_code=400, detail="Identificador de proyecto rechazado") from exc
    except (ValueError, RuntimeError) as exc:
        raise HTTPException(status_code=400, detail=str(exc))


# ==================== VISUAL ASSET ENGINE 1.0 ====================

class VisualSpecUpdateRequest(BaseModel):
    lighting_type: Optional[str] = None
    materials: Optional[List[str]] = None
    perspective: Optional[str] = None
    composition: Optional[str] = None
    camera_movement: Optional[str] = None
    realism_level: Optional[str] = None
    scroll_behavior: Optional[str] = None
    palette: Optional[List[str]] = None
    cinematic_traits: Optional[List[str]] = None
    required_assets: Optional[List[str]] = None


class ReplaceImageAssetRequest(BaseModel):
    filename: str = Field(..., min_length=3, max_length=120)
    content_base64: str = Field(..., min_length=16)


class AssetQualityUpdateRequest(BaseModel):
    quality_status: str = Field(..., min_length=3, max_length=40)


@app.get("/api/visual/hardware")
def api_visual_hardware():
    return probe_hardware()


@app.post("/api/visual/analyze")
def api_visual_analyze():
    return analyze_all_prompts()


@app.get("/api/visual/assets")
def api_visual_reusable_assets(limit: int = Query(default=80, ge=1, le=200)):
    return list_reusable_assets(limit=limit)


@app.get("/api/visual/project/{slug_or_prompt_id}")
def api_visual_project_bundle(slug_or_prompt_id: str):
    try:
        return get_project_visual_bundle(slug_or_prompt_id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@app.put("/api/visual/project/{slug_or_prompt_id}/spec")
def api_visual_update_spec(slug_or_prompt_id: str, req: VisualSpecUpdateRequest):
    try:
        return update_visual_specification(slug_or_prompt_id, req.model_dump(exclude_none=True))
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@app.post("/api/visual/assets/{asset_id}/regenerate")
def api_visual_regenerate_asset(asset_id: str):
    try:
        return {"asset": regenerate_visual_asset(asset_id)}
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    except RuntimeError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc


@app.post("/api/visual/assets/{asset_id}/replace")
def api_visual_replace_asset(asset_id: str, req: ReplaceImageAssetRequest):
    try:
        return {"asset": replace_image_asset(asset_id, req.filename, req.content_base64)}
    except (ContentRejected, PathRejected) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc


@app.put("/api/visual/assets/{asset_id}/quality")
def api_visual_update_quality(asset_id: str, req: AssetQualityUpdateRequest):
    try:
        return {"asset": update_asset_quality_status(asset_id, req.quality_status)}
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


# ==================== VISUAL ASSET ENGINE 2.0: ADAPTERS & PRODUCTION QUEUE ====================

class EnqueueVisualBatchRequest(BaseModel):
    limit: int = Field(default=5, ge=1, le=20)
    batch_label: str = Field(default="progressive_queue", min_length=2, max_length=60)


@app.get("/api/visual/adapters")
def api_visual_adapters():
    return probe_all_adapters()


@app.get("/api/visual/queue")
def api_visual_queue_list(limit: int = Query(default=80, ge=1, le=300)):
    return list_visual_jobs(limit=limit)


@app.post("/api/visual/queue/pause")
def api_visual_queue_pause():
    return set_visual_queue_paused(True)


@app.post("/api/visual/queue/resume")
def api_visual_queue_resume():
    return set_visual_queue_paused(False)


@app.post("/api/visual/queue/enqueue-next")
def api_visual_queue_enqueue_next(req: EnqueueVisualBatchRequest):
    return enqueue_next_pending_batch(limit=req.limit, batch_label=req.batch_label)


@app.post("/api/visual/queue/{job_id}/retry")
def api_visual_queue_retry(job_id: str):
    try:
        return {"job": retry_visual_job(job_id)}
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
