def test_live_is_public_and_has_no_inventory(client):
    response = client.get("/api/live")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert "total_prompts" not in body


def test_sensitive_routes_require_session(client):
    assert client.get("/api/projects").status_code == 401
    assert client.get("/api/health").status_code == 401
    assert client.post("/api/jobs/process", json={"max_jobs": 1}).status_code == 401


def test_login_rejects_bad_token_and_accepts_operator(client):
    bad = client.post("/api/auth/login", json={"token": "not-the-operator"})
    assert bad.status_code == 401
    ok = client.post("/api/auth/login", json={"token": "test-operator-token-value"})
    assert ok.status_code == 200
    assert ok.json()["authenticated"] is True
    assert client.get("/api/projects").status_code == 200


def test_foreign_origin_is_rejected(client):
    response = client.get("/api/live", headers={"Origin": "http://evil.example"})
    assert response.status_code == 403


def test_previews_are_not_served_by_the_api(auth_client):
    response = auth_client.get("/previews/demo/index.html")
    assert response.status_code == 404
    assert "API" in response.json()["detail"]


def test_cross_site_fetch_is_rejected(auth_client):
    response = auth_client.get("/api/projects", headers={"Sec-Fetch-Site": "cross-site"})
    assert response.status_code == 403
