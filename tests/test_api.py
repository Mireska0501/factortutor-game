"""API tests for the Factor Tutor backend."""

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
        assert data["problem_id"]  # unique instance id for idempotency


def test_generate_problem_ids_unique():
    ids = {
        client.post("/api/generate", json={"tier": "easy"}).json()["problem_id"]
        for _ in range(5)
    }
    assert len(ids) == 5


def test_diagnose_double_submit_same_problem_id():
    """A replayed correct submission for one problem instance is flagged.

    Regression test for the double-submit bug: pressing Enter twice quickly
    used to score the same problem twice. The server now marks the second
    (identical) submission as a duplicate so it can never be awarded again.
    """
    pid = client.post("/api/generate", json={"tier": "easy"}).json()["problem_id"]
    body = {"problem": "x^2 - 5x + 6", "attempt": "(x-2)(x-3)",
            "problem_id": pid}
    first = client.post("/api/diagnose", json=body)
    assert first.status_code == 200
    assert first.json()["is_correct"] is True
    assert first.json()["duplicate"] is False
    second = client.post("/api/diagnose", json=body)
    assert second.status_code == 200
    assert second.json()["is_correct"] is True
    assert second.json()["duplicate"] is True


def test_diagnose_wrong_attempt_retryable_same_problem_id():
    """Wrong attempts are NOT consumed: the player may retry the problem."""
    pid = client.post("/api/generate", json={"tier": "easy"}).json()["problem_id"]
    wrong = {"problem": "x^2 - 5x + 6", "attempt": "(x+2)(x+3)",
             "problem_id": pid}
    assert client.post("/api/diagnose", json=wrong).json()["duplicate"] is False
    assert client.post("/api/diagnose", json=wrong).json()["duplicate"] is False
    right = {"problem": "x^2 - 5x + 6", "attempt": "(x-2)(x-3)",
             "problem_id": pid}
    assert client.post("/api/diagnose", json=right).json()["duplicate"] is False


def test_diagnose_without_problem_id_still_works():
    """Older clients that send no problem_id keep working."""
    r = client.post("/api/diagnose", json={
        "problem": "x^2 - 5x + 6", "attempt": "(x-2)(x-3)",
    })
    assert r.status_code == 200
    assert r.json()["is_correct"] is True
    assert r.json()["duplicate"] is False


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
    assert "Factor Tutor" in r.text
    assert "phaser.min.js" in r.text
