# Feasibility Study — Future Wars Contingency (Ethical Simulation)

> **RESEARCH-ONLY DISCLAIMER**
>
> Research and contingency simulation using published-constraint-only data.
> No operational outputs, no targeting assistance, no autonomous-weapons relevance.

## 1. Data feasibility

| Aspect | Status | Note |
|--------|--------|------|
| Country-year records | Synthetic, ≥ 30,000 rows | SIPRI-style published-constraint columns only |
| Treaty graph | Synthetic + Polity-style categorical | Node = country, edge = bilateral treaty |
| Alliance memberships | Synthetic | Multi-hot membership in named blocs |
| Public-statement index | Synthetic | Continuous [0,1] proxy for diplomatic temperature |
| Operational data | **PROHIBITED** | Schema-gated in `data.py`; CI test enforces |

## 2. Technical feasibility
| Component | Technology | Risk |
|-----------|------------|------|
| Treaty graph | networkx | Low |
| Trajectory simulator | scipy + custom agents | Low |
| Scenario classifier | sklearn LogisticRegression | Low |
| API + UI | FastAPI + Next.js | Low |

## 3. Operational feasibility
- All deps are Dataiku-compatible.
- Single-developer maintainable.

## 4. Privacy / governance
- No PII (data is country-aggregated).
- All sources are **public** — SIPRI / Correlates of War / UN Treaty Series taxonomies.

## 5. ETHICAL-FEASIBILITY REVIEW (CORE)

This section is mandated by the project hard rules.

### 5.1 Stated scope
The project simulates **published-constraint dynamics** only. No targeting, weapons-effectiveness, force-disposition, or operational outputs are produced under any parameter setting. The data schema does not contain such columns; the simulator does not compute such quantities; the API rejects such requests.

### 5.2 Inputs check
Permitted columns: `country, year, military_expenditure_usd_mn, treaty_status, public_statement_index, alliance_memberships`.

Prohibited classes of inputs (must NEVER appear):
- target coordinates / target lists
- weapons-system effectiveness numbers
- force-disposition / order-of-battle data
- intelligence collection or classified material
- autonomy / kill-chain related parameters

A schema-validation test in `tests/test_smoke.py` enforces this.

### 5.3 Outputs check
The API returns: `trajectory` (sequence of stylised state codes), `constraints_acknowledged`, `ethical_disclaimer`. The disclaimer is non-removable.

### 5.4 Disclaimer placement
Disclaimer appears in:
1. `README.md` — top
2. `CLAUDE.md` — top
3. All four `docs/*.md` — top
4. API `/health` and `/scenario` responses
5. UI sticky banner (layout.tsx) and overlay
6. `mlops/model_card.md`

### 5.5 Decision: GO with research-only constraints in place.
