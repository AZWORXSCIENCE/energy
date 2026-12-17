# Derivations: Energy Efficiency

- **Concept ID:** `energy.fundamentals.efficiency`
- **Version:** `0.1.0`

## Derivation 1: Efficiency Bounds and Sequential Series Product Rule

- **Starting Physical Principle:** Steady-state First Law of Thermodynamics (`moebs2016up2`, `moran2018thermo`).
- **Variables and Units:** Input energy $E_0 = E_{\text{in}}$ [J], stage outputs $E_1, \dots, E_n$ [J], stage losses $E_{\text{loss},i} \ge 0$ [J], dimensionless stage efficiencies $\eta_i$ [1].
- **System Boundary:** Overall envelope enclosing $n$ strictly sequential stages with no intermediate recycling, branching, or external auxiliary energy inflows.
- **Assumptions:** $E_0 > 0$, $E_i \ge 0$, steady state ($\Delta E_{\text{sys},i} = 0$).

**Step-by-Step Derivation:**
1. For a single steady stage, $E_{\text{in}} = E_{\text{useful}} + E_{\text{loss}}$ with $E_{\text{useful}} \ge 0$ and $E_{\text{loss}} \ge 0$. Dividing by $E_{\text{in}} > 0$:
   $$1 = \frac{E_{\text{useful}}}{E_{\text{in}}} + \frac{E_{\text{loss}}}{E_{\text{in}}} = \eta + \frac{E_{\text{loss}}}{E_{\text{in}}} \implies 0 \le \eta \le 1$$
2. For $n$ series stages where output $E_i$ of stage $i$ is the sole input to stage $i+1$ (assuming $E_1, \dots, E_{n-1} > 0$):
   $$\eta_{\text{total}} = \frac{E_n}{E_0} = \frac{E_1}{E_0}\cdot\frac{E_2}{E_1}\cdots\frac{E_n}{E_{n-1}} = \prod_{i=1}^{n} \eta_i$$
   If any intermediate $E_k = 0$, then $\eta_k = 0$ and $\eta_{\text{total}} = 0$, preserving the product identity.

- **Dimensional Consistency:** $[\eta] = [\text{J}]/[\text{J}] = 1$; a product of dimensionless factors remains dimensionless.
- **Limitations:** Invalid if waste heat from stage $i$ is recovered as useful output (cogeneration) or if external auxiliary energy enters between stages.
- **References:** `moran2018thermo`, `jaffe2018physics`.

## Derivation 2: Reversible Carnot Engine Efficiency and Heat-Pump / Refrigerator COP

- **Starting Physical Principle:** First and Second Laws of Thermodynamics for a cyclic reversible device operating between two isothermal reservoirs (`moebs2016up2`, `moran2018thermo`).
- **Variables and Units:** Heat exchanged with hot reservoir $Q_H > 0$ [J], cold reservoir $Q_C > 0$ [J], net work $W > 0$ [J], absolute reservoir temperatures $T_H > T_C > 0$ [K].
- **System Boundary:** Closed working fluid undergoing a complete thermodynamic cycle ($\Delta U_{\text{cycle}} = 0$, $\Delta S_{\text{cycle}} = 0$).
- **Assumptions:** Internally and externally reversible processes; constant reservoir temperatures $T_H, T_C$.

**Step-by-Step Derivation:**
1. First Law over a complete cycle ($\Delta U = 0$):
  - Heat engine: $W = Q_H - Q_C$.
  - Heat pump / refrigerator: $Q_H = Q_C + W_{\text{in}} \implies W_{\text{in}} = Q_H - Q_C$.
2. Second Law (Clausius equality for a reversible cycle with zero entropy generation):
   $$\Delta S_{\text{universe}} = \frac{Q_C}{T_C} - \frac{Q_H}{T_H} = 0 \implies \frac{Q_C}{Q_H} = \frac{T_C}{T_H}$$
3. Substitute $Q_C/Q_H = T_C/T_H$ into each performance definition:
   $$\eta_{\text{Carnot}} = \frac{W}{Q_H} = 1 - \frac{Q_C}{Q_H} = 1 - \frac{T_C}{T_H}$$
   $$\text{COP}_{\text{HP,Carnot}} = \frac{Q_H}{W_{\text{in}}} = \frac{Q_H}{Q_H - Q_C} = \frac{T_H}{T_H - T_C}$$
   $$\text{COP}_{R,\text{Carnot}} = \frac{Q_C}{W_{\text{in}}} = \frac{Q_C}{Q_H - Q_C} = \frac{T_C}{T_H - T_C} = \text{COP}_{\text{HP,Carnot}} - 1$$

- **Dimensional Consistency:** $[T_C]/[T_H] = \text{K}/\text{K} = 1$; all three ratios are dimensionless.
- **Interpretation and Limitations:** Sets absolute upper bounds; real cycles generate entropy ($S_{\text{gen}} > 0$), so $\eta < \eta_{\text{Carnot}}$ and $\text{COP} < \text{COP}_{\text{Carnot}}$. Note that $\text{COP}_{\text{HP}} = 1 + Q_C/W_{\text{in}} \ge 1$ directly reflects conservation of energy ($Q_H = Q_C + W_{\text{in}}$).
- **References:** `moebs2016up2`, `moran2018thermo`, `jaffe2018physics`.

## Derivation 3: First-Order GUM Uncertainty Propagation for Efficiency

- **Starting Physical Principle:** First-order Taylor expansion for combined standard uncertainty of uncorrelated measurands (`jcgm2008gum` Sec. 5.1).
- **Variables and Units:** $\eta = E_{\text{useful}}/E_{\text{in}}$ [1], standard uncertainties $u(E_{\text{useful}})$ [J], $u(E_{\text{in}})$ [J], $u(\eta)$ [1].
- **Assumptions:** $E_{\text{useful}} > 0$, $E_{\text{in}} > 0$; zero covariance $\text{cov}(E_{\text{useful}}, E_{\text{in}}) = 0$; small relative uncertainties so linear approximation holds.

**Step-by-Step Derivation:**
1. Compute partial derivatives: $\frac{\partial \eta}{\partial E_{\text{useful}}} = \frac{1}{E_{\text{in}}}$ and $\frac{\partial \eta}{\partial E_{\text{in}}} = -\frac{E_{\text{useful}}}{E_{\text{in}}^2}$.
2. Apply GUM uncorrelated variance law:
   $$u^2(\eta) = \left(\frac{1}{E_{\text{in}}}\right)^2 u^2(E_{\text{useful}}) + \left(-\frac{E_{\text{useful}}}{E_{\text{in}}^2}\right)^2 u^2(E_{\text{in}})$$
3. Divide both sides by $\eta^2 = E_{\text{useful}}^2 / E_{\text{in}}^2$ and take the positive square root:
   $$\frac{u(\eta)}{\eta} = \sqrt{\left(\frac{u(E_{\text{useful}})}{E_{\text{useful}}}\right)^2 + \left(\frac{u(E_{\text{in}})}{E_{\text{in}}}\right)^2}$$

- **Dimensional Consistency:** $[u(E)/E] = [\text{J}]/[\text{J}] = 1$, matching $[u(\eta)/\eta] = 1$.
- **Limitations:** Requires covariance term if $E_{\text{useful}}$ and $E_{\text{in}}$ share correlated instrumentation errors; higher-order terms or Monte Carlo propagation (JCGM 101) are needed for large relative uncertainties.
- **References:** `jcgm2008gum`.
