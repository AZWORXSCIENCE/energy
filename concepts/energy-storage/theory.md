# Energy Storage

## 1. Concept ID and Version

- **Concept ID:** `energy.fundamentals.energy-storage`
- **Version:** `0.1.0`
- **Domain:** `energy`
- **Schema Version:** `1.2.0`
- **Validation Level:** `L0` (`draft-active`)

## 2. Introduction

Energy storage converts energy from an available form (frequently electrical or thermal energy) into a storable physical state during periods of surplus supply and converts it back into useful energy when demand exceeds instantaneous supply (`chen2009storage`, `luo2015storage`). Rather than generating net new primary energy, storage acts as a **time-shifting reservoir** that decouples when energy is produced from when it is consumed—an essential capability for electricity grids integrating variable solar and wind resources (`dunn2011gridstorage`, `denholm2021nrelstorage`).

## 3. Scientific Motivation

Energy systems—particularly electric power grids—must continuously balance supply and demand. Because solar output peaks at midday and wind varies across synoptic weather patterns, mismatch between generation and load causes either curtailment (unused surplus) or unserved demand. Modeling storage cleanly requires separating **energy capacity** (how much energy fits in the reservoir) from **power capacity** (how fast energy enters or exits), accounting for round-trip and standby losses, and understanding physical trade-offs across storage mechanisms (`luo2015storage`, `irena2017storage`). Storage operational requirements also vary widely across timescales—from seconds-scale frequency response and 2–6 h diurnal peaking shifts up to multi-day weather lulls and seasonal deficits—meaning no single storage category is optimal across all variability regimes (`denholm2021nrelstorage`, `irena2017storage`).

## 4. Definitions

- **Energy Capacity ($E_{\text{cap}}$):** Maximum usable quantity of energy that a storage system can hold (J, kWh, or MWh) (`nrel2021lcaharmonization`).
- **Power Capacity ($P_{\text{rated}}$):** Maximum rate at which energy can be charged into or discharged from storage (W, kW, or MW) (`nrel2021lcaharmonization`).
- **Storage Duration ($t_{\text{dur}}$):** Nominal time a fully charged system can discharge continuously at rated power, $t_{\text{dur}} = E_{\text{cap}} / P_{\text{rated}}$ (s or h) (`denholm2021nrelstorage`).
- **Abstract Storage State ($E_t$) and State of Charge ($\text{SoC}_t$):** Stored energy at step $t$ ($0 \le E_t \le E_{\text{cap}}$) and its dimensionless fraction $\text{SoC}_t = E_t / E_{\text{cap}} \in [0, 1]$.
- **Round-Trip Efficiency ($\eta_{\text{RT}}$):** Ratio of total useful energy delivered during discharge to total energy supplied during charging over a complete cycle returning to the same state (`luo2015storage`, `irena2017storage`).
- **Self-Discharge ($\delta$):** Gradual loss of stored energy over time during idle standby (e.g., thermal leakage, mechanical bearing drag, parasitic heating, or electrochemical side reactions) (`luo2015storage`, `irena2017storage`).

## 5. Learning Objectives

1. Distinguish energy capacity, power capacity, nominal discharge duration, and state of charge.
2. Derive and compute ideal round-trip efficiency and discrete-time storage state transitions with self-discharge.
3. Verify exact energy conservation across multi-step bounded storage simulations including curtailment and shortfall.
4. Compare electrochemical, gravitational, thermal, and mechanical storage categories conceptually.
5. Assess material demand, life-cycle emissions, and modeling limitations of idealized storage representations.

## 6. Physical Principles

1. **Net Energy Consumer by the Second Law:** Because charging, standby retention, and discharging all involve irreversible conversion losses ($\eta_{\text{RT}} < 1$ and $\delta \ge 0$), every real storage system returns *less* energy than it absorbs. Total energy remains strictly conserved because the missing energy exits as dissipated heat (`jaffe2018physics`).
2. **Decoupling of Energy and Power:** In some storage systems (e.g., pumped-storage hydropower reservoirs, flow-battery electrolyte tanks, or thermal tanks), energy capacity ($E_{\text{cap}}$) scales with reservoir volume while power capacity ($P_{\text{rated}}$) scales independently with turbine/pump or electrochemical stack size (`luo2015storage`, `dunn2011gridstorage`). In modular closed cells (e.g., conventional Li-ion packs), energy and power scale more closely together unless power electronics are sized separately.

## 7. Mathematical Foundations

In a discrete-time bounded energy-accounting model, applying standby self-discharge fraction $\delta \in [0, 1)$ at the start of step $t$ leaves $E_t' = (1 - \delta)E_t$ and standby loss $L_{\text{self},t} = \delta E_t$. If accepted external charging energy is $E_{\text{chg},t} \ge 0$ (or delivered discharging energy is $E_{\text{dis},t} \ge 0$, mutually exclusive):

