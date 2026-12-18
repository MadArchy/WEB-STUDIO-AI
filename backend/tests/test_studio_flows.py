import base64
import io
import json
import zipfile

from PIL import Image

from content_safety import ContentRejected
from db import get_conn, init_db
from design_composer import _render_composed_html, apply_visual_editor_update
from generator import register_generated_project
from pathsafe import ensure_dir, project_file
from production import enqueue_job, process_queued_jobs


def _state(tagline="Tagline segura"):
    return {
        "company_name": "Casa Norte",
        "tagline": tagline,
        "sector": "Arquitectura",
        "description": "Estudio de arquitectura con obra propia.",
        "services": ["Obra nueva"],
        "products": [],
        "cta_label": "Contactar",
        "cta_href": "#contacto",
        "logo_data_uri": "",
        "contact_email": "",
        "contact_phone": "",
        "missing_fields": [],
        "section_order": ["hero", "services", "gallery", "references", "contact"],
        "animation_level": "reduced",
        "tokens": {
            "bg": "#05060A",
            "surface": "#0B0F1A",
            "accent": "#22D3EE",
            "text": "#F8FAFC",
            "muted": "#94A3B8",
            "is_light": False,
            "heading_font": "Inter, system-ui, sans-serif",
            "body_font": "Inter, system-ui, sans-serif",
            "canvas_mode": "orbital",
        },
        "component_trace": {},
    }


def test_ingest_rejects_oversized_file_and_accepts_a_small_note(auth_client):
    huge = base64.b64encode(b"a" * (4 * 1024 * 1024 + 1)).decode("ascii")
    rejected = auth_client.post(
        "/api/ingest/analyze",
        json={"files": [{"filename": "brief.txt", "content_base64": huge}]},
    )
    assert rejected.status_code == 413

    note = base64.b64encode("Servicios:\n- Obra nueva\n".encode("utf-8")).decode("ascii")
    accepted = auth_client.post(
        "/api/ingest/analyze",
        json={"files": [{"filename": "brief.md", "content_base64": note}]},
    )
    assert accepted.status_code == 200
    assert accepted.json()["missing_fields"]


def test_process_endpoint_does_not_run_chrome(auth_client, monkeypatch):
    calls = []
    monkeypatch.setattr("production.run_job", lambda job_id: calls.append(job_id))
    init_db()
    conn = get_conn()
    conn.execute(
        """
        INSERT INTO prompts (
            id, name, collection, category, all_categories_json, source_file, source_url,
            prompt_length, description, technologies_json, visual_components_json,
            colors_json, typography_json, style_json, animations_json, dependencies_json,
            generation_status, provenance_and_rights, indexed_at
        ) VALUES (?, ?, ?, ?, '[]', 'missing.md', '', 10, 'desc', '[]', '[]', '[]', '[]', '[]', '[]', '[]', 'indexed', 'local', '2026-01-01T00:00:00+00:00')
        """,
        ("prompt-test", "Demo Queue", "01-sites", "SaaS & Tecnología"),
    )
    conn.commit()
    conn.close()
    queued = enqueue_job("prompt-test")
    response = auth_client.post("/api/jobs/process", json={"max_jobs": 10})
    assert response.status_code == 200
    assert response.json()["accepted"] is True
    assert calls == []
    health = auth_client.get("/api/health")
    assert health.status_code == 200
    process_queued_jobs(max_jobs=1)
    assert calls == [queued["job"]["id"]]


def test_visual_editor_rejects_bad_color_without_replacing_html():
    ensure_dir(__import__("db").GENERATED_DIR, "demo-composer")
    index_path = project_file("demo-composer", "index.html")
    original = "<!DOCTYPE html><html><body>ORIGINAL</body></html>"
    with open(index_path, "w", encoding="utf-8") as handle:
        handle.write(original)
    trace_path = project_file("demo-composer", "COMPOSER_TRACEABILITY.json")
    with open(trace_path, "w", encoding="utf-8") as handle:
        json.dump({"visual_state": _state()}, handle)

    with pytest_raises():
        apply_visual_editor_update("demo-composer", {"tokens": {"accent": "#fff;}"}})

    with open(index_path, encoding="utf-8") as handle:
        assert handle.read() == original


def pytest_raises():
    import pytest
    return pytest.raises(ValueError)


def test_visual_editor_applies_a_valid_tagline():
    html, _modules = _render_composed_html(_state("Casa Norte Editorial"))
    assert "Casa Norte Editorial" in html
    assert "#fff;}" not in html
    ensure_dir(__import__("db").GENERATED_DIR, "demo-composer-ok")
    trace_path = project_file("demo-composer-ok", "COMPOSER_TRACEABILITY.json")
    with open(trace_path, "w", encoding="utf-8") as handle:
        json.dump({"visual_state": _state()}, handle)
    updated = apply_visual_editor_update("demo-composer-ok", {"tagline": "Obra medida"})
    assert "Obra medida" in updated["html"]
    versions = authless_versions("demo-composer-ok")
    assert len(versions) >= 1


def authless_versions(slug):
    from ai_editor import list_project_versions
    return list_project_versions(slug)


def test_export_zip_is_self_contained(auth_client):
    register_generated_project(
        slug="export-demo",
        name="Export Demo",
        project_type="custom_company",
        industry="Estudio",
        html_content="<!DOCTYPE html><html><body>Independiente</body></html>",
        spec_markdown="# Spec",
        antigravity_prompt="prompt",
        references=[],
        company_brief={"company_name": "Export Demo"},
        engine_used="test",
    )
    response = auth_client.get("/api/projects/export-demo/export")
    assert response.status_code == 200
    archive = zipfile.ZipFile(io.BytesIO(response.content))
    names = archive.namelist()
    assert "export-demo/index.html" in names
    assert all(".." not in name for name in names)
    blob = "\n".join(archive.read(name).decode("utf-8", errors="ignore") for name in names)
    assert "operator.token" not in blob
    assert "test-operator-token" not in blob


def test_bad_slug_does_not_write(auth_client):
    response = auth_client.put("/api/projects/../secret/code", json={"html": "<html></html>"})
    assert response.status_code in (400, 404)


def test_png_magic_rejected_when_labeled_as_svg():
    buffer = io.BytesIO()
    Image.new("RGB", (2, 2), (9, 9, 9)).save(buffer, format="PNG")
    uri = "data:image/svg+xml;base64," + base64.b64encode(buffer.getvalue()).decode("ascii")
    with __import__("pytest").raises(ContentRejected):
        from content_safety import sanitize_logo_data_uri
        sanitize_logo_data_uri(uri)
