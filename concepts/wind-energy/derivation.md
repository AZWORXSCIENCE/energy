# Derivations: Wind Energy

- **Concept ID:** `energy.fundamentals.wind-energy`
- **Version:** `0.1.0`

## Derivation 1: Idealized Wind Kinetic Power Flux ($\frac{1}{2}\rho A v^3$)

- **Starting Physical Principle:** Translational kinetic energy of a fluid parcel crossing a control plane (`moebs2016up1`, `manwell2009wind`).
- **Variables and Units:** Air density $\rho$ [kg/m³], swept cross-sectional area $A$ [m²], uniform perpendicular wind speed $v$ [m/s], mass flow rate $\dot{m}$ [kg/s], available power $P_{\text{avail}}$ [W].
- **System Boundary:** Planar control surface of area $A$ perpendicular to steady uniform airflow.
- **Assumptions:** Incompressible fluid ($\rho = \text{const}$), spatially uniform velocity $v$ normal to $A$.

**Step-by-Step Derivation:**
1. During infinitesimal interval $dt$, a cylinder of air of length $dx = v\,dt$ and volume $dV = A\,v\,dt$ crosses area $A$, carrying mass $dm = \rho A v\,dt$, so $\dot{m} = dm/dt = \rho A v$.
2. Its translational kinetic energy is $dE_k = \frac{1}{2}(dm)v^2 = \frac{1}{2}\rho A v^3\,dt$.
3. Dividing by $dt$ gives available kinetic power and power density:
   $$P_{\text{avail}} = \frac{dE_k}{dt} = \frac{1}{2}\rho A v^3, \qquad \frac{P_{\text{avail}}}{A} = \frac{1}{2}\rho v^3$$

- **Dimensional Consistency:** $[\rho][A][v^3] = (\text{M L}^{-3})(\text{L}^2)(\text{L}^3\text{T}^{-3}) = \text{M L}^2\text{T}^{-3} = [\text{W}]$.
- **Limitations:** Describes undisturbed free-stream kinetic flux only, before aerodynamic extraction losses or turbine power capping.
- **References:** `manwell2009wind`, `jaffe2018physics`.

## Derivation 2: Betz–Joukowsky Limit via 1D Ideal Actuator-Disk Theory

- **Starting Physical Principle:** Conservation of mass, axial linear momentum, and Bernoulli mechanical energy upstream and downstream of an ideal pressure-discontinuity actuator disk (`manwell2009wind`, `okulov2012betz`).
- **Variables and Units:** Upstream speed $v_1$ [m/s], speed at disk $v_d$ [m/s], far-wake speed $v_2$ [m/s], disk area $A$ [m²], thrust force $T$ [N], axial induction factor $a \equiv (v_1 - v_d)/v_1$ [1], power coefficient $C_P$ [1].
- **System Boundary:** Expanding frictionless streamtube passing through the bare actuator disk from far upstream ($p_1 = p_\infty$) to far downstream ($p_2 = p_\infty$).
- **Assumptions:** Steady, incompressible, inviscid, irrotational (zero wake swirl), uniform disk loading, unconstrained outer flow, $0 \le a \le 0.5$ (so $v_2 \ge 0$).

**Step-by-Step Derivation:**
1. Mass flow through disk: $\dot{m} = \rho A v_d$. Axial momentum change yields thrust $T = \dot{m}(v_1 - v_2) = \rho A v_d (v_1 - v_2)$.
2. Applying Bernoulli's equation separately upstream ($p_\infty + \frac{1}{2}\rho v_1^2 = p_d^+ + \frac{1}{2}\rho v_d^2$) and downstream ($p_d^- + \frac{1}{2}\rho v_d^2 = p_\infty + \frac{1}{2}\rho v_2^2$) yields the pressure drop across the disk: $\Delta p = p_d^+ - p_d^- = \frac{1}{2}\rho(v_1^2 - v_2^2)$, so $T = A\Delta p = \frac{1}{2}\rho A(v_1^2 - v_2^2)$.
3. Equating the two thrust expressions gives Froude's theorem:
   $$\rho A v_d(v_1 - v_2) = \frac{1}{2}\rho A(v_1 - v_2)(v_1 + v_2) \implies v_d = \frac{v_1 + v_2}{2}$$
4. Substituting $v_d = v_1(1 - a)$ gives $v_2 = v_1(1 - 2a)$ and $v_1 - v_2 = 2 a v_1$.
5. Power extracted by the disk is $P_{\text{ext}} = T v_d = \rho A v_d^2 (v_1 - v_2) = \rho A v_1^2(1-a)^2 (2 a v_1) = 2\rho A v_1^3 a(1-a)^2$.
6. Dividing by $P_{\text{avail}} = \frac{1}{2}\rho A v_1^3$ yields:
   $$C_P(a) = \frac{P_{\text{ext}}}{P_{\text{avail}}} = 4 a (1 - a)^2$$
7. Maximize $C_P(a)$ on $[0, 0.5]$:
   $$\frac{dC_P}{da} = 4(1 - a)^2 - 8 a (1 - a) = 4(1 - a)(1 - 3a) = 0 \implies a^* = \frac{1}{3}$$
   Since $d^2C_P/da^2|_{a=1/3} = -16 < 0$, $a^* = 1/3$ is the unique maximum:
   $$C_{P,\max} = 4\left(\frac{1}{3}\right)\left(\frac{2}{3}\right)^2 = \frac{16}{27} \approx 0.592593$$

- **Dimensional Consistency:** $a$ and $C_P$ are pure ratios of velocities/powers (dimension `1`).
- **Limitations:** Ideal upper limit for an unconstrained bare disk; real turbines lose additional power to wake rotation, blade drag, finite blade count, and mechanical-electrical conversion (`okulov2012betz`, `manwell2009wind`).
- **References:** `okulov2012betz`, `manwell2009wind`.

## Derivation 3: Jensen's Inequality for Cubic Wind-Speed Averaging

- **Starting Physical Principle:** Strict convexity of $g(v) = v^3$ on $[0, \infty)$ (`manwell2009wind`).
- **Variables and Units:** Nonnegative wind-speed samples $v_1, \dots, v_n$ [m/s], mean speed $\bar{v} = \frac{1}{n}\sum v_i$ [m/s], Energy Pattern Factor $K_e$ [1].

**Step-by-Step Derivation:**
1. Note that $g''(v) = 6v \ge 0$ for all $v \ge 0$, proving $g(v) = v^3$ is convex on $[0, \infty)$ (strictly convex on $(0, \infty)$).
2. By Jensen's inequality for convex functions applied to equal-weight samples:
   $$\langle v^3 \rangle = \frac{1}{n}\sum_{i=1}^{n} v_i^3 \ge \left(\frac{1}{n}\sum_{i=1}^{n} v_i\right)^3 = \bar{v}^3 \implies K_e = \frac{\langle v^3 \rangle}{\bar{v}^3} \ge 1$$
   with equality if and only if all $v_i$ are identical (constant wind).

- **Dimensional Consistency:** $[\langle v^3 \rangle]/[\bar{v}^3] = (\text{L}^3\text{T}^{-3})/(\text{L}^3\text{T}^{-3}) = 1$.
- **Interpretation:** Using $\bar{v}^3$ underestimates true mean available wind power by factor $K_e$ whenever wind varies.
- **References:** `manwell2009wind`, `justus1978weibull`.
