from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_shorten():
    r = client.post("/shorten", json={"url": "https://www.google.com"})
    assert r.status_code == 200
    assert "short_url" in r.json()

def test_redirect():
    r = client.post("/shorten", json={"url": "https://www.youtube.com"})
    code = r.json()["short_url"].split("/")[-1]
    r2 = client.get(f"/{code}", follow_redirects=False)
    assert r2.status_code == 301

def test_stats():
    r = client.post("/shorten", json={"url": "https://www.github.com"})
    code = r.json()["short_url"].split("/")[-1]
    client.get(f"/{code}", follow_redirects=False)
    r3 = client.get(f"/stats/{code}")
    assert r3.json()["clicks"] == 1

def test_404():
    r = client.get("/nonexistent")
    assert r.status_code == 404   