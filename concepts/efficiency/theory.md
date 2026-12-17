# Energy Efficiency

## 1. Concept ID and Version

- **Concept ID:** `energy.fundamentals.efficiency`
- **Version:** `0.1.0`
- **Domain:** `energy`
- **Schema Version:** `1.2.0`
- **Validation Level:** `L0` (`draft-active`)

## 2. Introduction

Energy efficiency quantifies how effectively an energy conversion process transforms supplied energy into a desired useful energy output (`moebs2016up2`, `moran2018thermo`). While the First Law of Thermodynamics guarantees that total energy is always conserved, efficiency measures the fraction retained in useful form versus the fraction lost to dissipation. Rigorous efficiency analysis requires clear system boundaries, careful distinction from thermal-transfer performance metrics (Coefficient of Performance), awareness of thermodynamic upper bounds, and explicit accounting for measurement uncertainty and behavioral responses.

## 3. Scientific Motivation

Improving energy efficiency reduces primary resource demand and waste dissipation per unit of delivered service. However, efficiency metrics are frequently misused when comparing technologies across incompatible system boundaries, confusing percentage points with relative percentage changes, treating heat-pump COP values above 100% as perpetual motion, or assuming that a technical efficiency gain automatically translates into proportional reductions in total energy use (`sorrell2009rebound`, `gillingham2016rebound`).

## 4. Definitions

- **Energy Conversion Efficiency ($\eta$):** The dimensionless ratio of useful energy output to total energy input across a stated boundary, $\eta = E_{\text{useful}} / E_{\text{in}} \in [0, 1]$, often expressed as a percentage $\eta_{\%} = 100\eta$ (`bipm2026si`, `moran2018thermo`).
- **Fractional Loss ($1 - \eta$):** The dimensionless fraction of input energy dissipated unproductively, $E_{\text{loss}}/E_{\text{in}} = 1 - \eta$ under steady state.
- **Sequential (Combined) Efficiency ($\eta_{\text{total}}$):** The net efficiency of a multi-stage energy pathway from initial input to final useful output.
- **Carnot Efficiency ($\eta_{\text{Carnot}}$):** The theoretical upper bound on thermal efficiency for any cyclic heat engine operating reversibly between absolute reservoir temperatures $T_H$ and $T_C$ (`moebs2016up2`).
- **Coefficient of Performance (COP):** A distinct dimensionless performance ratio for thermal transfer cycles (heat pumps and refrigerators) comparing heat transferred ($Q_H$ or $Q_C$) to external work input ($W_{\text{in}}$) (`moebs2016up2`, `moran2018thermo`).
- **Energy Intensity ($I_E$):** Energy required per unit of physical output or economic activity (for example, total energy supply divided by GDP, `iea2004manual`, `iea2025efficiency`). Lower intensity generally corresponds to higher macroeconomic efficiency, though economic structure also influences it.
- **Efficiency vs. Conservation:** *Energy efficiency* delivers the same service with less energy input via technology or process improvements; *energy conservation* reduces total energy use by altering behavior or lowering service demand.
- **Rebound Effect:** The partial offset of expected technical energy savings when lower effective service costs stimulate increased consumption (direct rebound), respending on other energy-using goods (indirect rebound), or market-price and macroeconomic adjustments (`sorrell2009rebound`, `gillingham2016rebound`).

## 5. Learning Objectives

1. Compute dimensionless and percentage conversion efficiencies and verify their physical bounds.
2. Determine when sequential stage efficiencies multiply and when system boundaries prevent multiplication.
3. Evaluate reversible Carnot bounds for heat engines, heat pumps, and refrigerators using kelvin temperatures.
4. Explain physically why $\text{COP} > 1$ obeys the First Law of Thermodynamics.
5. Differentiate efficiency, energy intensity, conservation, and rebound effects, and propagate measurement uncertainty using GUM rules.

## 6. Physical Principles

