# Derivations: Energy Conversion

- **Concept ID:** `energy.fundamentals.energy-conversion`
- **Version:** `0.1.0`

## Derivation 1: Energy–Power–Time Relationship and Exact kWh–Joule Identity

- **Starting Physical Principle:** Definition of instantaneous power as the time rate of energy transfer (`moebs2016up1`, `bipm2026si`).
- **Variables and Units:** Energy $E$ [J], instantaneous power $P(t)$ [W = J/s], time $t$ [s], time interval $\Delta t = t_2 - t_1$ [s], average power $\bar{P}$ [W].
- **System Boundary:** Any macroscopic boundary across which energy flows at rate $P(t)$.
- **Assumptions:** $P(t)$ is integrable on $[t_1, t_2]$ with $\Delta t > 0$.

**Step-by-Step Derivation:**
1. Start from the differential definition of power:
   $$P(t) = \frac{dE}{dt}$$
2. Integrate both sides from $t_1$ to $t_2$:
   $$E = \int_{t_1}^{t_2} P(t)\,dt$$
3. Define time-averaged power $\bar{P} \equiv \frac{1}{\Delta t}\int_{t_1}^{t_2} P(t)\,dt$, yielding the exact algebraic identity:
   $$E = \bar{P}\,\Delta t$$
4. Substitute SI prefix k = 10³ and exact time conversion 1 h = 60 min = 3600 s (`thompson2008nist811` App. B.8):
   $$1\,\text{kWh} = (10^3\,\text{W})(3600\,\text{s}) = (10^3\,\text{J}\cdot\text{s}^{-1})(3600\,\text{s}) = 3.6 \times 10^6\,\text{J}$$

- **Dimensional Consistency:** $[P][\Delta t] = (\text{M L}^2 \text{T}^{-3})(\text{T}) = \text{M L}^2 \text{T}^{-2} = [\text{J}]$.
- **Interpretation and Limitations:** Exact mathematical identity for any constant or properly averaged power; substituting peak rated power for average power overestimates actual energy whenever power varies in time.
- **References:** `bipm2026si`, `thompson2008nist811`, `moebs2016up1`.

## Derivation 2: Steady-State Energy Balance from the First Law of Thermodynamics

- **Starting Physical Principle:** Conservation of energy for a closed or open system (`moebs2016up2`, `moran2018thermo`).
- **Variables and Units:** Total stored system energy $E_{\text{sys}} = U + E_k + E_p$ [J], total inflow $E_{\text{in}}$ [J], total outflow $E_{\text{out}} = E_{\text{useful}} + E_{\text{loss}}$ [J], heat in $Q$ [J], work out $W$ [J].
- **System Boundary:** Fixed control boundary enclosing the conversion device over interval $\Delta t$.
- **Assumptions:** Non-relativistic regime; no nuclear mass-energy conversion; all crossing flows are accounted as either useful or dissipated.

**Step-by-Step Derivation:**
1. General conservation statement over $[t_1, t_2]$:
   $$\Delta E_{\text{sys}} = E_{\text{in}} - E_{\text{out}}$$
2. Partition total outflow into intended useful energy and unrecovered dissipated energy, $E_{\text{out}} = E_{\text{useful}} + E_{\text{loss}}$:
   $$E_{\text{in}} = E_{\text{useful}} + E_{\text{loss}} + \Delta E_{\text{sys}}$$
3. For a stationary closed system ($\Delta E_k = \Delta E_p = 0$) where boundary transfers consist strictly of heat $Q$ in and work $W$ out, $E_{\text{in}} - E_{\text{out}} = Q - W$, yielding:
   $$\Delta U = Q - W$$
4. For a passive steady-state converter ($\Delta E_{\text{sys}} = 0$) with $E_{\text{loss}} \ge 0$:
   $$E_{\text{in}} = E_{\text{useful}} + E_{\text{loss}} \implies E_{\text{useful}} \le E_{\text{in}}$$

- **Dimensional Consistency:** Every additive term has dimensions $\text{M L}^2 \text{T}^{-2}$ [J].
- **Interpretation and Limitations:** Conservation constrains the sum of outputs and losses, but cannot by itself predict the split between $E_{\text{useful}}$ and $E_{\text{loss}}$ without Second-Law or physical-mechanism models.
- **References:** `moebs2016up2`, `moran2018thermo`, `jaffe2018physics`.

## Derivation 3: Translational Kinetic Energy via the Work–Energy Theorem

- **Starting Physical Principle:** Newton's Second Law and mechanical work definition (`moebs2016up1`).
- **Variables and Units:** Mass $m$ [kg], speed $v$ [m/s], net force $F$ [N = kg·m/s²], displacement $x$ [m], kinetic energy $E_k$ [J].
- **System Boundary:** Rigid particle of constant mass $m$ accelerating along one dimension from rest ($v_0 = 0$) to speed $v$.
- **Assumptions:** Classical regime ($v \ll c$), constant mass, rigid translational motion without rotation or internal heating.

**Step-by-Step Derivation:**
1. Net mechanical work along displacement: $W_{\text{net}} = \int_{x_0}^{x} F\,dx' = \int_{x_0}^{x} m\frac{dv}{dt}\,dx'$.
2. Apply chain rule $\frac{dv}{dt}\,dx' = \frac{dx'}{dt}\,dv = v'\,dv'$:
   $$W_{\text{net}} = \int_{0}^{v} m v'\,dv' = \frac{1}{2} m v^2 \equiv E_k$$

- **Dimensional Consistency:** $[m][v]^2 = \text{M}(\text{L T}^{-1})^2 = \text{M L}^2 \text{T}^{-2} = [\text{J}]$.
- **Interpretation and Limitations:** Foundation for mechanical and wind kinetic energy models; breaks down at relativistic speeds or for variable-mass systems without momentum-flux corrections.
- **References:** `moebs2016up1`, `jaffe2018physics`.
