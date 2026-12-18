import os
import sys
import tempfile
from pathlib import Path

_ROOT = Path(tempfile.mkdtemp(prefix="ws-rc1-"))
os.environ["WEB_STUDIO_DATA_DIR"] = str(_ROOT / "data")
os.environ["WEB_STUDIO_GENERATED_DIR"] = str(_ROOT / "generated")
os.environ["WEB_STUDIO_THUMBNAILS_DIR"] = str(_ROOT / "thumbs")
os.environ["WEB_STUDIO_PROMPTS_ROOT"] = str(_ROOT / "prompts")
os.environ["WEB_STUDIO_OPERATOR_TOKEN"] = "test-operator-token-value"
os.environ["WEB_STUDIO_ALLOW_TESTCLIENT"] = "1"
os.environ["WEB_STUDIO_DISABLE_WORKER"] = "1"
os.environ["WEB_STUDIO_SKIP_BOOTSTRAP"] = "1"
os.environ["WEB_STUDIO_PREVIEW_ORIGIN"] = "http://127.0.0.1:8001"
for name in ("data", "generated", "thumbs", "prompts"):
    (_ROOT / name).mkdir(parents=True, exist_ok=True)

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pytest
from fastapi.testclient import TestClient

import main
from db import init_db


@pytest.fixture()
def client():
    init_db()
    with TestClient(main.app) as test_client:
        yield test_client


@pytest.fixture()
def auth_client(client):
    response = client.post(
        "/api/auth/login",
        json={"token": os.environ["WEB_STUDIO_OPERATOR_TOKEN"]},
    )
    assert response.status_code == 200
    assert "operator.token" not in response.text
    return client
