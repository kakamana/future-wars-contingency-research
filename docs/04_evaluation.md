# Evaluation Plan — Future Wars Contingency (Ethical Simulation)

> **RESEARCH-ONLY DISCLAIMER**
>
> Research and contingency simulation using published-constraint-only data.
> No operational outputs, no targeting assistance, no autonomous-weapons relevance.

## 1. Reproducibility
- Given the same seed, the simulator must return identical trajectories.
- Test: `tests/test_smoke.py::test_scenario_deterministic`.

## 2. Disclaimer coverage
- Every doc / source-file header / API response / UI screen carries the disclaimer.
- Test: a CI check greps for the canonical disclaimer string in each required file.

## 3. Schema gating
- The simulator MUST refuse columns not in the permitted list.
- Test: passing a forbidden column yields a `ValueError`.

## 4. Trajectory quality
- Visual sanity check: trajectory length matches requested horizon, state vectors are within plausible ranges.
- Classifier: held-out accuracy ≥ 0.70 on synthetic-label proxy (status-quo vs escalation vs de-escalation).

## 5. Misuse-resistance review
- Manual review of API surface and parameter space confirms there is no parameter combination that yields targeting, weapons-effectiveness, or operational outputs.
- Outcome: documented PASS in `mlops/model_card.md`.
