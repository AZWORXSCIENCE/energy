# Energy Conversion

## 1. Concept ID and Version

- **Concept ID:** `energy.fundamentals.energy-conversion`
- **Version:** `0.1.0`
- **Domain:** `energy`
- **Schema Version:** `1.2.0`
- **Validation Level:** `L0` (`draft-active`)

## 2. Introduction

Energy conversion is the physical transformation of energy from one form or carrier into another across a defined system boundary. Every natural phenomenon and technological service—from solar radiation warming Earth's atmosphere to electrical currents driving mechanical motion—consists of energy transfers and transformations governed by universal conservation laws and directional thermodynamic constraints (`moebs2016up1`, `jaffe2018physics`). Foundational energy science studies how energy quantities are defined, measured in coherent units, tracked across conversion pathways, and distinguished from power and energy quality.

## 3. Scientific Motivation

Modern energy analysis relies on rigorous accounting to compare disparate physical resources—such as flowing air, chemical bonds, electromagnetic radiation, and electric currents—on a single quantitative scale. Confusing energy (a total quantity) with power (a rate of transfer), or misinterpreting dissipated heat as "destroyed energy," leads to systematic errors in physics, engineering modeling, and sustainability assessment (`iea2004manual`, `moran2018thermo`). Establishing clear conservation balances, unit conventions, and system boundaries creates the analytical foundation for energy efficiency, renewable conversion, storage, and life-cycle evaluation.

## 4. Definitions

- **Energy ($E$):** A scalar, conserved physical property of a system characterizing its capacity to perform work or transfer heat across a boundary (`moebs2016up1`, `jaffe2018physics`).
- **Kinetic Energy ($E_k$):** Energy associated with macroscopic motion of mass (`moebs2016up1`).
- **Potential Energy ($E_p$):** Energy stored by virtue of position or configuration within a conservative force field, such as gravity or elastic deformation (`moebs2016up1`).
- **Internal Energy ($U$):** Total microscopic kinetic and potential energy of the atoms and molecules within a system (`moebs2016up2`, `moran2018thermo`).
- **Chemical Energy:** Microscopic electromagnetic potential energy stored in molecular and atomic bonds, released or absorbed during chemical reactions (`jaffe2018physics`).
- **Electrical Energy:** Energy associated with electric charges, electric and magnetic fields, and current moving across an electric potential difference (`jaffe2018physics`).
- **Radiant Energy:** Energy transported by electromagnetic waves (photons), including solar radiation across ultraviolet, visible, and infrared bands (`jaffe2018physics`).
- **Work ($W$) and Heat ($Q$):** Path-dependent mechanisms of energy transfer across a system boundary—work via macroscopic forces acting through displacements (or generalized mechanical/electrical forces), and heat via a temperature difference (`moebs2016up2`, `moran2018thermo`). Neither work nor heat is a stored property of a system.
- **Thermal Energy Transfer:** Energy transferred by conduction, convection, or thermal radiation driven by temperature gradients (`jaffe2018physics`).
- **Power ($P$):** The time rate of energy transfer or conversion, $P = dE/dt$ (`moebs2016up1`, `bipm2026si`).
- **Primary Energy:** Energy embodied in natural resources prior to human-engineered conversion, such as incident solar radiation, wind kinetic energy, falling water, crude oil, coal, or natural gas (`iea2004manual`).
- **Secondary Energy and Energy Carriers:** Energy commodities produced by transforming primary energy—such as electricity, refined fuels, district heat, or hydrogen—that store and transport energy to end-use services (`iea2004manual`).
- **Useful Output ($E_{\text{useful}}$) vs. Dissipated Energy ($E_{\text{loss}}$):** Useful output is the fraction of transferred energy delivered in the intended form for a stated service; dissipated energy is the remaining fraction transferred to the surroundings, typically as low-temperature thermal energy (`moran2018thermo`).

## 5. Learning Objectives

1. Distinguish energy forms (mechanical, internal, chemical, electrical, radiant) and transfer modes (work and heat).
2. Differentiate energy and power and convert accurately among J, kJ, MJ, GJ, Wh, kWh, and MWh.
3. Construct closed-system and steady-state energy balances for explicitly bounded conversion pathways.
4. Classify primary energy sources, secondary energy commodities, and energy carriers.
5. Articulate the distinction between First-Law energy conservation and Second-Law energy degradation.

## 6. Physical Principles

Two cornerstone physical laws govern all energy conversions (`moebs2016up2`, `jaffe2018physics`):