1. **First-Law Bound on Passive Conversion:** Because $E_{\text{in}} = E_{\text{useful}} + E_{\text{loss}}$ with $E_{\text{loss}} \ge 0$ at steady state, $\eta = E_{\text{useful}}/E_{\text{in}} \le 1$.
2. **Second-Law Bound on Heat Engines:** Converting heat $Q_H$ into net work $W$ in a cycle requires rejecting entropy to a colder reservoir at $T_C > 0$ K, restricting ideal efficiency to $\eta_{\text{Carnot}} = 1 - T_C/T_H < 1$ (`moebs2016up2`, `jaffe2018physics`). Real engines achieve strictly lower values because of friction, finite-temperature heat transfer, and irreversibilities.
3. **Thermal Transfer vs. Conversion ($\text{COP} > 1$):** A heat pump does not create energy; it uses external work $W_{\text{in}}$ to *move* pre-existing thermal energy $Q_C$ from a colder environment to a warmer space. By the First Law, $Q_H = Q_C + W_{\text{in}}$, so $\text{COP}_{\text{HP}} = Q_H/W_{\text{in}} = 1 + Q_C/W_{\text{in}} > 1$ whenever $Q_C > 0$. Calling COP an "efficiency above 100%" is a category error because the ambient heat $Q_C$ is omitted from the denominator (`moebs2016up2`, `moran2018thermo`).

## 7. Mathematical Foundations

For a strictly series, non-branching chain of $n$ stages where the output of stage $i$ is the sole input of stage $i+1$:

$$\eta_{\text{total}} = \frac{E_n}{E_0} = \frac{E_1}{E_0}\cdot\frac{E_2}{E_1}\cdots\frac{E_n}{E_{n-1}} = \prod_{i=1}^{n} \eta_i$$

This product rule **breaks down** when (a) a stage recycles waste heat internally (e.g., cogeneration/combined heat and power delivering two useful outputs), (b) auxiliary external energy enters an intermediate stage, or (c) parallel branches split energy flows across different efficiencies.

For experimental determinations of $\eta = E_{\text{useful}}/E_{\text{in}}$ with uncorrelated standard uncertainties $u(E_{\text{useful}})$ and $u(E_{\text{in}})$, the GUM first-order law of propagation of uncertainty (`jcgm2008gum`) gives:

$$\frac{u(\eta)}{\eta} = \sqrt{\left(\frac{u(E_{\text{useful}})}{E_{\text{useful}}}\right)^2 + \left(\frac{u(E_{\text{in}})}{E_{\text{in}}}\right)^2}$$

## 8. Equations and Units

Efficiency $\eta$ and COP are **dimensionless quantities of dimension one** (unit `1`, or `%` representing 0.01, separated by a space per `bipm2026si` Sec. 5.4.7 and `thompson2008nist811` Sec. 7.10). Absolute thermodynamic temperatures in Carnot formulas **must** be expressed in kelvin (K), never degrees Celsius, because Celsius has an arbitrary zero offset ($T[\text{K}] = t[^\circ\text{C}] + 273.15$).

## 9. Idealized Energy Models

Idealized models contrast reversible upper limits ($\eta_{\text{Carnot}}$, $\text{COP}_{\text{Carnot}}$) with actual performance metrics. In real systems, empirical efficiency varies with partial load, ambient temperature, degradation, and parasitic auxiliaries. In macroeconomic modeling, primary energy intensity ($I_E = \text{TES}/\text{GDP}$) tracks economy-wide trends; for example, the IEA estimated global primary energy intensity improvement at 1.8% in 2025 (following ~1.3%/yr average since 2019 versus ~2%/yr in 2010–2019) (`iea2025efficiency`), a macro indicator reflecting both technical efficiency and structural economic composition.

## 10. Worked Examples

All numerical calculations use synthetic classroom quantities.

**Example 1 — Dimensionless & Percentage Efficiency:** Given $E_{\text{in}}$ = 5000 J and $E_{\text{useful}}$ = 1750 J:
- $\eta$ = 1750 / 5000 = 0.35 (35.0%), with 65.0% (3250 J) dissipated.

**Example 2 — Sequential Conversion Chain:** A strictly series 3-stage pathway has stage efficiencies $\eta_1$ = 0.40, $\eta_2$ = 0.90, and $\eta_3$ = 0.80:
- $\eta_{\text{total}}$ = 0.40 × 0.90 × 0.80 = 0.288 (28.8%). Even when downstream stages are 80%–90% efficient, a 40% upstream thermal stage dominates overall losses.

**Example 3 — Carnot Heat Engine and Heat Pump COP:**
- Reversible heat engine between $T_C$ = 300 K and $T_H$ = 600 K: $\eta_{\text{Carnot}} = 1 - 300/600$ = 0.50 (50.0%).
- Synthetic heat pump delivering $Q_H$ = 1200 J using $W_{\text{in}}$ = 300 J of work extracts $Q_C$ = 1200 − 300 = 900 J from the cold reservoir: $\text{COP}_{\text{HP}}$ = 1200 / 300 = 4.0, while the equivalent cooling performance is $\text{COP}_R$ = 900 / 300 = 3.0 = $\text{COP}_{\text{HP}} - 1$.
- Ideal Carnot heat pump operating between 0 °C (273.15 K) and 20 °C (293.15 K): $\text{COP}_{\text{HP,C}}$ = 293.15 / (293.15 − 273.15) = 14.6575, and $\text{COP}_{R,\text{C}}$ = 273.15 / 20.0 = 13.6575.

