"""Smoke + ethical-gating tests (RESEARCH-ONLY).

Research and contingency simulation using published-constraint-only data.
No operational outputs, no targeting assistance, no autonomous-weapons relevance.
"""
from pathlib import Path

import pandas as pd
import pytest
from fastapi.testclient import TestClient

from api.main import app, DISCLAIMER

client = TestClient(app)
ROOT = Path(__file__).resolve().parents[1]


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["ethical_disclaimer"] == DISCLAIMER


def test_scenario_smoke():
    payload = dict(country="USA", horizon_years=5, exo_milex_growth=0.01,
                   exo_psi_shift=0.0, seed=11)
    r = client.post("/scenario", json=payload)
    assert r.status_code == 200
    body = r.json()
    assert body["ethical_disclaimer"] == DISCLAIMER
    assert isinstance(body["trajectory"], list) and len(body["trajectory"]) == 5
    assert "constraints_acknowledged" in body


def test_schema_gate_rejects_prohibited_columns():
    from contingency_research.data import _validate_columns
    bad = pd.DataFrame({"country": ["USA"], "year": [2020], "target_coords": [0]})
    with pytest.raises(ValueError):
        _validate_columns(bad)


def test_disclaimer_present_in_required_files():
    """CI gate: every doc / source-file header / model card carries the canonical disclaimer."""
    needed = [
        "README.md",
        "CLAUDE.md",
        "docs/01_business_requirements.md",
        "docs/02_feasibility_study.md",
        "docs/03_methodology.md",
        "docs/04_evaluation.md",
        "data/data_card.md",
        "data/data_sources.md",
        "mlops/model_card.md",
        "src/contingency_research/__init__.py",
        "src/contingency_research/data.py",
        "src/contingency_research/features.py",
        "src/contingency_research/models.py",
        "src/contingency_research/serve.py",
        "api/main.py",
    ]
    needle = "No operational outputs, no targeting assistance, no autonomous-weapons relevance"
    for rel in needed:
        text = (ROOT / rel).read_text()
        assert needle in text, f"missing disclaimer in {rel}"