1. **First Law of Thermodynamics (Conservation of Energy):** Energy can neither be created nor destroyed in an isolated system; it can only change form or move across system boundaries. For any control volume or closed system over an interval $\Delta t$, total energy inflow minus total energy outflow equals the net change in energy stored inside the system.
2. **Second Law of Thermodynamics (Energy Degradation):** While total energy is strictly conserved, the *quality* (or capacity to perform useful work, formally linked to exergy and entropy) degrades in every real, irreversible process. Organized energy forms—such as electrical work or macroscopic kinetic energy—can be converted completely into thermal energy via friction or electrical resistance, whereas disordered thermal energy at finite temperature cannot be converted completely back into work in a cyclic process (`moebs2016up2`, `moran2018thermo`).

## 7. Mathematical Foundations

Instantaneous power is the time derivative of transferred energy, and total transferred energy over an interval $[t_1, t_2]$ is the time integral of instantaneous power:

$$P(t) = \frac{dE}{dt}, \qquad E = \int_{t_1}^{t_2} P(t)\,dt$$

When power is constant (or represented by its time average $\bar{P}$ over $\Delta t = t_2 - t_1 > 0$), integration simplifies to the exact algebraic identity $E = \bar{P}\Delta t$.

For a macroscopic closed system exchanging heat $Q$ (positive into the system) and work $W$ (positive performed by the system) with negligible macroscopic kinetic and potential changes, the First Law takes the form:

$$\Delta U = Q - W$$

For a general energy converter analyzed as a control system over an interval, the accounting balance is:

$$E_{\text{in}} = E_{\text{useful}} + E_{\text{loss}} + \Delta E_{\text{sys}}$$

In steady-state operation ($\Delta E_{\text{sys}} = 0$), every joule entering the boundary exits either as useful energy output or as dissipated loss: $E_{\text{in}} = E_{\text{useful}} + E_{\text{loss}}$.

## 8. Equations and Units

In the International System of Units (SI), the coherent derived unit of energy is the **joule (J)** and the coherent derived unit of power is the **watt (W)** (`bipm2026si`, `newell2019nist330`, `thompson2008nist811`):

| Quantity | Symbol | SI Unit | Base SI Expression | Common Energy-Sector Units & Exact Conversions |
| :--- | :---: | :---: | :---: | :--- |
| Energy, Work, Heat | $E, W, Q$ | J (joule) | kg·m²·s⁻² | 1 kJ = 10³ J; 1 MJ = 10⁶ J; 1 Wh = 3600 J; 1 kWh = 3.6 × 10⁶ J |
| Power | $P$ | W (watt) | kg·m²·s⁻³ | 1 W = 1 J/s; 1 kW = 10³ W; 1 MW = 10⁶ W |
| Time | $t, \Delta t$ | s (second) | s | 1 min = 60 s; 1 h = 3600 s (exact non-SI time unit) |

Because 1 kW = 1000 J/s and 1 h = 3600 s, the kilowatt-hour is an exact unit of **energy**, not power: 1 kWh = 1000 J/s × 3600 s = 3.6 × 10⁶ J = 3.6 MJ (`thompson2008nist811`).

## 9. Idealized Energy Models

Conceptual conversion chains illustrate how physical, chemical, electrical, mechanical, and thermal domains couple:

| Pathway Stage | Primary / Input Form | Idealized Conversion Process | Secondary / Output Form | Typical Dissipation Channel |
| :--- | :--- | :--- | :--- | :--- |
| Chemical-to-Thermal | Chemical bonds | Idealized exothermic reaction | Internal/thermal energy | Exhaust heat, incomplete transfer |
| Thermal-to-Mechanical | High-temperature heat | Thermodynamic heat-engine cycle | Macroscopic shaft work | Mandatory heat rejection (Second Law) |
| Mechanical-to-Electrical | Kinetic / potential energy | Electromagnetic induction | Electrical energy carrier | Bearing friction, resistive heating |
| Radiant-to-Electrical | Electromagnetic photons | Semiconductor photovoltaic effect | Direct-current electrical energy | Sub-bandgap transmission, thermalization |

These idealized pathways isolate conservation balances from real-world machine design, electrical circuitry, and operational controls.

## 10. Worked Examples

All numerical examples below use explicitly labeled synthetic classroom inputs.

**Example 1 — Energy, Power, Time, and Unit Conversion:** An abstract device transfers energy at a constant power of $P$ = 1500 W for $\Delta t$ = 7200 s (2.0 h).
1. Compute energy in joules: $E = P\Delta t$ = 1500 W × 7200 s = 10,800,000 J = 10.80 MJ.
2. Convert to kilowatt-hours using 1 kWh = 3.6 × 10⁶ J: $E$ = 10,800,000 J / (3.6 × 10⁶ J/kWh) = 3.00 kWh.
3. Dimensional check: (J/s) × s = J, and kW × h = 1.5 kW × 2.0 h = 3.00 kWh.

