"""Synthetic data generator (RESEARCH-ONLY).

Research and contingency simulation using published-constraint-only data.
No operational outputs, no targeting assistance, no autonomous-weapons relevance.

Generates a country-year table calibrated to SIPRI/COW/UN-Treaty taxonomies. Schema
is gated: prohibited columns will raise.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

DATA_DIR = Path(__file__).resolve().parents[2] / "data"
PROCESSED = DATA_DIR / "processed"

PERMITTED_COLUMNS = {
    "country", "year",
    "military_expenditure_usd_mn",
    "treaty_status",
    "public_statement_index",
    "alliance_memberships",
}

PROHIBITED_TOKENS = (
    "target", "weapon", "kinetic", "kill",
    "force_disposition", "order_of_battle",
    "intelligence", "classified", "autonomy_param",
)

COUNTRIES = [
    "USA", "CHN", "RUS", "IND", "GBR", "FRA", "DEU", "JPN", "KOR", "BRA",
    "ZAF", "NGA", "EGY", "TUR", "IRN", "SAU", "ARE", "ISR", "AUS", "CAN",
    "MEX", "ARG", "ITA", "ESP", "NLD", "POL", "UKR", "PAK", "IDN", "MYS",
]
ALLIANCES = ["ALPHA", "BETA", "GAMMA", "DELTA", "EPSILON", "ZETA"]
TREATY_STATUS_VALUES = ["active", "suspended", "withdrawn"]


def _validate_columns(df: pd.DataFrame) -> None:
    extra = set(df.columns) - PERMITTED_COLUMNS
    if extra:
        raise ValueError(
            f"Schema-gate violation: columns {sorted(extra)} are not in PERMITTED_COLUMNS"
        )
    for col in df.columns:
        for token in PROHIBITED_TOKENS:
            if token in col.lower():
                raise ValueError(
                    f"Schema-gate violation: column '{col}' matches prohibited token '{token}'"
                )


def make_country_year(seed: int = 42) -> pd.DataFrame:
    """30k+ rows: 30 countries × 41 years × 25 country-year augmentations."""
    rng = np.random.default_rng(seed)
    base_rows = []
    years = np.arange(1990, 2031)
    for c in COUNTRIES:
        country_base_milex = rng.lognormal(mean=8.5, sigma=1.4)  # USD mn
        for y in years:
            milex = country_base_milex * (1 + 0.04 * (y - 1990) + rng.normal(0, 0.05))
            psi = float(np.clip(0.5 + 0.2 * np.sin((y - 1990) / 6) + rng.normal(0, 0.08), 0, 1))
            ts_choice = rng.choice(TREATY_STATUS_VALUES, p=[0.7, 0.2, 0.1])
            allies = ",".join(sorted(rng.choice(ALLIANCES, size=rng.integers(1, 4), replace=False)))
            base_rows.append(dict(
                country=c, year=int(y),
                military_expenditure_usd_mn=float(max(milex, 0.0)),
                treaty_status=ts_choice,
                public_statement_index=psi,
                alliance_memberships=allies,
            ))
    base = pd.DataFrame(base_rows)

    # Augment with country-year scenario duplicates (different stylised parameter draws)
    augmented = []
    for k in range(25):
        boot = base.copy()
        boot["military_expenditure_usd_mn"] = boot["military_expenditure_usd_mn"] * np.exp(rng.normal(0, 0.05, len(boot)))
        boot["public_statement_index"] = (boot["public_statement_index"] + rng.normal(0, 0.03, len(boot))).clip(0, 1)
        augmented.append(boot)
    df = pd.concat([base, *augmented], ignore_index=True)
    _validate_columns(df)
    return df


def write_processed() -> Path:
    PROCESSED.mkdir(parents=True, exist_ok=True)
    df = make_country_year()
    out = PROCESSED / "country_year.parquet"
    df.to_parquet(out, index=False)
    return out


if __name__ == "__main__":
    p = write_processed()
    print(f"wrote -> {p}")
