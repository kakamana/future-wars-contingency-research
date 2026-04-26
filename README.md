# Future Wars Contingency — Ethical Simulation (RESEARCH-ONLY)

> **Research and contingency simulation using published-constraint-only data. No operational outputs, no targeting assistance, no autonomous-weapons relevance.**

> An agent-based simulation over treaty / alliance / public-statement constraints, with a trajectory model for hypothetical de-escalation or escalation paths. Methodology follows the ethical-feasibility framework in `docs/03_methodology.md` §5.

![Python](https://img.shields.io/badge/python-3.11-blue) ![FastAPI](https://img.shields.io/badge/FastAPI-0.110-009688) ![Next.js](https://img.shields.io/badge/Next.js-14-black) ![Research-Only](https://img.shields.io/badge/scope-research--only-critical)

---

> **RESEARCH-ONLY DISCLAIMER**
>
> Research and contingency simulation using published-constraint-only data.
> No operational outputs, no targeting assistance, no autonomous-weapons relevance.

---

## Why this project
- Public-policy / academic discussion of conflict trajectories typically uses **either** narrative scenarios **or** highly-restricted classified analysis. There is room for an open, **published-constraint-only** simulator that lets a researcher reason about treaty / alliance / public-statement dynamics — without ever touching targeting, weapons-effectiveness, or operational data.
- This project is a methodology demonstration, not a tool for any operational use.

## Table of contents
- [Business Requirements](./docs/01_business_requirements.md)
- [Feasibility Study (incl. ethical-feasibility §5)](./docs/02_feasibility_study.md)
- [Methodology — ABM + treaty graph + trajectory classifier](./docs/03_methodology.md)
- [Evaluation Plan](./docs/04_evaluation.md)
- [Data card](./data/data_card.md) · [Data sources](./data/data_sources.md)
- [Notebooks](./notebooks/) · [Source](./src/contingency_research/) · [API](./api/main.py) · [UI](./ui/app/page.tsx)
- [CLAUDE.md](./CLAUDE.md)

## Headline outputs (illustrative)

| Output | Notes |
|---|---|
| Scenario trajectory (sequence of state transitions) | Always paired with constraints acknowledged |
| Constraints acknowledged | Treaty status, alliance memberships, public-statement index |
| Ethical disclaimer | Returned in every API response |

## Quickstart

```bash
pip install -e ".[dev]"
python -m contingency_research.data
jupyter lab notebooks/
uvicorn api.main:app --reload
cd ui && npm install && npm run dev
```

## Stack
Python · pandas · networkx · scipy · scikit-learn · FastAPI · Next.js · Tailwind

## Author
Asad — MADS @ University of Michigan · Dubai HR
