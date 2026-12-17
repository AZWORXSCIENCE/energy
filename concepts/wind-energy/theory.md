# Wind Energy

## 1. Concept ID and Version

- **Concept ID:** `energy.fundamentals.wind-energy`
- **Version:** `0.1.0`
- **Domain:** `energy`
- **Schema Version:** `1.2.0`
- **Validation Level:** `L0` (`draft-active`)

## 2. Introduction

Wind energy is the macroscopic kinetic energy of moving atmospheric air, ultimately driven by solar radiation (`wallace2006atmosphere`, `jaffe2018physics`). Differential solar heating across latitudes, land–sea contrasts, and elevations produces spatial temperature and density variations, which establish horizontal atmospheric pressure-gradient forces. Combined with Earth's rotation (Coriolis deflection) and surface friction in the atmospheric boundary layer, these pressure gradients sustain global and local wind circulation (`wallace2006atmosphere`).

## 3. Scientific Motivation

Extracting mechanical work from wind involves two foundational physical subtleties that distinguish wind from simpler energy flows: (1) available kinetic power scales with the **cube** of wind speed ($v^3$), making resource estimates acutely sensitive to wind-speed variability and time averaging, and (2) an open-stream rotor cannot arrest the airflow completely, imposing a strict hydrodynamic ceiling—the **Betz–Joukowsky limit**—well below 100% (`manwell2009wind`, `okulov2012betz`).

## 4. Definitions

- **Air Density ($\rho$):** Mass of air per unit volume (kg/m³), dependent on atmospheric pressure, temperature, and humidity (standard reference dry air at sea level and 15 °C has $\rho \approx$ 1.225 kg/m³) (`wallace2006atmosphere`, `manwell2009wind`).
- **Wind Power Density ($P/A$):** Kinetic energy crossing a unit cross-sectional area perpendicular to the wind per unit time, $\frac{1}{2}\rho v^3$ [W/m²] (`manwell2009wind`).
- **Available Wind Power ($P_{\text{avail}}$):** Total kinetic energy flow rate passing through swept area $A$, $\frac{1}{2}\rho A v^3$ [W].
- **Aerodynamic Power Coefficient ($C_P$):** Dimensionless ratio of mechanical power extracted by a rotor to the available kinetic power in an undisturbed streamtube of equal area $A$, $C_P = P_{\text{ext}}/P_{\text{avail}}$.
- **Betz–Joukowsky Limit (16/27 ≈ 59.26%):** Theoretical upper bound on $C_P$ for an ideal bare actuator disk in steady, inviscid, incompressible, unconstrained 1D axial flow (`okulov2012betz`).
- **Energy Pattern Factor ($K_e$):** Dimensionless ratio of the mean of cubed wind speeds to the cube of the mean wind speed, $K_e = \langle v^3 \rangle / \langle v \rangle^3 \ge 1$ (`manwell2009wind`).
- **Weibull Wind-Speed Distribution:** Two-parameter continuous probability density function widely used to characterize empirical wind-speed frequencies (`justus1978weibull`, `manwell2009wind`).

## 5. Learning Objectives

1. Trace wind kinetic energy back to uneven solar heating and atmospheric pressure gradients.
2. Calculate wind power density, available power, and dimensionless cubic power ratios under constant density and area.
3. Explain the physical origin and modeling assumptions of the Betz–Joukowsky limit ($C_{P,\max} = 16/27$).
4. Prove why $\langle v^3 \rangle \ge \langle v \rangle^3$ and compute $K_e$ on synthetic wind observations.
5. Interpret Weibull distributions, descriptive capacity factor, and environmental trade-offs of wind generation.

## 6. Physical Principles

