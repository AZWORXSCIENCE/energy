# Scientific Evidence and Provenance Record: Solar Energy

- **Concept ID:** `energy.fundamentals.solar-energy`
- **Version:** `0.1.0`
- **Validation Level:** `L0`
- **License:** `NOASSERTION`
- **Access Date for Verified Sources:** `2026-12-17`

## Research Methodology

Solar radiation definitions, extraterrestrial flux characterization, semiconductor limits, thermal correlations, and statistical capacity-factor data were drawn from peer-reviewed physics/solar-energy journals, NREL solar-resource handbooks, atmospheric-science textbooks, and U.S. EIA utility-scale statistical tables.

## Source Provenance and Claim-to-Source Mappings

| Major Claim / Formula | Epistemic Class | Source Key | Specific Verified Location |
| :--- | :--- | :--- | :--- |
| Effective solar temperature ~5800 K; terrestrial shortwave spectrum 290–4000 nm (98.5% ETS); TSI stability ±0.2%; GHI/DNI/DHI/POA distinctions; CSP relies solely on DNI | Empirical measurement / solar metrology | `sengupta2024nrelsolar`, `kopp2011tsi` | NREL/TP-5D00-88300 (2024) Ch. 2 Sec. 2.1, 2.2, 2.5; Kopp & Lean (2011) *GRL* 38:L01706 (exact numerical TSI value to be verified from full text at L1) |
| Detailed-balance theoretical limit of single p–n junction PV cells (~44% ultimate zero-temperature peak near $E_g \approx$ 1.1 eV; lower radiative-recombination limit at finite ambient temperature) | Theoretical physical limit | `shockley1961detailed`, `jaffe2018physics` | Shockley & Queisser (1961) *J. Appl. Phys.* 32(3):510–519 |
| Linearized PV temperature-efficiency correlation $\eta(T_c) = \eta_{\text{ref}}[1-\beta(T_c-T_{\text{ref}})]$ | Empirical correlation review | `skoplaki2009pvtemp`, `duffie2020solar` | Skoplaki & Palyvos (2009) *Solar Energy* 83(5):614–624 |
| U.S. utility-scale capacity factors (2015–2025): Solar PV 23.2%–25.6% (24.0% in 2025); Solar Thermal 20.5%–25.0% (23.6% in 2025) | Official historical statistics | `eia2026capacity` | U.S. EIA Electric Power Annual Table 4.08.B (2015–2025) & FAQ id=101 |
| Upstream PV manufacturing water, land, and precious-metal (gold, silver) life-cycle footprints | Life-cycle assessment | `unece2021lca` | UNECE (2021) *LCA of Electricity Generation Options* |

## Mathematical, Dimensional, and Computational Verification

- **Dimensional Consistency (`PASS`):** $[H] = [\text{W/m}^2][\text{s}] = \text{M T}^{-2} = [\text{J/m}^2]$; $[E_{\text{out}}] = [\eta][A][H] = [\text{J}]$; $[\text{CF}] = [\text{J}]/([\text{W}][\text{s}]) = 1$.
- **Computational Verification & Execution Status:** 12/12 test cases in `test_cases.json` passed in the Python 3 verification harness against identical `examples.py` code (`PASS`). Post-extraction repository execution on disk is `NOT RUN`.
- **Independent Expected-Value Reasoning:** Trapezoidal sum (3600 × 2400 = 8.64 MJ/m²), $\cos 60^\circ = 0.5$, linear temperature drop (0.20 × 0.92 = 0.184), and CF = 17.28 / 86.4 = 0.20 were derived analytically by hand.

## System Boundaries, Assumptions, and Limitations

- **Hypothetical vs. Measured Data:** The 6-point hourly irradiance series (`SYNTHETIC_TIMES_S`, `SYNTHETIC_IRRADIANCE_W_M2`) and temperature coefficient (0.004 °C⁻¹) are explicitly synthetic classroom parameters, not meteorological forecasts or module datasheets. Empirical U.S. EIA capacity factors apply strictly to U.S. utility-scale plants during 2015–2025 and cannot be extrapolated universally to other climates, latitudes, or rooftop configurations.
- **Numerical & Model Limitations:** Composite trapezoidal quadrature introduces discretization error under rapid cloud transients; linear temperature model omits irradiance-dependent low-light efficiency drops, spectral mismatch, soiling, and inverter losses.
- **Safety & Scope Exclusion:** Contains no electrical wiring, PV array sizing, inverter specification, roof structural calculations, or grid-interconnection procedures.

## Governance, Provenance Disclosure, and Pending Reviews

- **AI-Generated Research Disclosure:** Synthesized with AI assistance under AZWORXSCIENCE Mission 08 rules.
- **Pending Reviews:** Independent human scientific review **PENDING**; formal rights clearance **PENDING**.
- **Validation & License:** `L0`, `NOASSERTION`.
