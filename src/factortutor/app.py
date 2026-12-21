"""Factor Tutor backend — FastAPI + SymPy.

Serves the game data (77 real provinces, 233 playable district stages),
generates fresh polynomial problems per tier, and diagnoses student
factorization attempts with the thesis diagnosis engine (6 misconception
types, Socratic hints).

No secrets, no API keys, no network calls: everything runs locally.
The frontend is served as static files from ../frontend/.

Run:  PYTHONPATH=src .venv/bin/python -m uvicorn factortutor.app:app --reload
"""

from __future__ import annotations

import json
import uuid
from collections import deque
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from factortutor.core import diagnose, factor_polynomial
from factortutor.generator import TIERS, generate_problem

ROOT = Path(__file__).resolve().parent.parent.parent
DATA_DIR = ROOT / "frontend" / "data"
FRONTEND_DIR = ROOT / "frontend"

with open(DATA_DIR / "provinces.json", encoding="utf-8") as fh:
    PROVINCES: list[dict] = json.load(fh)
with open(DATA_DIR / "districts.json", encoding="utf-8") as fh:
    DISTRICTS: dict[str, list[dict]] = json.load(fh)

BY_ID = {p["id"]: p for p in PROVINCES}
TOTAL_PLAYABLE = sum(len(v) for v in DISTRICTS.values())
PRE_BANGKOK_PLAYABLE = TOTAL_PLAYABLE - len(DISTRICTS["bangkok"])

app = FastAPI(
    title="Factor Tutor",
    description="Alien-invasion polynomial factorization game — liberate "
                "Thailand's 77 provinces with math.",
    version="0.1.0",
)


# ---------------------------------------------------------------------------
# Game data
# ---------------------------------------------------------------------------

@app.get("/api/provinces")
def list_provinces():
    """All 77 provinces (simplified polygons included)."""
    return {"count": len(PROVINCES), "provinces": PROVINCES}


@app.get("/api/provinces/{province_id}")
def get_province(province_id: str):
    prov = BY_ID.get(province_id)
    if prov is None:
        raise HTTPException(status_code=404, detail="Unknown province")
    return prov


@app.get("/api/districts/{province_id}")
def list_districts(province_id: str):
    stages = DISTRICTS.get(province_id)
    if stages is None:
        raise HTTPException(status_code=404, detail="Unknown province")
    return {"province_id": province_id, "count": len(stages), "stages": stages}


@app.get("/api/progress-targets")
def progress_targets():
    """What must be liberated before Bangkok unlocks."""
    return {
        "total_provinces": len(PROVINCES),
        "total_playable_districts": TOTAL_PLAYABLE,
        "pre_bangkok_districts": PRE_BANGKOK_PLAYABLE,
        "pre_bangkok_provinces": len(PROVINCES) - 1,
        "bangkok_id": "bangkok",
    }


# ---------------------------------------------------------------------------
# Problems & diagnosis
# ---------------------------------------------------------------------------

class GenerateRequest(BaseModel):
    tier: str = Field(description="easy | medium | hard | bangkok")
    seed: int | None = Field(default=None, description="Optional seed (reproducible problem)")


@app.post("/api/generate")
def generate(req: GenerateRequest):
    if req.tier not in TIERS:
        raise HTTPException(status_code=400,
                            detail=f"Unknown tier {req.tier!r}; expected one of {TIERS}.")
    problem = generate_problem(req.tier, seed=req.seed)
    # Unique id for this problem instance: the frontend sends it back with
    # /api/diagnose so a replayed submission can be recognised (see below).
    return {"problem_id": str(uuid.uuid4()), **problem.public()}


# Problem instances already scored correct, newest last (bounded so a long
# session cannot grow this without limit). Only correct answers are
# recorded: a wrong attempt must remain retryable for the same problem.
_SCORED_CORRECT_IDS: deque[str] = deque(maxlen=1000)


class DiagnoseRequest(BaseModel):
    problem: str
    attempt: str
    problem_id: str | None = Field(
        default=None,
        description="Id from /api/generate for this problem instance; "
                    "omitted by older clients, which still work.")


@app.post("/api/diagnose")
def diagnose_attempt(req: DiagnoseRequest):
    try:
        result = diagnose(req.problem, req.attempt)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    duplicate = False
    if req.problem_id is not None and result.is_correct:
        if req.problem_id in _SCORED_CORRECT_IDS:
            # Replay of an already-scored problem instance: return the
            # diagnosis but flag it so the caller never awards it twice.
            duplicate = True
        else:
            _SCORED_CORRECT_IDS.append(req.problem_id)
    return {
        "is_correct": result.is_correct,
        "duplicate": duplicate,
        "misconception": result.misconception,
        "misconception_label": result.misconception_label,
        "explanation": result.explanation,
        "hint": result.hint,
        "correct_factorization": result.correct_factorization,
        "student_expanded": result.student_expanded,
        "problem_expanded": result.problem_expanded,
    }


class FactorRequest(BaseModel):
    expression: str


@app.post("/api/factor")
def factor_expression(req: FactorRequest):
    try:
        result = factor_polynomial(req.expression)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    return {
        "original": result.original,
        "expanded": result.expanded,
        "factored": result.factored,
        "factors": result.factors,
        "degree": result.degree,
        "is_fully_factored": result.is_fully_factored,
    }


@app.get("/api/health")
def health():
    return {"status": "ok", "provinces": len(PROVINCES),
            "playable_districts": TOTAL_PLAYABLE}


# ---------------------------------------------------------------------------
# Frontend (static)
# ---------------------------------------------------------------------------

@app.get("/")
def index():
    return FileResponse(FRONTEND_DIR / "index.html")


app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")
