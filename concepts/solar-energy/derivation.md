# Derivations: Solar Energy

- **Concept ID:** `energy.fundamentals.solar-energy`
- **Version:** `0.1.0`

## Derivation 1: Horizontal Irradiance Decomposition (GHI, DNI, DHI)

- **Starting Physical Principle:** Geometric projection of collimated radiant flux onto a planar horizontal surface plus sky diffuse flux (`duffie2020solar`, `sengupta2024nrelsolar`).
- **Variables and Units:** DNI [W/m²], DHI [W/m²], GHI [W/m²], solar zenith angle $\theta_z$ [rad], unit area $dA$ [m²].
- **System Boundary:** Horizontal infinitesimal receiving element at Earth's surface.
- **Assumptions:** Sun at or above horizon ($0 \le \theta_z \le \pi/2$); negligible ground-reflected radiation on a horizontal plane.

**Step-by-Step Derivation:**
1. A direct solar beam of cross-sectional area $dA_\perp$ carries radiant power $dP_{\text{beam}} = \text{DNI}\,dA_\perp$.
2. When projected onto a horizontal plane tilted by $\theta_z$ relative to the beam normal, the illuminated horizontal area is $dA_h = dA_\perp / \cos\theta_z$.
3. Thus the direct horizontal irradiance component is $dP_{\text{beam}}/dA_h = \text{DNI}\cos\theta_z$.
4. Adding downward scattered sky diffuse irradiance DHI gives:
   $$\text{GHI} = \text{DNI}\cos\theta_z + \text{DHI}$$

- **Dimensional Consistency:** $\cos\theta_z$ is dimensionless, so $[\text{GHI}] = [\text{DNI}] = [\text{DHI}] = \text{M T}^{-3}$ [W/m²].
- **Limitations:** Tilted surfaces (POA irradiance) additionally require angle-of-incidence projection, diffuse transposition models, and ground-albedo reflection.
- **References:** `duffie2020solar`, `sengupta2024nrelsolar`.

## Derivation 2: Discrete Time Integration of Irradiance and Idealized Converted Energy

- **Starting Physical Principle:** Conservation of radiant energy flux integrated over area and time (`duffie2020solar`, `bipm2026si`).
- **Variables and Units:** Irradiance $G(t)$ [W/m²], irradiation $H$ [J/m²], area $A$ [m²], efficiency $\eta$ [1], converted energy $E_{\text{out}}$ [J], timestamps $t_0 < t_1 < \dots < t_N$ [s].
- **System Boundary:** Planar solar collector aperture of area $A$ over $[t_0, t_N]$.
- **Assumptions:** Spatially uniform irradiance across $A$; piecewise-linear interpolation of $G(t)$ between discrete timestamps; constant effective efficiency $\eta$.

**Step-by-Step Derivation:**
1. Instantaneous incident radiant power is $P_{\text{in}}(t) = A\,G(t)$ and idealized converted output power is $P_{\text{out}}(t) = \eta A\,G(t)$.
2. Integrating over $[t_0, t_N]$ with constant $\eta$ and $A$:
   $$E_{\text{out}} = \int_{t_0}^{t_N} \eta A\,G(t)\,dt = \eta A \int_{t_0}^{t_N} G(t)\,dt = \eta A H$$
3. Approximating $H$ on each subinterval $[t_i, t_{i+1}]$ by a trapezoid of width $\Delta t_i = t_{i+1} - t_i$ yields:
   $$H \approx \sum_{i=0}^{N-1} \frac{G(t_i) + G(t_{i+1})}{2}\,(t_{i+1} - t_i)$$

- **Dimensional Consistency:** $[H] = (\text{M T}^{-3})(\text{T}) = \text{M T}^{-2}$ [J/m²]; $[E_{\text{out}}] = (1)(\text{L}^2)(\text{M T}^{-2}) = \text{M L}^2 \text{T}^{-2}$ [J].
- **Limitations:** Coarse sampling intervals smooth out rapid cloud transients; in physical PV systems, $\eta$ varies nonlinearly with irradiance and cell temperature.
- **References:** `duffie2020solar`, `sengupta2024nrelsolar`.

## Derivation 3: Linearized PV Temperature Correlation and Descriptive Capacity Factor

- **Starting Physical Principle:** First-order Taylor expansion of empirical PV efficiency $\eta(T_c)$ around standard reference temperature $T_{\text{ref}}$ (`skoplaki2009pvtemp`), and definition of capacity factor (`eia2026capacity`).
- **Variables and Units:** $\eta_{\text{ref}}$ [1], $\beta = -\frac{1}{\eta_{\text{ref}}}\left.\frac{d\eta}{dT_c}\right|_{T_{\text{ref}}}$ [1/K], $T_c, T_{\text{ref}}$ [K or °C], $E_{\text{actual}}$ [J], $P_{\text{rated}}$ [W], $\Delta t$ [s].
- **Assumptions:** Moderate temperature excursions around $T_{\text{ref}}$; $P_{\text{rated}} > 0$ and $\Delta t > 0$.

**Step-by-Step Derivation:**
1. Expand $\eta(T_c)$ to first order around $T_{\text{ref}}$:
   $$\eta(T_c) \approx \eta(T_{\text{ref}}) + \left.\frac{d\eta}{dT_c}\right|_{T_{\text{ref}}}(T_c - T_{\text{ref}}) = \eta_{\text{ref}}\left[1 - \beta(T_c - T_{\text{ref}})\right]$$
2. Because $T_c - T_{\text{ref}}$ is a temperature *difference*, $\Delta T[\text{K}] = \Delta t[^\circ\text{C}]$ identically (`bipm2026si`).
3. Define maximum rated energy over $\Delta t$ as $E_{\max} = P_{\text{rated}}\Delta t$; then:
   $$\text{CF} = \frac{E_{\text{actual}}}{E_{\max}} = \frac{E_{\text{actual}}}{P_{\text{rated}}\Delta t} = \frac{\bar{P}}{P_{\text{rated}}}$$

- **Dimensional Consistency:** $[\beta][\Delta T] = \text{K}^{-1}\cdot\text{K} = 1$; $[\text{CF}] = [\text{J}]/([\text{W}][\text{s}]) = 1$.
- **Limitations:** $\beta$ is an empirical technology-dependent parameter (not a physical constant); linear extrapolation breaks down at extreme temperatures.
- **References:** `skoplaki2009pvtemp`, `eia2026capacity`, `bipm2026si`.
