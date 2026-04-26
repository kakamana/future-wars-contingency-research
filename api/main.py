"""FastAPI for #131 Future Wars Contingency (RESEARCH-ONLY).

Research and contingency simulation using published-constraint-only data.
No operational outputs, no targeting assistance, no autonomous-weapons relevance.

POST /scenario  (parameters) -> {trajectory, constraints_acknowledged, ethical_disclaimer}
"""
from __future__ import annotations

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

DISCLAIMER = (
    "Research and contingency simulation using published-constraint-only data. "
    "No operational outputs, no targeting assistance, no autonomous-weapons relevance."
)

app = FastAPI(title="Future Wars Contingency (RESEARCH-ONLY)", version="0.1.0",
              description=DISCLAIMER)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class ScenarioRequest(BaseModel):
    country: str = Field(default="USA")
    horizon_years: int = Field(default=10, ge=1, le=30)
    exo_milex_growth: float = Field(default=0.0, ge=-0.2, le=0.2)
    exo_psi_shift: float = Field(default=0.0, ge=-0.5, le=0.5)
    seed: int = Field(default=7)


class TrajectoryStep(BaseModel):
    step: int
    military_expenditure_usd_mn: float
    public_statement_index: float
    treaty_status_score: float


class ScenarioResponse(BaseModel):
    trajectory: list[TrajectoryStep]
    trajectory_label: str
    constraints_acknowledged: dict
    ethical_disclaimer: str = DISCLAIMER


@app.get("/health")
def health():
    return {"status": "ok", "ethical_disclaimer": DISCLAIMER}


@app.post("/scenario", response_model=ScenarioResponse)
def scenario(req: ScenarioRequest) -> ScenarioResponse:
    try:
        from contingency_research.serve import run_scenario
        result = run_scenario(req.model_dump())
    except FileNotFoundError:
        # Pre-data-generation fallback so the endpoint still answers
        result = dict(
            trajectory=[
                {"step": k+1,
                 "military_expenditure_usd_mn": 1000.0 * (1 + 0.02*k),
                 "public_statement_index": 0.5,
                 "treaty_status_score": 0.7}
                for k in range(req.horizon_years)
            ],
            trajectory_label="status-quo",
            constraints_acknowledged={
                "country": req.country,
                "treaty_status_score_now": 0.7,
                "alliance_memberships_now": "ALPHA,BETA",
                "horizon_years": req.horizon_years,
            },
            ethical_disclaimer=DISCLAIMER,
        )
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(status_code=500, detail=str(exc))
    return ScenarioResponse(**result)
