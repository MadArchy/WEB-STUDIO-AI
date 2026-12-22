"""Pruebas del Visual Asset Engine 1.0 (seguridad RC1, GLB PBR, reemplazo seguro, ZIP y calidad)."""

from __future__ import annotations

import base64
import io
import json
import os
import sqlite3
import struct
import zipfile
from pathlib import Path

from fastapi.testclient import TestClient
from PIL import Image

from db import GENERATED_DIR, get_conn, init_db
from glb_builder import (
    build_couture_plinth_mesh,
    build_lathe_vessel_mesh,
    build_optical_prism_mesh,
    build_smoked_glass_shards_mesh,
    build_solar_sphere_mesh,
    export_glb,
)
from pathsafe import ensure_dir, project_file
from preview_server import create_preview_app
from visual_engine import (
    ensure_project_asset_tree,
    extract_artistic_specification,
    generate_procedural_texture,
    register_visual_asset,
    write_safe_svg_icon,
)

REPO_ROOT = Path(__file__).resolve().parents[2]
REAL_DB = REPO_ROOT / "backend" / "data" / "web_studio.db"
REAL_GEN = REPO_ROOT / "generated_projects"


def _png_base64(color=(34, 211, 238), size=(64, 48)) -> str:
    buf = io.BytesIO()
    Image.new("RGB", size, color).save(buf, format="PNG")
    return base64.b64encode(buf.getvalue()).decode("ascii")


def test_visual_endpoints_require_operator_auth(client):
    assert client.get("/api/visual/hardware").status_code == 401
    assert client.get("/api/visual/assets").status_code == 401
    assert client.post("/api/visual/analyze").status_code == 401
    assert client.get("/api/visual/adapters").status_code == 401
    assert client.get("/api/visual/queue").status_code == 401


def test_hardware_probe_and_artistic_spec_extraction(auth_client):
    res = auth_client.get("/api/visual/hardware")
    assert res.status_code == 200
    hw = res.json()
    assert "gpu" in hw and "ram_total_mb" in hw and "tools" in hw
    assert hw["tools"]["python_pillow_numpy"] is True
    assert hw["tools"]["glb_pbr_exporter"] is True

    spec = extract_artistic_specification(
        {
            "id": "demo-webgl",
            "name": "Facet Glass Hero",
            "category": "3D & WebGL",
            "resource_type": "complete_page",
            "technologies_json": '["WebGL", "Three.js"]',
            "style_json": '["Dark", "Minimal"]',
            "colors_json": '["#050507", "#f5f5f5"]',
            "animations_json": '["WebGL Shader"]',
            "visual_components_json": '["3D Hero"]',
        },
        "Interactive 3D smoked glass shards rendered in Three.js with KHR_materials_dispersion and spotlight lighting.",
    )
    assert "model_3d" in spec["required_assets"]
    assert spec["priority_tier"] in ("P1_specialized_media", "P2_high_visual_impact")
    assert spec["original_rights_policy"]


def test_glb_pbr_exporter_produces_valid_gltf2_binary(tmp_path):
    shards = build_smoked_glass_shards_mesh()
    glb_path = tmp_path / "shards.glb"
    js_path = tmp_path / "shards.js"
    info = export_glb(shards, str(glb_path), js_bridge_path=str(js_path))
    assert info["bytes"] > 1000
    assert info["triangles"] > 0
    assert js_path.is_file()

    data = glb_path.read_bytes()
    magic, version, length = struct.unpack_from("<4sII", data, 0)
    assert magic == b"glTF"
    assert version == 2
    assert length == len(data)
    chunk_len, chunk_type = struct.unpack_from("<I4s", data, 12)
    assert chunk_type == b"JSON"
    gltf = json.loads(data[20 : 20 + chunk_len].decode("utf-8"))
    assert gltf["asset"]["version"] == "2.0"
    assert gltf["meshes"][0]["primitives"][0]["attributes"]["POSITION"] == 0

    vessel_glb = tmp_path / "vessel.glb"
    v_info = export_glb(build_lathe_vessel_mesh(), str(vessel_glb))
    assert v_info["bytes"] > 2000


