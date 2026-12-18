from fastapi.testclient import TestClient

from db import GENERATED_DIR
from pathsafe import ensure_dir, project_file
from preview_server import create_preview_app


def test_preview_origin_has_no_api_and_blocks_network():
    ensure_dir(GENERATED_DIR, "preview-demo")
    target = project_file("preview-demo", "index.html")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write("<!DOCTYPE html><html><body><script>fetch('/api/health')</script>Hola</body></html>")
    client = TestClient(create_preview_app())
    page = client.get("/p/preview-demo/index.html")
    assert page.status_code == 200
    policy = page.headers["content-security-policy"]
    assert "connect-src 'none'" in policy
    assert "form-action 'none'" in policy
    assert "set-cookie" not in {key.lower() for key in page.headers}
    assert client.get("/api/health").status_code == 404
    assert client.get("/api/projects").status_code == 404
    escaped = client.get("/p/../preview-demo/index.html")
    assert escaped.status_code in (400, 404)
