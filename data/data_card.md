# Data Card — #131 Future Wars Contingency

> **RESEARCH-ONLY DISCLAIMER**
>
> Research and contingency simulation using published-constraint-only data.
> No operational outputs, no targeting assistance, no autonomous-weapons relevance.

## Composition
Synthetic country-year records, ≥ 30,000 rows, calibrated to the schema of public datasets (SIPRI / COW / UN Treaty Series taxonomies).

## Schema (PERMITTED COLUMNS ONLY)

| Column | Type | Description |
|---|---|---|
| `country` | str | ISO-3 country code |
| `year` | int | Year (1990–2030) |
| `military_expenditure_usd_mn` | float | SIPRI-style published-constraint total |
| `treaty_status` | str | `active` / `suspended` / `withdrawn` (aggregated mean encoded as fraction) |
| `public_statement_index` | float | [0,1] proxy for diplomatic temperature |
| `alliance_memberships` | str | comma-separated bloc names |

## PROHIBITED COLUMNS (MUST NEVER APPEAR)
- target coordinates / target lists
- weapons-system effectiveness numbers
- force-disposition / order-of-battle data
- intelligence-collection or classified material
- kill-chain / autonomy parameters

## PII
None.

## Reproducing
```bash
python -m contingency_research.data
```
Deterministic with seed=42. Schema-gate enforced.
