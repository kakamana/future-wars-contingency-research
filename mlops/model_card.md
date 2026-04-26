# Model Card — Future Wars Contingency (Ethical Simulation)

> **RESEARCH-ONLY DISCLAIMER**
>
> Research and contingency simulation using published-constraint-only data.
> No operational outputs, no targeting assistance, no autonomous-weapons relevance.

## Intended use
Open research and pedagogical exploration of treaty / alliance / public-statement dynamics. Strictly **research-only**.

## Out of intended use (PROHIBITED)
- Any operational use.
- Any targeting / weapons-effectiveness inference.
- Any kill-chain / autonomy / force-disposition use.
- Any input combination intended to produce such outputs.

## Training data
Synthetic, ≥ 30,000 country-year rows, calibrated to SIPRI / COW / UN-Treaty taxonomies. Schema is gated.

## Model family
- networkx treaty/alliance graph
- scipy + agent-based stylised trajectory simulator
- sklearn LogisticRegression scenario classifier

## Metrics (illustrative, synthetic)
| Metric | Target |
|--------|--------|
| Trajectory reproducibility (same seed) | 100% |
| Disclaimer coverage | 100% |
| Operational-output count | 0 |
| Classifier hold-out accuracy (synthetic labels) | ≥ 0.70 |

## Limitations
- Synthetic data only — no calibrated to specific historical episodes.
- Trajectories are **stylised**, not forecasts.
- Classifier labels are heuristic synthetic constructs.

## Ethical considerations
- Disclaimer in every layer of the project (file headers, docs, API responses, UI banner, model card).
- CI test enforces disclaimer presence in required files.
- CI test enforces schema-gate against prohibited columns.

## Misuse-resistance review (per docs/02 §5)
- API surface reviewed: no parameter combination yields operational, targeting, weapons-effectiveness, or kinetic outputs.
- Result: PASS.