**Example 4 — GUM Measurement Uncertainty and Energy Intensity:**
- If $E_{\text{useful}}$ = 500 ± 15 J (3.0% relative uncertainty) and $E_{\text{in}}$ = 1000 ± 40 J (4.0%): $\eta$ = 0.500, relative uncertainty $\sqrt{0.03^2 + 0.04^2}$ = 0.05 (5.0%), so $u(\eta)$ = 0.500 × 0.05 = 0.025, reported as $\eta$ = 0.500 ± 0.025.
- Energy intensity for $E$ = 1.80 MJ producing $Y$ = 600 synthetic physical units: $I_E$ = 1.80 × 10⁶ / 600 = 3000 J/unit.

## 11. System Boundaries

Efficiency comparisons are valid only when the compared systems share the same boundary and functional service (`moran2018thermo`, `iea2004manual`). Comparing a point-of-use electric resistance heater ($\eta \approx 1.0$ at the appliance wall) directly against a fuel furnace without accounting for upstream power-plant generation and transmission losses (or without comparing primary-energy boundaries) distorts physical conclusions.

## 12. Scientific Assumptions

- Strictly positive energy input ($E_{\text{in}} > 0$) and work input ($W_{\text{in}} > 0$); zero-input ratios are mathematically undefined.
- Uncorrelated, symmetric standard uncertainties in the elementary GUM propagation model.
- Idealized constant reservoir temperatures in Carnot limits.

## 13. Environmental Context

Efficiency improvements lower fuel extraction, pollutant emissions, and cooling-water requirements per unit service, yet empirical reviews caution that rebound effects partially offset engineering savings. Sorrell, Dimitropoulos, and Sommerville (2009) concluded that direct rebound effects for household energy services in OECD economies should generally be below 30% (though individual reviewed studies span 10%–58% short-run and 1.4%–60% long-run depending on service and econometric specification) (`sorrell2009rebound`). Gillingham, Rapson, and Wagner (2016) distinguished microeconomic and macroeconomic rebound channels and concluded that existing empirical research offers little support for economy-wide "backfire" (rebound > 100%), while noting limited understanding of induced-innovation and macroeconomic growth pathways (`gillingham2016rebound`).

## 14. Common Misconceptions

- **"A heat pump with COP = 4 violates energy conservation."** False; $Q_H = Q_C + W_{\text{in}}$ conserves energy strictly because $Q_C$ is moved from the cold reservoir (`moebs2016up2`).
- **"Efficiency percentages can be added or averaged across series stages."** False; strictly series stages multiply ($\prod \eta_i$), so the combined efficiency is always less than or equal to the least efficient stage.
- **"Higher technical efficiency always cuts total energy use proportionally."** False; behavioral and market rebound effects plus activity growth can offset part of technical savings (`sorrell2009rebound`, `gillingham2016rebound`).

## 15. Model Limitations

Single-point efficiency ratios obscure part-load curves, seasonal ambient temperature swings, embodied manufacturing energy, and exergy differences between high- and low-temperature heat. Classroom formulas must not be used to size HVAC equipment, select industrial machinery, or certify building performance.

## 16. Scientific Citation Keys

`bipm2026si`, `thompson2008nist811`, `jcgm2008gum`, `moebs2016up2`, `jaffe2018physics`, `moran2018thermo`, `iea2004manual`, `iea2025efficiency`, `sorrell2009rebound`, `gillingham2016rebound`.

## 17. Connections to Related Concepts

- **Prerequisites:** `energy.fundamentals.energy-conversion`, `math.algebra.linear-equations`.
- **Dependent Concepts:** `energy.fundamentals.solar-energy`, `energy.fundamentals.wind-energy`.

## 18. Summary

Energy efficiency evaluates the dimensionless ratio of useful output to supplied input within a defined boundary, bounded by energy conservation ($\eta \le 1$) and Second-Law Carnot limits for thermal cycles. Separating conversion efficiency from heat-transfer COP, accounting for measurement uncertainty, and recognizing boundary dependencies and rebound effects are essential for scientifically sound energy analysis.
