"""Models (RESEARCH-ONLY).

Research and contingency simulation using published-constraint-only data.
No operational outputs, no targeting assistance, no autonomous-weapons relevance.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.pipeline import Pipeline

from .features import build_feature_pipeline, macro_features

MODEL_DIR = Path(__file__).resolve().parents[2] / "models"
MODEL_DIR.mkdir(parents=True, exist_ok=True)


@dataclass
class ScenarioParams:
    country: str
    horizon_years: int = 10
    exo_milex_growth: float = 0.0
    exo_psi_shift: float = 0.0
    seed: int = 7
    constraints: dict = field(default_factory=dict)


def simulate_trajectory(df: pd.DataFrame, params: ScenarioParams) -> pd.DataFrame:
    """Stylised step: state_{t+1} = state_t + exo + neighbour-pull + ε.

    Returns one row per step with the published-constraint columns only.
    """
    rng = np.random.default_rng(params.seed)
    macro = macro_features(df)
    state_now = macro[(macro["country"] == params.country)].sort_values("year").iloc[-1].copy()
    rows = []
    for k in range(params.horizon_years):
        milex_next = state_now["military_expenditure_usd_mn"] * (1 + params.exo_milex_growth + rng.normal(0, 0.02))
        psi_next = float(np.clip(state_now["public_statement_index"] + params.exo_psi_shift + rng.normal(0, 0.03), 0, 1))
        ts_drift = float(np.clip(state_now["treaty_status_score"] + rng.normal(0, 0.02), 0, 1))
        rows.append(dict(
            step=k + 1,
            military_expenditure_usd_mn=float(max(milex_next, 0.0)),
            public_statement_index=psi_next,
            treaty_status_score=ts_drift,
        ))
        state_now["military_expenditure_usd_mn"] = milex_next
        state_now["public_statement_index"] = psi_next
        state_now["treaty_status_score"] = ts_drift
    return pd.DataFrame(rows)


def label_trajectory(traj: pd.DataFrame) -> str:
    """Heuristic synthetic label for the classifier training set."""
    delta_psi = traj["public_statement_index"].iloc[-1] - traj["public_statement_index"].iloc[0]
    delta_milex = traj["military_expenditure_usd_mn"].iloc[-1] / max(traj["military_expenditure_usd_mn"].iloc[0], 1)
    if delta_psi < -0.1 and delta_milex < 1.05:
        return "de-escalation"
    if delta_psi > 0.1 or delta_milex > 1.20:
        return "escalation"
    return "status-quo"


def build_classifier_training_set(df: pd.DataFrame, n_samples: int = 1_000, seed: int = 0) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    countries = df["country"].unique()
    rows = []
    for i in range(n_samples):
        c = rng.choice(countries)
        params = ScenarioParams(
            country=c,
            horizon_years=int(rng.integers(5, 15)),
            exo_milex_growth=float(rng.normal(0.02, 0.05)),
            exo_psi_shift=float(rng.normal(0.0, 0.05)),
            seed=int(rng.integers(0, 2**31)),
        )
        traj = simulate_trajectory(df, params)
        rows.append(dict(
            mean_psi=float(traj["public_statement_index"].mean()),
            delta_psi=float(traj["public_statement_index"].iloc[-1] - traj["public_statement_index"].iloc[0]),
            milex_growth=float(traj["military_expenditure_usd_mn"].iloc[-1] / max(traj["military_expenditure_usd_mn"].iloc[0], 1)),
            label=label_trajectory(traj),
        ))
    return pd.DataFrame(rows)


def train_scenario_classifier(training: pd.DataFrame) -> tuple[LogisticRegression, dict]:
    X = training[["mean_psi", "delta_psi", "milex_growth"]].values
    y = training["label"].values
    clf = LogisticRegression(multi_class="multinomial", max_iter=500)
    clf.fit(X, y)
    metrics = {"train_accuracy": float(accuracy_score(y, clf.predict(X)))}
    return clf, metrics


def save(obj, name: str) -> Path:
    path = MODEL_DIR / name
    joblib.dump(obj, path)
    return path


def load(name: str):
    return joblib.load(MODEL_DIR / name)