def test_visual_spec_edit_quality_and_safe_image_replace(auth_client):
    init_db()
    slug = "vis-test-proj"
    prompt_id = "prompt-vis-test"
    ensure_project_asset_tree(slug)
    tex = generate_procedural_texture(slug, "grain", style="film_grain")
    icon = write_safe_svg_icon(
        slug,
        "mark.svg",
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><circle cx="12" cy="12" r="8"/></svg>',
    )
    assert icon["size_bytes"] > 20

    conn = get_conn()
    conn.execute(
        """
        INSERT OR REPLACE INTO visual_specs (prompt_id, project_slug, priority_tier, spec_json, needs_json, quality_status, updated_at)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (
            prompt_id,
            slug,
            "P1_specialized_media",
            json.dumps({"name": "Visual Test", "lighting_type": "studio", "materials": ["glass"]}),
            json.dumps(["image", "texture"]),
            "pending_human_review",
            "2026-12-18T00:00:00+00:00",
        ),
    )
    conn.commit()
    conn.close()

    register_visual_asset(
        asset_id="vis-test-img",
        source_prompt_id=prompt_id,
        project_slug=slug,
        asset_type="image",
        generation_prompt="Original test texture",
        engine_used="python_numpy_pillow",
        model_used="test_v1",
        resolution=tex["resolution"],
        duration_sec=0.0,
        size_bytes=tex["size_bytes"],
        fmt="WEBP",
        local_path=tex["local_path"],
    )

    bundle_res = auth_client.get(f"/api/visual/project/{slug}")
    assert bundle_res.status_code == 200
    bundle = bundle_res.json()
    assert bundle["project_slug"] == slug
    assert len(bundle["assets"]) == 1
    assert bundle["assets"][0]["quality_status"] == "pending_human_review"

    # Update artistic specification
    spec_res = auth_client.put(
        f"/api/visual/project/{slug}/spec",
        json={"lighting_type": "golden_hour_rim", "materials": ["basalt", "smoked_glass"]},
    )
    assert spec_res.status_code == 200
    assert spec_res.json()["specification"]["lighting_type"] == "golden_hour_rim"

    # Reject spoofed non-image payload
    bad_replace = auth_client.post(
        "/api/visual/assets/vis-test-img/replace",
        json={
            "filename": "evil.png",
            "content_base64": base64.b64encode(b"<script>alert(1)</script>not-a-png").decode("ascii"),
        },
    )
    assert bad_replace.status_code == 400

    # Accept valid PNG and convert to WebP
    good_replace = auth_client.post(
        "/api/visual/assets/vis-test-img/replace",
        json={"filename": "clean.png", "content_base64": _png_base64()},
    )
    assert good_replace.status_code == 200
    assert good_replace.json()["asset"]["format"] == "WEBP"
    assert good_replace.json()["asset"]["quality_status"] == "pending_human_review"

    # Explicit human quality transition
    q_res = auth_client.put(
        "/api/visual/assets/vis-test-img/quality",
        json={"quality_status": "visually_approved"},
    )
    assert q_res.status_code == 200
    assert q_res.json()["asset"]["quality_status"] == "visually_approved"

    # Reject invalid quality status
    q_bad = auth_client.put(
        "/api/visual/assets/vis-test-img/quality",
        json={"quality_status": "auto_blind_ok"},
    )
    assert q_bad.status_code == 400


def test_preview_server_supports_local_media_and_preserves_csp():
    slug = "media-csp-test"
    ensure_dir(GENERATED_DIR, slug, "assets", "models")
    glb_path = project_file(slug, "assets", "models", "test.glb")
    export_glb(build_smoked_glass_shards_mesh(), glb_path)

    preview_client = TestClient(create_preview_app())
    res = preview_client.get(f"/p/{slug}/assets/models/test.glb")
    assert res.status_code == 200
    csp = res.headers["content-security-policy"]
    assert "media-src 'self'" in csp
    assert "connect-src 'none'" in csp
    assert "form-action 'none'" in csp
    assert preview_client.get("/favicon.ico").status_code == 204


def test_real_batch_one_deliverables_and_library_integrity():
    """Verifica en solo lectura la integridad del catálogo real, VANTIX y los 5 proyectos del Lote 1."""
    assert REAL_DB.is_file()
    conn = sqlite3.connect(str(REAL_DB))
    total_prompts = conn.execute("SELECT COUNT(*) FROM prompts").fetchone()[0]
    unique_prompts = conn.execute("SELECT COUNT(*) FROM prompts WHERE duplicate_of IS NULL").fetchone()[0]
    generated_prompts = conn.execute(
        "SELECT COUNT(*) FROM prompts WHERE duplicate_of IS NULL AND generation_status = 'generated'"
    ).fetchone()[0]
    specs_count = conn.execute("SELECT COUNT(*) FROM visual_specs").fetchone()[0]
    assets_count = conn.execute("SELECT COUNT(*) FROM visual_assets").fetchone()[0]
    vantix = conn.execute("SELECT COUNT(*) FROM projects WHERE slug LIKE '%vantix%'").fetchone()[0]
    conn.close()

    assert total_prompts == 422
    assert unique_prompts == 416
    assert generated_prompts == 411
    assert specs_count >= 388
    assert assets_count >= 111
    assert vantix >= 1

    for slug in ("prod-prisma", "prod-kilnhouse", "prod-saltline", "prod-facet", "prod-haven"):
        pdir = REAL_GEN / slug
        assert (pdir / "index.html").is_file()
        assert (pdir / "visual_specification.json").is_file()
        assert (pdir / "asset_manifest.json").is_file()
        assert (pdir / "README.md").is_file()
        assert (pdir / "assets" / "posters" / "before-snapshot.webp").is_file()
        assert (pdir / "assets" / "posters" / "after-snapshot.webp").is_file()
        manifest = json.loads((pdir / "asset_manifest.json").read_text(encoding="utf-8"))
        assert manifest["total_assets"] >= 3
        for asset in manifest["assets"]:
            assert (pdir / asset["local_path"]).is_file(), f"Falta {slug}/{asset['local_path']}"
            assert asset["quality_status"] != "visually_approved"

    # Verify binary GLB files in real Batch-1 projects
    for rel in (
        "prod-facet/assets/models/facet-smoked-shards.glb",
        "prod-kilnhouse/assets/models/halden-vessel-turntable.glb",
    ):
        raw = (REAL_GEN / rel).read_bytes()
        assert raw[:4] == b"glTF"


def test_standalone_zip_includes_assets_tree(auth_client):
    slug = "zip-assets-demo"
    ensure_project_asset_tree(slug)
    with open(project_file(slug, "index.html"), "w", encoding="utf-8") as handle:
        handle.write("<!DOCTYPE html><html><body><img src='assets/textures/t.webp'/></body></html>")
    generate_procedural_texture(slug, "t", style="plaster")
    with open(project_file(slug, "asset_manifest.json"), "w", encoding="utf-8") as handle:
        json.dump({"schema_version": "1.0"}, handle)

    res = auth_client.get(f"/api/projects/{slug}/export")
    assert res.status_code == 200
    with zipfile.ZipFile(io.BytesIO(res.content)) as zf:
        names = set(zf.namelist())
    assert f"{slug}/index.html" in names
    assert f"{slug}/asset_manifest.json" in names
    assert f"{slug}/assets/textures/t.webp" in names


def test_v2_adapters_and_queue_controls_respect_auth(auth_client):
    ad_res = auth_client.get("/api/visual/adapters")
    assert ad_res.status_code == 200
    body = ad_res.json()
    by_id = {a["id"]: a for a in body["adapters"]}
    assert by_id["ffmpeg_i2v"]["verified_working"] is True
    assert by_id["python_glb_pbr"]["verified_working"] is True
    # Connectors without installed local engines must never be falsely marked operational
    for cid in ("comfyui_local", "blender_local", "local_diffusion_models"):
        if not by_id[cid]["verified_working"]:
            assert by_id[cid]["status"] == "connector_only_unavailable"

    assert auth_client.post("/api/visual/queue/pause").json()["paused"] is True
    assert auth_client.post("/api/visual/queue/resume").json()["paused"] is False
    q_res = auth_client.get("/api/visual/queue")
    assert q_res.status_code == 200
    assert "paused" in q_res.json() and "items" in q_res.json()


def test_v2_additional_glb_geometries_are_valid_gltf2(tmp_path):
    for name, fn in (
        ("solar.glb", build_solar_sphere_mesh),
        ("prism.glb", build_optical_prism_mesh),
        ("plinth.glb", build_couture_plinth_mesh),
    ):
        out = tmp_path / name
        info = export_glb(fn(), str(out))
        assert info["triangles"] > 0
        raw = out.read_bytes()
        magic, ver, total = struct.unpack_from("<4sII", raw, 0)
        assert magic == b"glTF" and ver == 2 and total == len(raw)


def test_v2_all_fifteen_projects_and_mobile_comparisons_exist():
    """Verifica los 5 proyectos piloto + 10 proyectos del Lote 2 con capturas móvil y cola registrada."""
    all_fifteen = (
        "prod-prisma", "prod-kilnhouse", "prod-saltline", "prod-facet", "prod-haven",
        "prod-viva", "prod-wildline", "prod-savarra", "prod-ostara", "prod-vellum",
        "prod-jasmine", "prod-aeris", "prod-heliora", "prod-halokit", "prod-vesper",
    )
    for slug in all_fifteen:
        pdir = REAL_GEN / slug
        assert (pdir / "index.html").is_file()
        assert (pdir / "asset_manifest.json").is_file()
        assert (pdir / "assets" / "posters" / "before-snapshot.webp").is_file()
        assert (pdir / "assets" / "posters" / "after-snapshot.webp").is_file()
        assert (pdir / "assets" / "posters" / "after-mobile.webp").is_file()

    for rel in (
        "prod-facet/assets/models/facet-smoked-shards.glb",
        "prod-kilnhouse/assets/models/halden-vessel-turntable.glb",
        "prod-vellum/assets/models/vellum-couture-plinth.glb",
        "prod-heliora/assets/models/heliora-solar-core.glb",
        "prod-halokit/assets/models/halokit-optical-prism.glb",
    ):
        assert (REAL_GEN / rel).read_bytes()[:4] == b"glTF"

    conn = sqlite3.connect(str(REAL_DB))
    b2_done = conn.execute(
        "SELECT COUNT(*) FROM visual_production_jobs WHERE batch_label = 'batch_2_premium' AND status = 'completed'"
    ).fetchone()[0]
    total_assets = conn.execute("SELECT COUNT(*) FROM visual_assets").fetchone()[0]
    conn.close()
    assert b2_done == 10
    assert total_assets >= 111


def test_unified_36_catalog_and_portal():
    """Verifica el catálogo de la vitrina y que cada página listada tenga sus archivos locales."""
    import re

    portal = (REAL_GEN / "index.html").read_text(encoding="utf-8")
    assert "fonts.googleapis.com" not in portal
    catalogo = re.findall(
        r'\{\s*slug:\s*"([^"]+)",\s*name:\s*"([^"]+)",\s*wave:\s*"([^"]+)",\s*cat:\s*"([^"]+)",\s*desc:\s*"([^"]+)"\s*\}',
        portal,
    )
    assert len(catalogo) >= 124
    slugs = [fila[0] for fila in catalogo]
    assert len(slugs) == len(set(slugs))
    assert "prod-michael" in slugs
    for slug in slugs:
        assert (REAL_GEN / slug / "index.html").is_file(), slug
        assert (REAL_GEN / slug / "assets" / "hero-poster.jpg").is_file(), slug
        assert (REAL_GEN / "prompts" / f"{slug}.md").is_file(), slug

    conn = sqlite3.connect(str(REAL_DB))
    distinct_projects = conn.execute("SELECT DISTINCT project_slug FROM visual_assets").fetchall()
    conn.close()
    slugs_in_db = {row[0] for row in distinct_projects}
    assert len(slugs_in_db) >= 36

    for slug in slugs_in_db:
        pdir = REAL_GEN / slug
        assert (pdir / "index.html").is_file()
        assert (pdir / "asset_manifest.json").is_file()
        assert (pdir / "assets" / "hero-poster.jpg").is_file()

