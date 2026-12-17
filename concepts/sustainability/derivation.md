# Derivations: Energy Sustainability

- **Concept ID:** `energy.fundamentals.sustainability`
- **Version:** `0.1.0`

## Derivation 1: Functional-Unit Normalization and Cradle-to-Grave Emissions Intensity

- **Starting Physical Principle:** Mass balance of greenhouse gas emissions normalized to a standardized functional unit under ISO 14040/14044 (`iso2006lca14040`, `iso2006lca14044`, `heath2012lcaharm`).
- **Variables and Units:** Species masses $m_i$ [kg], dimensionless $\text{GWP}_i$ [1], stage emissions $E_{\text{up}}, E_{\text{op}}, E_{\text{down}}$ [kg CO₂e], lifetime delivered electricity $E_{\text{life}}$ [kWh], emissions intensity $\text{EF}_{\text{LC}}$ [g CO₂e/kWh].
- **System Boundary:** Complete cradle-to-grave life cycle from raw resource extraction through end-of-life decommissioning.
- **Assumptions:** Linear radiative-forcing equivalence over fixed horizon $H$ (e.g., 100 yr); strictly positive lifetime energy $E_{\text{life}} > 0$.

**Step-by-Step Derivation:**
1. Aggregate multi-gas mass flows at each life-cycle stage using consistent GWP factors:
   $$m_{\text{CO}_2\text{e}} = \sum_i m_i \cdot \text{GWP}_i$$
2. Sum cradle-to-grave emissions across non-overlapping life-cycle phases: $M_{\text{total}} = E_{\text{up}} + E_{\text{op}} + E_{\text{down}}$ [kg CO₂e].
3. Convert kilograms to grams (× 10³ g/kg) and normalize by the functional unit denominator $E_{\text{life}}$ [kWh]:
   $$\text{EF}_{\text{LC}} = \frac{1000\,(E_{\text{up}} + E_{\text{op}} + E_{\text{down}})}{E_{\text{life}}} \quad \left[\frac{\text{g CO}_2\text{e}}{\text{kWh}}\right]$$

- **Dimensional Consistency:** [g]/[kWh] represents mass per unit energy ($\text{L}^{-2}\text{T}^2$ in coherent SI kg/J, scaled by 1000 / 3.6×10⁶).
- **Limitations:** Ignores temporal emission timing within the asset's lifetime (dynamic LCA) and carries GWP physical uncertainty (e.g., ±10.4 on fossil CH₄ GWP-100 in `ipcc2025ar6errata`).
- **References:** `iso2006lca14040`, `forster2021ipccar6wg1`, `ipcc2025ar6errata`, `nrel2021lcaharmonization`.

## Derivation 2: Generation-Weighted Average Emissions Intensity of an Electricity Mix

- **Starting Physical Principle:** Additivity of total mass emissions and total delivered electrical energy across $M$ generators supplying a bounded grid over a period (`clarke2022ipccar6wg3`).
- **Variables and Units:** Electricity delivered by source $j$: $E_j \ge 0$ [kWh] with $E_{\text{tot}} = \sum_{j=1}^M E_j > 0$; emissions intensity $\text{EF}_j \ge 0$ [g CO₂e/kWh]; energy share $s_j = E_j / E_{\text{tot}}$ [1].

**Step-by-Step Derivation:**
1. Total emissions from source $j$ are $M_j = E_j\,\text{EF}_j$ [g CO₂e].
2. Total system emissions are $M_{\text{tot}} = \sum_{j=1}^M E_j\,\text{EF}_j$.
3. Dividing by total delivered electricity $E_{\text{tot}}$:
   $$\overline{\text{EF}} = \frac{M_{\text{tot}}}{E_{\text{tot}}} = \frac{\sum_{j=1}^M E_j\,\text{EF}_j}{\sum_{j=1}^M E_j} = \sum_{j=1}^M s_j\,\text{EF}_j$$
   where $\sum_j s_j = 1$ and $s_j \ge 0$, proving $\min_j(\text{EF}_j) \le \overline{\text{EF}} \le \max_j(\text{EF}_j)$.

- **Dimensional Consistency:** kWh cancels in the ratio, leaving $[\overline{\text{EF}}]$ = g CO₂e/kWh.
- **Limitations:** Represents *average* grid intensity rather than *marginal* emissions displaced by a new generator or storage dispatch.
- **References:** `iso2006lca14044`, `nrel2021lcaharmonization`, `clarke2022ipccar6wg3`.

## Derivation 3: Conceptual Energy Payback Time (EPBT)

- **Starting Physical Principle:** Energy accounting ratio comparing cumulative upfront/lifecycle embodied energy investment against annual net useful energy return (`unece2021lca`).
- **Variables and Units:** Embodied energy $E_{\text{embodied}} \ge 0$ [MJ], annual net energy output $E_{\text{annual,net}} > 0$ [MJ/yr], payback time EPBT [yr].
- **Assumptions:** Identical energy-quality basis (both primary-energy equivalent or both final-energy basis); steady annual output.

**Step-by-Step Derivation:**
1. Cumulative net energy delivered after time $t$ [yr] is $E_{\text{cum}}(t) = E_{\text{annual,net}}\cdot t$.
2. Setting $E_{\text{cum}}(\text{EPBT}) = E_{\text{embodied}}$ yields:
   $$\text{EPBT} = \frac{E_{\text{embodied}}}{E_{\text{annual,net}}}$$

- **Dimensional Consistency:** [MJ]/[MJ/yr] = yr (time dimension T).
- **Limitations:** Mixing primary thermal energy in the numerator with raw electrical joules in the denominator without explicit primary-energy conversion factors creates misleading EPBT ratios.
- **References:** `unece2021lca`, `iso2006lca14044`.
