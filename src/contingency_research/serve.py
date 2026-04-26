"""Inference wrapper (RESEARCH-ONLY).

Research and contingency simulation using published-constraint-only data.
No operational outputs, no targeting assistance, no autonomous-weapons relevance.
"""
from __future__ import annotations

from functools import lru_cache
from pathlib import Path

import pandas as pd

from . import DISCLAIMER, models
from .features import macro_features

PROCESSED = Path(__file__).resolve().parents[2] / "data" / "processed"


@lru_cache(maxsize=1)
def _load_data():
    return pd.read_parquet(PROCESSED / "country_year.parquet")


def run_scenario(parameters: dict) -> dict:
    df = _load_data()
    p = models.ScenarioParams(
        country=parameters.get("country", "USA"),
        horizon_years=int(parameters.get("horizon_years", 10)),
        exo_milex_growth=float(parameters.get("exo_milex_growth", 0.0)),
        exo_psi_shift=float(parameters.get("exo_psi_shift", 0.0)),
        seed=int(parameters.get("seed", 7)),
    )
    traj = models.simulate_trajectory(df, p)
    label = models.label_trajectory(traj)

    macro = macro_features(df[df["country"] == p.country].sort_values("year"))
    constraints = {
        "country": p.country,
        "treaty_status_score_now": float(macro["treaty_status_score"].iloc[-1]),
        "alliance_memberships_now": str(df[df["country"] == p.country].sort_values("year").iloc[-1]["alliance_memberships"]),
        "horizon_years": p.horizon_years,
    }
    return dict(
        trajectory=traj.to_dict(orient="records"),
        trajectory_label=label,
        constraints_acknowledged=constraints,
        ethical_disclaimer=DISCLAIMER,
    )
