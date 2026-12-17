# Scientific Evidence and Provenance Record: Energy Sustainability

- **Concept ID:** `energy.fundamentals.sustainability`
- **Version:** `0.1.0`
- **Validation Level:** `L0`
- **License:** `NOASSERTION`
- **Access Date for Verified Sources:** `2026-12-17`

## Research Methodology

Sustainability principles, LCA standards, harmonized lifecycle GHG distributions, water/land/mineral indicators, and radiative-forcing GWP metrics were sourced from WCED, ISO, IPCC AR5/AR6 (including official October 2025 errata), NREL, UNECE, and IEA publications. Direct primary PDF extractions are explicitly distinguished from secondary cross-reference citations.

## Source Provenance and Claim-to-Source Mappings

| Major Claim / Formula | Epistemic Class | Source Key | Specific Verified Location & Provenance Note |
| :--- | :--- | :--- | :--- |
| Sustainable development definition | Foundational international framework | `wced1987brundtland` | WCED (1987) *Our Common Future*, Ch. 2 |
| Four-phase LCA framework, functional unit, system boundaries | International standard | `iso2006lca14040`, `iso2006lca14044` | ISO 14040:2006 & ISO 14044:2006 (adopted as SNI ISO 14040:2016 / 14044:2017) |
| Anthropogenic ERF 2.72 [1.96–3.48] W/m² (1750–2019); Oct 2025 Errata GWP-100 (CO₂ 1.000, fossil CH₄ 28.1 ± 10.4, non-fossil CH₄ 25.3 ± 10.4, N₂O 267 ± 124) vs. 2021 original values (29.8, 27.0, 273) | Intergovernmental physical-climate assessment | `forster2021ipccar6wg1`, `ipcc2025ar6errata` | ERF verified directly from IPCC AR6 WGI Ch. 7 PDF; Oct 2025 corrected GWP-100 values verified directly from official IPCC AR6 WGI Errata PDF (Version 7 Oct 2025); 2021 pre-errata comparison values (29.8, 27.0, 273) corroborated via technical GWP reference compilations and prior Ch. 7 erratum (`27.0`) |
| Global energy supply GHG 20 GtCO₂-eq/yr in 2019 (~18% non-CO₂); 2019 CO₂ shares: coal ~44%, oil ~34%, gas ~22% | Intergovernmental synthesis | `clarke2022ipccar6wg3` | IPCC AR6 WGIII Ch. 6 Sec. 6.1, Fig. 6.3 (primary IPCC web/PDF) |
| Harmonized lifecycle GHG medians across 14 technologies (Coal 1001, Oil 840, Gas 486, PV 43, Wind 13, Nuclear 13, PSH 7.4, Li-ion 33 g CO₂e/kWh); harmonization method | Harmonized empirical meta-analysis | `nrel2021lcaharmonization`, `heath2012lcaharm`, `schlomer2014ipccar5` | Primary extraction from NREL/FS-6A50-80580 (2021) Table 1; Heath & Mann (2012) *JIE* 16(S1):S8–S11; IPCC AR5 Annex III Table A.III.2 pulverized-coal (740/820/910) and gas-CC (410/490/650) figures corroborated via secondary citations (direct PDF table extraction recommended at L1) |
| Dissipated water (NG 1.0, nuclear 2.4, coal+CCS 5.0, EU hydro 0.0386 L/kWh), land occupation, PV precious-metal scarcity; critical minerals ≥4× by 2040 under climate goals | Life-cycle & scenario assessments | `unece2021lca`, `iea2021criticalminerals` | Primary extractions from UNECE (2021) 2020/2050 LCA PDF and IEA (2021) *Critical Minerals* Exec. Summary |

## Mathematical, Dimensional, and Computational Verification

- **Dimensional Consistency (`PASS`):** $[m_{\text{CO}_2\text{e}}] = \text{kg}$; $[\text{EF}_{\text{LC}}] = [\overline{\text{EF}}]$ = g CO₂e/kWh; $[\text{EPBT}] = [\text{MJ}]/[\text{MJ/yr}] = \text{yr}$.
- **Computational Verification & Execution Status:** 12/12 test cases in `test_cases.json` (including both IPCC 2021 and Oct 2025 GWP-100 tests, weighted averages, functional-unit comparisons, and exception checks) passed in the Python 3 verification harness (`12/12 PASS`). Execution on final extracted repository files is `NOT RUN`.
- **Independent Expected-Value Reasoning:** All linear combinations (296.1 vs. 289.7 kg CO₂e, 30.0 and 124.5 g CO₂e/kWh, 2.5 yr) were calculated analytically by hand.

## System Boundaries, Assumptions, and Limitations

- **Hypothetical vs. Measured Data:** All classroom numerical inputs (500/300/200 kWh, 100/2/0.5 kg) are explicitly labeled hypothetical datasets. All reported empirical data explicitly state source, date, geographic/technology scope, functional unit, and reporting caveats.
- **Environmental Accounting Limitations & Uncertainties:** Attributional averages omit marginal dispatch dynamics; GWP-100 reflects a normative 100-year horizon choice; methane leakage rates, manufacturing grid mixes, and ore-grade declines create wide uncertainty bands. Scientific metrics are strictly distinguished from policy preferences.

## Governance, Provenance Disclosure, and Pending Reviews

- **AI-Generated Research Disclosure:** Synthesized with AI assistance under AZWORXSCIENCE Mission 08 rules.
- **Pending Reviews:** Independent human scientific review **PENDING**; formal rights clearance **PENDING**.
- **Validation & License:** `L0`, `NOASSERTION`.
