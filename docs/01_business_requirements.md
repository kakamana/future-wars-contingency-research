# Business Requirements — Future Wars Contingency (Ethical Simulation)

> **RESEARCH-ONLY DISCLAIMER**
>
> Research and contingency simulation using published-constraint-only data.
> No operational outputs, no targeting assistance, no autonomous-weapons relevance.

## 1. Problem Statement
Open-source academic and policy work on conflict trajectories typically lacks an interactive, **published-constraint-only** simulator. Researchers want a tool to reason about how treaty status, alliance memberships, and public-statement intensity might evolve under different stylised parameter settings — **without** any operational, targeting, or weapons-effectiveness modelling. This project supplies that simulator and explicitly disclaims any operational use.

## 2. Stakeholders
| Role | Interest | Success criterion |
|------|----------|-------------------|
| Conflict-studies researcher | Run reproducible scenarios | Trajectories deterministic given seed |
| Policy analyst (academic) | Compare diplomatic vs escalation paths | Trajectory length & state-coverage adequate |
| Ethics reviewer | Verify no operational outputs are produced | Zero columns referencing targets, weapons, kinetic effects |
| End-user | Understand limits of the model | Disclaimer present at every layer |

## 3. Business Objectives
1. Deliver a **scenario simulator** keyed on published-constraint inputs only.
2. Produce a **trajectory** (state sequence) and a **constraints-acknowledged** summary.
3. **Disclaimer present** at every layer (file headers, docs, API responses, UI banners, model card).
4. Pass an explicit **ethical-feasibility review** documented in `docs/02_feasibility_study.md` §5.

## 4. KPIs
| KPI | Target |
|-----|--------|
| Disclaimer coverage | 100% of files / endpoints / screens |
| Scenario reproducibility | identical output given seed |
| Operational-output count | **0** |
| Ethics review pass | YES |

## 5. Scope
**In scope:** treaty / alliance / public-statement constraints; macro military expenditure (SIPRI-style published totals); scenario simulation at the country-pair level.
**Out of scope:** any targeting, weapons-effectiveness, kinetic-effect, force-disposition, classified intelligence, or operational-decision support.

## 6. Constraints & Assumptions
- **No operational outputs.** The pipeline rejects parameters that would request such outputs.
- **All inputs are published-constraint-only.** Synthesised in `data.py`, calibrated to public categorical schemas.
- **Compute:** CPU-only.

## 7. Risks
| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|------------|
| Misuse as an operational tool | High | Catastrophic | Disclaimer at every layer + scope blocked in API + ethical-feasibility §5 review |
| Model interpreted as forecast | Medium | High | Trajectory presented with explicit "stylised — not a forecast" framing |
| Data bleeds into operational columns | Low | Catastrophic | Schema gate in `data.py`; CI test verifies absence |

## 8. Timeline
- Week 1 — synthetic SIPRI-style data + treaty graph
- Week 2 — agent-based simulation + trajectory classifier
- Week 3 — API + UI with disclaimer banners
- Week 4 — ethical-feasibility review writeup