1. **Mass Flux × Specific Kinetic Energy Gives $v^3$:** The mass flow rate of air through area $A$ perpendicular to speed $v$ is $\dot{m} = \rho A v$ (proportional to $v$), while each kilogram of air carries kinetic energy $\frac{1}{2}v^2$ (proportional to $v^2$). Multiplying them yields kinetic power $P_{\text{avail}} = \dot{m}(\frac{1}{2}v^2) = \frac{1}{2}\rho A v^3$ (`moebs2016up1`, `manwell2009wind`).
2. **Why Extraction Cannot Reach 100% (Betz–Joukowsky Limit):** Extracting kinetic energy slows the airstream, causing the streamtube to expand downstream by mass continuity. If the wind were slowed to zero speed behind the rotor, air could no longer flow through the swept area, halting energy extraction. Balancing mass flow against velocity reduction in 1D axial momentum theory (independently derived in 1920 by Albert Betz and Nikolay Joukowsky) yields $C_P(a) = 4a(1-a)^2$, maximized at axial induction $a = 1/3$ where $C_{P,\max} = 16/27 \approx 0.5926$ (`okulov2012betz`).
3. **Nonlinear Time Averaging (Jensen's Inequality):** Because $g(v) = v^3$ is strictly convex for $v \ge 0$, the average of the cube of a fluctuating wind speed strictly exceeds the cube of the average wind speed whenever speed varies over time: $\langle v^3 \rangle > \langle v \rangle^3$ (`manwell2009wind`). Plugging mean annual wind speed into $\frac{1}{2}\rho A \bar{v}^3$ systematically underestimates available wind energy.

## 7. Mathematical Foundations

Normalized power ratio between two speeds $v_a > 0$ and $v_b \ge 0$ at fixed $\rho$ and $A$:

$$\frac{P_b}{P_a} = \left(\frac{v_b}{v_a}\right)^3$$

Idealized extracted mechanical power:

$$P_{\text{ext}} = C_P \cdot \frac{1}{2}\rho A v^3, \qquad 0 \le C_P \le \frac{16}{27}$$

Two-parameter Weibull probability density function (`justus1978weibull`):

$$f(v; k, c) = \frac{k}{c}\left(\frac{v}{c}\right)^{k-1}\exp\!\left[-\left(\frac{v}{c}\right)^k\right] \qquad (v \ge 0,\; k > 0,\; c > 0)$$

When $k = 2$ (Rayleigh distribution), the exact Gamma-function moment identity yields $K_e = \Gamma(1 + 3/2) / [\Gamma(1 + 1/2)]^3 = (\frac{3}{4}\sqrt{\pi}) / (\frac{1}{2}\sqrt{\pi})^3 = 6/\pi \approx 1.91$—nearly double the power inferred from the cubed mean speed alone (`manwell2009wind`).

## 8. Equations and Units

| Quantity | Symbol | Coherent SI Unit | Dimensional Formula |
| :--- | :---: | :---: | :---: |
| Air density | $\rho$ | kg/m³ | M L⁻³ |
| Wind speed | $v$ | m/s | L T⁻¹ |
| Wind power density | $P/A$ | W/m² | M T⁻³ |
| Available / extracted power | $P_{\text{avail}}, P_{\text{ext}}$ | W | M L² T⁻³ |
| Power coefficient, $K_e$ | $C_P, K_e$ | 1 (dimensionless) | 1 |
| Weibull PDF | $f(v)$ | s/m | L⁻¹ T |

## 9. Idealized Energy Models

In physical turbines, practical $C_P$ stays below the Betz–Joukowsky ceiling due to wake rotation, finite blade count, aerodynamic drag, tip losses, and drivetrain/generator conversion losses (`manwell2009wind`). Moreover, real turbines do not follow $v^3$ indefinitely: below a minimum cut-in speed no net power is generated, above a rated speed output is capped for mechanical/electrical safety, and above a cut-out speed operation halts. Empirical U.S. EIA utility-scale annual wind capacity factors (2015–2025) ranged from 32.2% to 35.9% (33.8% in 2025) (`eia2026capacity`), reflecting U.S. fleet siting and resource conditions rather than universal constants.

## 10. Worked Examples

All examples use synthetic classroom inputs.

**Example 1 — Wind Power Density, Available Power, and Cubic Scaling:** For $\rho$ = 1.225 kg/m³, $A$ = 100 m², and $v$ = 10.0 m/s:
- Power density: $P/A$ = 0.5 × 1.225 × 10.0³ = 612.5 W/m².
- Available power: $P_{\text{avail}}$ = 612.5 × 100 = 61,250 W (61.25 kW).
- Normalized ratio: doubling wind speed from 5.0 m/s to 10.0 m/s multiplies available power by (10.0 / 5.0)³ = 8.0.

**Example 2 — Betz–Joukowsky Limit & Extracted Power:**
- At $a = 1/3$, $C_P = 4(1/3)(2/3)^2 = 16/27 \approx 0.592593$ (59.26%), bounding extracted power for Example 1 to (16/27) × 61,250 ≈ 36,296.30 W.
- For a synthetic non-ideal rotor with $\rho$ = 1.2 kg/m³, $A$ = 50 m², $v$ = 10.0 m/s, and $C_P$ = 0.40: $P_{\text{ext}}$ = 0.40 × 0.5 × 1.2 × 50 × 1000 = 12,000 W (12.0 kW).

**Example 3 — Cubic Averaging Bias (Synthetic Wind Observations):** Suppose three equal-duration synthetic observations record $v$ = [3.0, 6.0, 9.0] m/s.
1. Mean wind speed: $\bar{v}$ = (3 + 6 + 9) / 3 = 6.0 m/s, so $\bar{v}^3$ = 216.0 m³/s³.
2. Mean of cubed speeds: $\langle v^3 \rangle$ = (27 + 216 + 729) / 3 = 972 / 3 = 324.0 m³/s³.
3. Energy Pattern Factor: $K_e$ = 324.0 / 216.0 = 1.50. True mean available power is **50% higher** than the naive estimate using $\bar{v}^3$.
4. For a Weibull distribution with $k = 2$, $c$ = 8.0 m/s evaluated at $v$ = 8.0 m/s: $f(8) = (2/8)(1)e^{-1} = 0.25 e^{-1} \approx$ 0.09197 s/m.

## 11. System Boundaries

Available wind power is evaluated at the undisturbed upstream flow entering swept area $A$; aerodynamic extracted power is evaluated at the ideal actuator disk; electrical output requires expanding the boundary across mechanical drive, generator, and power-electronics stages (each multiplying overall efficiency).

## 12. Scientific Assumptions

- Steady, incompressible, inviscid, irrotational 1D flow without wake swirl for the Betz–Joukowsky derivation.
- Constant air density $\rho$ across rotor height (ignoring vertical wind shear and thermal stratification).
- Strictly nonnegative wind speeds and positive density.

## 13. Environmental Context

Wind electricity generation produces zero direct combustion greenhouse gases and negligible operational water consumption, yielding among the lowest life-cycle GHG footprints of power technologies (`unece2021lca`). Environmental trade-offs include upstream steel, concrete, composite, and rare-earth permanent-magnet material demand (varying by generator topology), land spacing requirements (though agricultural co-use is common), acoustic/visual impacts, and wildlife collision risks (birds and bats) (`unece2021lca`, `manwell2009wind`).

## 14. Common Misconceptions

- **"Averaging wind speeds over a day and cubing the average gives average wind power."** False; by Jensen's inequality, $\langle v^3 \rangle > \langle v \rangle^3$ for any variable wind (`manwell2009wind`).
- **"The Betz limit is an engineering inefficiency that better materials can eliminate."** False; 16/27 is a fundamental hydrodynamic conservation bound for an unconstrained bare actuator disk, not a friction loss (`okulov2012betz`).
- **"Power scales as $v^3$ at all wind speeds for a real turbine."** False; real turbines cap power above rated speed and shut down above cut-out speed.

## 15. Model Limitations

Idealized momentum theory omits 3D tip vortices, wake interactions in wind farms (`manwell2009wind`), turbulence intensity, altitude-dependent density, and structural fatigue. This module contains no blade aerodynamic design, structural sizing, turbine installation, or operational pitch/yaw control instructions.

## 16. Scientific Citation Keys

`bipm2026si`, `wallace2006atmosphere`, `moebs2016up1`, `jaffe2018physics`, `manwell2009wind`, `okulov2012betz`, `justus1978weibull`, `duffie2020solar`, `eia2026capacity`, `unece2021lca`.

## 17. Connections to Related Concepts

- **Prerequisites:** `energy.fundamentals.efficiency`, `earth-science.atmosphere.weather-climate`.
- **Dependent Concepts:** `energy.fundamentals.sustainability`; pairs conceptually with `energy.fundamentals.energy-storage` to buffer multi-hour and synoptic wind variability.

## 18. Summary

Wind energy derives from solar-driven atmospheric pressure gradients and delivers kinetic power proportional to $\rho A v^3$. Because of mass-continuity constraints in open airflow, an ideal bare actuator disk cannot exceed the Betz–Joukowsky limit (16/27 ≈ 59.26%), and because $v^3$ is strictly convex, resource evaluation must account for wind-speed distributions rather than cubing mean speeds.
