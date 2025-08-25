from fastapi.testclient import TestClient
from app import app

def test_healthz():
    client = TestClient(app)
    r = client.get("/healthz")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"

def test_shorten_api():
    client = TestClient(app)
    r = client.post("/api/v1/shorten", json={"url": "https://example.com"})
    assert r.status_code == 200
    data = r.json()
    assert "short_url" in data and "id" in data and "qr_b64_png" in data
