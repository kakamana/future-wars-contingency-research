"""Feature engineering (RESEARCH-ONLY).

Research and contingency simulation using published-constraint-only data.
No operational outputs, no targeting assistance, no autonomous-weapons relevance.
"""
from __future__ import annotations

import networkx as nx
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

NUMERIC = ["military_expenditure_usd_mn_log", "public_statement_index", "treaty_status_score", "alliance_count"]
CATEGORICAL: list[str] = []  # kept empty by design — categorical is encoded numerically


def encode_treaty_status(s: pd.Series) -> pd.Series:
    return s.map({"active": 1.0, "suspended": 0.5, "withdrawn": 0.0}).fillna(0.5)


def alliance_count(s: pd.Series) -> pd.Series:
    return s.fillna("").apply(lambda x: 0 if not x else len(x.split(",")))


def build_treaty_graph(df: pd.DataFrame, year: int) -> nx.Graph:
    """Synthetic country-pair graph for a given year, weighted by joint alliance membership."""
    sub = df[df["year"] == year].drop_duplicates(subset=["country"])
    G = nx.Graph()
    G.add_nodes_from(sub["country"].tolist())
    members: dict[str, set] = {}
    for _, r in sub.iterrows():
        members[r["country"]] = set(r["alliance_memberships"].split(",")) if r["alliance_memberships"] else set()
    countries = list(members.keys())
    for i, a in enumerate(countries):
        for b in countries[i + 1:]:
            shared = members[a] & members[b]
            if shared:
                G.add_edge(a, b, weight=float(len(shared)))
    return G


def macro_features(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out["military_expenditure_usd_mn_log"] = np.log1p(out["military_expenditure_usd_mn"])
    out["treaty_status_score"] = encode_treaty_status(out["treaty_status"])
    out["alliance_count"] = alliance_count(out["alliance_memberships"])
    return out


def build_feature_pipeline() -> Pipeline:
    return Pipeline(steps=[
        ("pre", ColumnTransformer(transformers=[
            ("num", StandardScaler(), NUMERIC),
        ])),
    ])
