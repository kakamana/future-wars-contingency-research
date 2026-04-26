# Methodology — Future Wars Contingency (Ethical Simulation)

> **RESEARCH-ONLY DISCLAIMER**
>
> Research and contingency simulation using published-constraint-only data.
> No operational outputs, no targeting assistance, no autonomous-weapons relevance.

Three layers, all on **published-constraint-only data**:
1. **Treaty / alliance graph** (networkx).
2. **Stylised trajectory simulator** (scipy + agent-based).
3. **Scenario classifier** (sklearn) labelling a trajectory as `de-escalation | status-quo | escalation`.

> Notebook fallback: pandas + networkx + scipy + sklearn so the simulation is reproducible in Dataiku DSS without any non-standard package.

---

## 1. Treaty / alliance graph

Let $G = (V, E_T \cup E_A)$ where:
- $V$ = countries
- $E_T$ = bilateral treaty edges with attribute `status` ∈ {active, suspended, withdrawn}
- $E_A$ = alliance bloc memberships represented as star-graphs centred on bloc names.

We compute centrality (degree, betweenness, eigenvector) per country as a **proxy** for diplomatic embeddedness — NOT a power score, NOT an operational metric.

## 2. Stylised trajectory simulator

For each country $c$ and year $t$, the state vector $s_t^c$ contains:
- `military_expenditure_usd_mn` (log-scaled)
- `public_statement_index` ∈ [0, 1]
- `treaty_status_score` ∈ [0, 1] (mean of active treaty fractions)
- `alliance_count`

Update rule (one stylised step):

$$ s_{t+1}^c = s_t^c + \Delta\text{exo} + \sum_{c' \in N(c)} w_{cc'} (s_t^{c'} - s_t^c) + \epsilon_t $$

where $\Delta\text{exo}$ is a scenario-injected exogenous perturbation, $w_{cc'}$ is an interaction weight derived from the treaty/alliance graph, and $\epsilon_t \sim \mathcal{N}(0, \sigma^2)$ is small Gaussian noise. **No kinetic / operational dynamics are modelled.**

## 3. Scenario classifier

For each simulated trajectory, we compute three macro-features:
- mean change in `public_statement_index`
- count of treaty status downgrades
- net change in `alliance_count`

A multinomial **logistic regression** (sklearn) maps these to one of `de-escalation | status-quo | escalation`.

## 4. Constraints acknowledged

Every API response includes:
- the count of active treaties applied
- the alliance memberships used
- the disclaimer string

This is a feature, not a footer — the consumer can audit which constraints shaped a given trajectory.

## 5. Ethical framework (referenced from docs/02 §5)

This methodology is explicitly **research-only**. Inputs are restricted by schema; outputs do not include any targeting, weapons-effectiveness, or operational quantities; the disclaimer is non-removable from API and UI.

## 6. References

- SIPRI — *Military Expenditure Database* (annual public dataset).
- Correlates of War (COW) project — alliance dataset taxonomy.
- UN Treaty Series — bilateral / multilateral treaty schema.
- Schelling, *The Strategy of Conflict*, 1960 (theoretical framing only).
- Axelrod, *The Evolution of Cooperation*, 1984 (game-theoretic framing only).
