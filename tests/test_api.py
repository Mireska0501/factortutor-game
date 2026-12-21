"""API tests for the FactorTutor backend."""

from fastapi.testclient import TestClient

from factortutor.app import app

client = TestClient(app)


def test_health():
    r = client.get("/api/health")
    assert r.status_code == 200
    assert r.json()["provinces"] == 77
    assert r.json()["playable_districts"] == 233


def test_list_provinces():
    r = client.get("/api/provinces")
    assert r.status_code == 200
    data = r.json()
    assert data["count"] == 77
    assert any(p["id"] == "bangkok" for p in data["provinces"])
    assert any(p["id"] == "phuket" for p in data["provinces"])


def test_get_province():
    r = client.get("/api/provinces/chiang-mai")
    assert r.status_code == 200
    assert r.json()["name_en"] == "Chiang Mai"
    assert "chiang-rai" in r.json()["neighbors"]


def test_get_unknown_province_404():
    assert client.get("/api/provinces/nowhere").status_code == 404


def test_list_districts():
    r = client.get("/api/districts/phuket")
    assert r.status_code == 200
    data = r.json()
    assert data["count"] == 3
    assert data["stages"][-1]["is_boss"] is True
    assert data["stages"][-1]["name_en"] == "Mueang Phuket"


def test_progress_targets():
    r = client.get("/api/progress-targets")
    assert r.status_code == 200
    data = r.json()
    assert data["pre_bangkok_districts"] == 229
    assert data["pre_bangkok_provinces"] == 76
    assert data["bangkok_id"] == "bangkok"


def test_generate_each_tier():
    for tier in ("easy", "medium", "hard", "bangkok"):
        r = client.post("/api/generate", json={"tier": tier})
        assert r.status_code == 200, tier
        data = r.json()
        assert data["tier"] == tier
        assert "problem" in data
        assert "factored" not in data  # answer must not leak to the frontend


def test_generate_bad_tier():
    assert client.post("/api/generate", json={"tier": "nope"}).status_code == 400


def test_diagnose_endpoint():
    r = client.post("/api/diagnose", json={
        "problem": "x^2 - 5x + 6", "attempt": "(x+2)(x+3)",
    })
    assert r.status_code == 200
    data = r.json()
    assert data["is_correct"] is False
    assert data["misconception"] == "sign_error"
    assert "?" in data["hint"]


def test_factor_endpoint():
    r = client.post("/api/factor", json={"expression": "x^2 - 5x + 6"})
    assert r.status_code == 200
    assert r.json()["factored"] == "(x - 3)*(x - 2)"


def test_index_serves_frontend():
    r = client.get("/")
    assert r.status_code == 200
    assert "FactorTutor" in r.text
    assert "phaser.min.js" in r.text