**Example 2 — Steady-State Energy Balance:** A passive conceptual converter receives $E_{\text{in}}$ = 5000 J and delivers $E_{\text{useful}}$ = 1750 J with $\Delta E_{\text{sys}} = 0$.
- Dissipated energy: $E_{\text{loss}} = E_{\text{in}} - E_{\text{useful}}$ = 5000 J − 1750 J = 3250 J.
- Conservation check: $E_{\text{useful}} + E_{\text{loss}}$ = 1750 + 3250 = 5000 J = $E_{\text{in}}$ (residual = 0 J).

**Example 3 — Mechanical Forms and Closed-System First Law:**
- A synthetic mass $m$ = 2.0 kg moving at $v$ = 10.0 m/s has kinetic energy $E_k = \frac{1}{2}(2.0)(10.0)^2$ = 100.0 J.
- A synthetic mass $m$ = 10.0 kg elevated by $h$ = 5.0 m under standard gravity $g$ = 9.80665 m/s² has gravitational potential energy $E_p$ = 10.0 × 9.80665 × 5.0 = 490.3325 J.
- A stationary closed system absorbs $Q$ = 1200 J of heat and performs $W$ = 450 J of work on its surroundings; its internal energy changes by $\Delta U = Q - W$ = 1200 − 450 = +750.0 J.

## 11. System Boundaries

An energy balance is meaningless until its **system boundary** is specified (`moran2018thermo`, `iea2004manual`). Moving a boundary changes which transfers count as inputs, outputs, or internal conversions. For instance, if the boundary encloses only an electric motor, electrical energy is the input and shaft work is the useful output; if the boundary is expanded to include upstream power generation and fuel supply, primary fuel chemical energy becomes the input and every intermediate loss falls inside the balance.

## 12. Scientific Assumptions

- Macroscopic continuum description of matter and energy.
- Exact conservation of energy in non-relativistic physical regimes (mass-energy conversion $\Delta E = \Delta m c^2$ is neglected outside nuclear processes).
- Single-value power over $\Delta t$ represents either constant power or a well-defined time average.
- Sign convention for closed-system First Law: $Q > 0$ into the system, $W > 0$ performed by the system.

## 13. Environmental Context

Every real energy conversion rejects dissipated energy to the environment—most often as waste heat—and may require material extraction, land, water, or fuel combustion depending on the primary energy source (`iea2004manual`, `jaffe2018physics`). Tracking primary-to-useful energy pathways exposes where large conversion losses occur and motivates efficiency and low-impact carrier design examined in downstream concepts.

## 14. Common Misconceptions

- **"Energy is consumed or used up."** Physically, energy is never destroyed; "energy consumption" in everyday language means converting high-quality energy into useful services plus degraded low-temperature thermal energy (`jaffe2018physics`).
- **"Kilowatts per hour (kW/h) is an energy unit."** Incorrect. Power (kW) multiplied by time (h) gives energy (kWh); dividing kW by h gives a power ramp rate (kW/h), not energy (`bipm2026si`).
- **"Heat is a substance stored inside an object."** Incorrect. Objects store *internal energy* ($U$); *heat* ($Q$) is energy in transit across a boundary due to a temperature difference (`moebs2016up2`, `moran2018thermo`).

## 15. Model Limitations

Algebraic steady-state balances cannot predict dynamic transients, reaction kinetics, electrical impedance, heat-transfer rates, or safe engineering tolerances. The idealized equations in this concept are strictly educational accounting models and must not be used for electrical wiring, fuel handling, pressure-vessel design, or hardware sizing.

## 16. Scientific Citation Keys

`bipm2026si`, `thompson2008nist811`, `newell2019nist330`, `moebs2016up1`, `moebs2016up2`, `jaffe2018physics`, `moran2018thermo`, `iea2004manual`.

## 17. Connections to Related Concepts

- **Prerequisites:** `physics.mechanics.energy-conservation`, `physics.measurement.si-units`.
- **Dependent Concepts:** `energy.fundamentals.efficiency` (normalizes $E_{\text{useful}}/E_{\text{in}}$), `energy.fundamentals.energy-storage` (introduces nonzero $\Delta E_{\text{sys}}$ across time steps).

## 18. Summary

Energy conversion tracks the conserved quantity of energy (measured in joules or exact multiples such as 1 kWh = 3.6 MJ) as it moves across explicitly defined boundaries via work and heat and transforms across mechanical, thermal, chemical, electrical, and radiant forms. Distinguishing energy from power ($P = dE/dt$) and First-Law conservation from Second-Law degradation establishes the rigorous basis for all subsequent energy science modeling.