$$E_{t+1} = (1 - \delta)E_t + \eta_{\text{chg}} E_{\text{chg},t} - \frac{E_{\text{dis},t}}{\eta_{\text{dis}}}, \qquad 0 \le E_{t+1} \le E_{\text{cap}}$$

Bounding enforces upper capacity headroom $E_{\text{chg},t} \le (E_{\text{cap}} - E_t')/\eta_{\text{chg}}$ (excess requested input is curtailed) and lower availability $E_{\text{dis},t} \le \eta_{\text{dis}} E_t'$ (excess requested demand is unserved). Summing over $t = 0, \dots, T-1$ yields exact global conservation:

$$E_0 + \sum_{t=0}^{T-1} E_{\text{chg},t} = E_T + \sum_{t=0}^{T-1} E_{\text{dis},t} + \sum_{t=0}^{T-1}\left(L_{\text{self},t} + L_{\text{chg},t} + L_{\text{dis},t}\right)$$

where $L_{\text{chg},t} = (1 - \eta_{\text{chg}})E_{\text{chg},t}$ and $L_{\text{dis},t} = \left(\frac{1}{\eta_{\text{dis}}} - 1\right)E_{\text{dis},t}$.

## 8. Equations and Units

| Quantity | Symbol | Coherent SI Unit | Common Sector Equivalent |
| :--- | :---: | :---: | :--- |
| Energy capacity / state | $E_{\text{cap}}, E_t$ | J | kWh, MWh, GWh (1 MWh = 3.6 GJ) |
| Rated power capacity | $P_{\text{rated}}$ | W | kW, MW, GW |
| Nominal duration | $t_{\text{dur}}$ | s | h ($t_{\text{dur}}[\text{h}] = E_{\text{cap}}[\text{MWh}] / P_{\text{rated}}[\text{MW}]$) |
| Efficiencies, SoC, $\delta$ | $\eta_{\text{chg}}, \eta_{\text{dis}}, \eta_{\text{RT}}, \text{SoC}, \delta$ | 1 (dimensionless) | % |

## 9. Idealized Energy Models and Storage Categories

| Storage Category | Stored Physical Form | Representative Conceptual Systems | Qualitative Characteristics & Empirical Context |
| :--- | :--- | :--- | :--- |
| **Gravitational** | Gravitational potential ($E_p = mgh$) | Pumped-storage hydropower (PSH) | Historically dominant global bulk storage (>150 GW globally by end-2016; ~24 GW U.S. stationary storage mostly PSH as of 2021); ~70%–85% cycle efficiency, >40 yr life; geographically site-constrained (`luo2015storage`, `irena2017storage`, `denholm2021nrelstorage`). |
| **Electrochemical** | Reversible chemical redox potential | Lithium-ion, redox flow, sodium-based batteries | Fastest-growing commercially available power-sector technology in 2023 (deployments >2× YoY) (`iea2024batteries`); Li-ion offers high energy density (>200 Wh/L avg, up to 620–735 Wh/L cells), flow batteries decouple energy/power at <100 Wh/L, high-temp NaS incurs ~3% rated power thermal standby (`irena2017storage`, `dunn2011gridstorage`). |
| **Mechanical** | Kinetic (rotation) or elastic/pressure work | Flywheels, Compressed Air (CAES) | Flywheels: fast response, high power density, short duration, higher self-discharge; CAES: large cavern scale, lower round-trip efficiency (~42%–54% in historical diabatic/recuperated plants) (`luo2015storage`, `chen2009storage`). |
| **Thermal** | Sensible heat, latent phase change, thermochemical | Molten salt, chilled water, ice, liquid air (LAES) | Stores heat or cold directly for buildings, industry, or concentrating solar power; subject to continuous thermal standby dissipation (`luo2015storage`, `irena2017storage`). |

## 10. Worked Examples

All numerical calculations use explicitly synthetic classroom inputs.

**Example 1 — Duration, Round-Trip Efficiency, and Gravitational Reference:**
- Synthetic system with $E_{\text{cap}}$ = 36 GJ (10 MWh) and $P_{\text{rated}}$ = 2.5 MW: $t_{\text{dur}}$ = 3.6 × 10¹⁰ / (2.5 × 10⁶) = 14,400 s = 4.0 h.
- With $\eta_{\text{chg}}$ = 0.90 and $\eta_{\text{dis}}$ = 0.90 (zero standby): $\eta_{\text{RT}}$ = 0.90 × 0.90 = 0.81 (81.0%).
- Idealized gravitational potential of 10⁶ kg (1000 m³) of water raised by $h$ = 100 m ($g$ = 9.80665 m/s²): $E_p$ = 980.665 MJ ≈ 272.41 kWh (before hydraulic and electromechanical losses).

**Example 2 — Two-Step Abstract Bounded Accounting with Self-Discharge:**
Parameters: $E_0$ = 200 J, $E_{\text{cap}}$ = 1000 J, $\eta_{\text{chg}}$ = 0.80, $\eta_{\text{dis}}$ = 0.80, $\delta$ = 0.10/step, synthetic commands [+500 J, −400 J]:
1. **Step 1 (charge request +500 J):** Self-discharge $L_{\text{self},0}$ = 0.10 × 200 = 20 J, leaving 180 J. Headroom is 820 J (max input 820 / 0.80 = 1025 J ≥ 500 J), so full 500 J is accepted, adding 0.80 × 500 = 400 J ($L_{\text{chg},0}$ = 100 J). State: $E_1$ = 180 + 400 = 580 J.
2. **Step 2 (discharge request −400 J):** Self-discharge $L_{\text{self},1}$ = 0.10 × 580 = 58 J, leaving 522 J. Max deliverable output is 0.80 × 522 = 417.6 J ≥ 400 J, so full 400 J is delivered by drawing 400 / 0.80 = 500 J ($L_{\text{dis},1}$ = 100 J). State: $E_2$ = 522 − 500 = 22 J ($\text{SoC}_2$ = 2.2%).
3. **Global Conservation Check:** Total inflow + initial = 200 + 500 = 700 J. Final + output + losses = 22 + 400 + (78 + 100 + 100) = 700 J (residual = 0.0 J).

**Example 3 — Capacity Clamping:** If $E_0$ = 800 J, $E_{\text{cap}}$ = 1000 J, $\eta_{\text{chg}}$ = 0.80, $\delta = 0$, and requested charge is +500 J, headroom is 200 J, so only 200 / 0.80 = 250 J enters storage (50 J charging loss), 250 J is curtailed, and $E_1$ = 1000 J.

## 11. System Boundaries

Storage round-trip efficiency depends heavily on boundary placement: DC-to-DC cell efficiency excludes inverter, transformer, and cooling-system parasitic loads, whereas AC-to-AC system efficiency includes them. In life-cycle assessment, storage accounting must also declare whether charging-electricity emissions are included or evaluated separately (`nrel2021lcaharmonization`).

## 12. Scientific Assumptions

- Constant scalar efficiencies independent of power rate (C-rate), temperature, depth of discharge, and aging.
- Discrete time-step ordering (standby loss before transfer).
- Exact capacity clamping at $[0, E_{\text{cap}}]$.

## 13. Environmental Context

Energy storage can reduce renewable curtailment and displace peaking fossil generation, yet introduces its own upstream and end-of-life footprint. NREL's harmonized LCA compilation reports median cradle-to-grave storage manufacturing/infrastructure emissions (excluding charging electricity) of 7.4 g CO₂e/kWh delivered for pumped-storage hydropower, 33 g CO₂e/kWh for lithium-ion battery storage, and 38 g CO₂e/kWh for hydrogen fuel-cell storage (`nrel2021lcaharmonization`). Electrochemical storage scales demand for lithium, nickel, cobalt, manganese, and graphite (`iea2021criticalminerals`), while pumped hydro carries topographic and aquatic land-use impacts (`luo2015storage`).

## 14. Common Misconceptions

- **"Energy storage is a primary energy source."** False; storage only shifts previously generated energy in time and always consumes net energy via round-trip losses.
- **"A 100 MW battery always delivers 100 MWh."** False; power rating (MW) and energy capacity (MWh) are distinct—a 100 MW / 4-hour system holds 400 MWh, whereas a 100 MW / 0.5-hour system holds 50 MWh (`denholm2021nrelstorage`).
- **"An abstract state-of-charge equation can manage a real battery."** False; real electrochemical cells require voltage, current, temperature, balancing, and safety protection unavailable in scalar energy-accounting models.

## 15. Model Limitations

The abstract linear model omits rate-dependent internal resistance, nonlinear voltage curves, calendar and cycle capacity fade, depth-of-discharge limits, thermal management, and safety constraints. It must never be used to construct batteries, configure cells, design pressure vessels, or program live electrical controllers.

## 16. Scientific Citation Keys

`bipm2026si`, `moebs2016up1`, `jaffe2018physics`, `chen2009storage`, `dunn2011gridstorage`, `luo2015storage`, `irena2017storage`, `denholm2021nrelstorage`, `iea2021criticalminerals`, `iea2024batteries`, `nrel2021lcaharmonization`.

## 17. Connections to Related Concepts

- **Prerequisites:** `energy.fundamentals.energy-conversion`, `physics.mechanics.energy-conservation`.
- **Dependent Concepts:** `energy.fundamentals.sustainability`.

## 18. Summary

Energy storage enables temporal shifting of energy by cycling a bounded state $E_t \in [0, E_{\text{cap}}]$ subject to rated power, discharge duration, round-trip efficiency, and self-discharge. Comparing gravitational, electrochemical, mechanical, and thermal categories through strict conservation accounting highlights both the system flexibility benefits and the efficiency, geographic, and material trade-offs of storage technologies.
