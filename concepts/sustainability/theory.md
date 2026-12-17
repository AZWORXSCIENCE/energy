# Energy Sustainability

## 1. Concept ID and Version

- **Concept ID:** `energy.fundamentals.sustainability`
- **Version:** `0.1.0`
- **Domain:** `energy`
- **Schema Version:** `1.2.0`
- **Validation Level:** `L0` (`draft-active`)

## 2. Introduction

Energy sustainability evaluates whether energy systems can reliably provide present human energy services without degrading ecological support systems or compromising the resource base needed by future generations (`wced1987brundtland`, `clarke2022ipccar6wg3`). Because the global energy sector is the single largest source of anthropogenic CO₂ emissions—with global energy-supply greenhouse gas (GHG) emissions reaching approximately 20 GtCO₂-eq/yr in 2019 (of which ~18% were non-CO₂ gases) (`clarke2022ipccar6wg3`)—evaluating energy pathways scientifically requires rigorous, transparent, multi-criteria accounting across climate, materials, land, water, and reliability dimensions.

## 3. Scientific Motivation

Oversimplified slogans—such as calling renewable technologies "zero environmental impact" or comparing power plants using only smokestack emissions—obscure real physical trade-offs. Life-Cycle Assessment (LCA) under ISO 14040 and ISO 14044 establishes a structured scientific methodology to quantify cradle-to-grave burdens per standardized **functional unit**, separating evidence-based physical comparisons from policy preferences or commercial claims (`iso2006lca14040`, `iso2006lca14044`, `heath2012lcaharm`).

## 4. Definitions

- **Sustainable Development:** Development that meets the needs of the present without compromising the ability of future generations to meet their own needs (`wced1987brundtland`).
- **Renewable vs. Nonrenewable Energy Resources:** Renewable resources (solar, wind, hydro, geothermal, sustainably managed biomass) replenish naturally on human timescales; nonrenewable resources (coal, oil, natural gas, uranium) exist in finite geological stocks depleted far faster than natural formation.
- **Greenhouse Gases (GHGs) and CO₂-Equivalent (CO₂e):** Radiatively active atmospheric gases (CO₂, CH₄, N₂O, fluorinated gases) that perturb Earth's top-of-atmosphere energy budget; total anthropogenic effective radiative forcing (1750–2019) was estimated at 2.72 [1.96–3.48] W/m² (`forster2021ipccar6wg1`). **Global Warming Potential (GWP)** expresses the time-integrated radiative forcing of 1 kg of a gas relative to 1 kg of CO₂ over a stated horizon (commonly 100 years, GWP-100).
- **Operational vs. Life-Cycle Emissions:** *Operational emissions* occur during electricity generation (e.g., fuel combustion); *life-cycle emissions* encompass upstream resource extraction, fuel supply, manufacturing, construction, operation/maintenance, and downstream dismantling/disposal (`nrel2021lcaharmonization`).
- **Carbon Intensity and Energy Intensity:** Carbon intensity measures GHG emissions per unit energy delivered (e.g., g CO₂e/kWh); energy intensity measures total energy per unit physical or economic output (`iea2025efficiency`).
- **Life-Cycle Assessment (LCA), Functional Unit, and System Boundary:** Standardized 4-phase iterative method (Goal & Scope, Inventory [LCI], Impact Assessment [LCIA], Interpretation) evaluating inputs, outputs, and potential environmental impacts relative to an explicit **functional unit** (e.g., 1 kWh delivered electricity) within declared **system boundaries** (`iso2006lca14040`, `iso2006lca14044`).
- **Embodied Energy:** Cumulative primary or process energy expended across extraction, manufacturing, transport, construction, and end-of-life of an energy asset.
- **Environmental Externalities:** Environmental damages (climate forcing, air/water pollution, ecosystem disruption) imposed on third parties and future generations that are not automatically reflected in direct market prices.
- **Circular Economy & Demand Management:** Circularity reduces primary material extraction via durability, repair, reuse, remanufacturing, and recycling; demand management shifts or reduces energy demand to ease supply and storage requirements (`clarke2022ipccar6wg3`).

## 5. Learning Objectives

1. Distinguish renewable from nonrenewable resources and operational from life-cycle environmental burdens.
2. Aggregate multi-gas GHG emissions into CO₂e using explicitly versioned GWP-100 metrics.
3. Compute cradle-to-grave emissions intensity, weighted-average grid intensity, and conceptual Energy Payback Time (EPBT).
4. Explain why renewable technologies have non-zero life-cycle impacts (materials, manufacturing, land, water, variability/storage).
5. Identify sources of uncertainty and boundary sensitivity in comparative environmental assessments.

## 6. Physical Principles and Empirical Evidence

1. **Why Renewable Energy Is Not Zero-Impact:** Although solar PV and wind turbines emit zero combustion GHGs during operation, manufacturing polysilicon, steel, concrete, copper, aluminum, composites, and power electronics requires industrial energy and minerals, creating measurable upstream and end-of-life impacts (`nrel2021lcaharmonization`, `unece2021lca`).
2. **Harmonized Empirical Life-Cycle GHG Medians (NREL 2021 Update):** Reviewing approximately 3,000 published LCA studies (<15% passing 3-round screening), NREL's harmonized compilation (NREL/FS-6A50-80580, September 2021) reports median total cradle-to-grave emissions (g CO₂e/kWh delivered) (`nrel2021lcaharmonization`):

| Technology (Utility-Scale) | Upstream Median | Ongoing Combustion | Ongoing Non-Combustion | Downstream Median | Total Life-Cycle Median (g CO₂e/kWh) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Coal | <5 | 1010 | 10 | <5 | **1001** |
| Oil | NR | NR | 71 | NR | **840** |
| Natural Gas | 0.8 | 389 | 12 | 0.02 | **486** |
| Biomass | NR | — | NR | NR | **52** |
| Solar PV (thin-film & c-Si) | ~28 | — | ~10 | NR | **43** |
| Geothermal | 15 | — | 6.9 | 0.53 | **37** |
| Concentrating Solar Power | 20 | — | 10 | ~5 | **28** |
| Hydropower | 6.2 | — | 1.9 | 0.12 | **21** |
| Wind (land & offshore) | 12 | — | 1.8 | 0.34 | **13** |
| Nuclear (light-water) | 2.0 | — | 2.5 | 0.7 | **13** |
| Ocean | NR | — | 0.74 | 0.004 | **8** |

*Note:* Per NREL (2021), individual phase medians draw from different subsets of studies and therefore need not sum to the median of totals (`nrel2021lcaharmonization`). For cross-reference, IPCC AR5 WGIII Annex III Table A.III.2 (2014) is widely cited in secondary compilations as reporting pulverized coal at 740/820/910 and combined-cycle natural gas at 410/490/650 g CO₂eq/kWh (min/median/max) (`schlomer2014ipccar5`).
3. **Metric Vintage Sensitivity (IPCC AR6 2021 vs. Oct 2025 Errata):** Following a radiative-efficiency calculation correction, the IPCC published official AR6 WGI Errata (Version 7 October 2025) replacing Table 7.15 GWP-100 values with CO₂ = 1.000, fossil CH₄ = 28.1 ± 10.4, non-fossil CH₄ = 25.3 ± 10.4, and N₂O = 267 ± 124 (`ipcc2025ar6errata`), compared with the 2021 published Table 7.15 baseline values (fossil CH₄ = 29.8, non-fossil CH₄ = 27.0, N₂O = 273) still used in some corporate GHG reporting frameworks (`forster2021ipccar6wg1`). Transparent scientific accounting must explicitly state which GWP vintage and time horizon are used.
4. **Beyond Carbon — Water, Land, and Critical Minerals:** UNECE (2021; 2020 baseline, 1 kWh functional unit) reports illustrative dissipated water consumption averaging 1.0 L/kWh for natural gas without CCS, 2.4 L/kWh for nuclear, 5.0 L/kWh for pulverized coal with CCS, and 0.0386 L/kWh for a 360-MW European hydropower baseline, while noting PV mineral-scarcity scores driven by precious metals (gold, silver) in power electronics (`unece2021lca`). The IEA (2021) projects that clean energy technologies—requiring Li, Ni, Co, Mn, and graphite for batteries, rare earths for wind permanent magnets, and large volumes of Cu and Al for grids—would raise critical mineral demand by at least four times by 2040 under climate-goal scenarios (`iea2021criticalminerals`).

## 7. Mathematical Foundations

Multi-gas aggregation, functional-unit lifecycle intensity, generation-weighted grid mix intensity, and conceptual Energy Payback Time:

$$m_{\text{CO}_2\text{e}} = \sum_i m_i\,\text{GWP}_i, \qquad \text{EF}_{\text{LC}} = \frac{E_{\text{up}} + E_{\text{op}} + E_{\text{down}}}{E_{\text{life}}}$$

$$\overline{\text{EF}} = \frac{\sum_j E_j\,\text{EF}_j}{\sum_j E_j}, \qquad \text{EPBT} = \frac{E_{\text{embodied}}}{E_{\text{annual,net}}}$$

## 8. Equations and Units

| Quantity | Symbol | Standard Unit | Notes |
| :--- | :---: | :---: | :--- |
| CO₂-equivalent mass | $m_{\text{CO}_2\text{e}}$ | kg CO₂e (or g, t) | Depends on stated GWP horizon & IPCC edition |
| Emissions intensity | $\text{EF}_{\text{LC}}, \overline{\text{EF}}$ | g CO₂e/kWh | Numerically equivalent to kg CO₂e/MWh |
| Water intensity | $W_{\text{int}}$ | L/kWh | Numerically equivalent to m³/MWh |
| Energy Payback Time | EPBT | yr | Numerator & denominator must share energy basis |

## 9. Idealized Energy Models

Simple linear attributional LCA models sum stage inventories and divide by lifetime output. Consequential and prospective LCA (such as UNECE's 2020–2050 scenarios) further account for decarbonizing background electricity grids and industrial process changes (`unece2021lca`). At high shares of variable solar and wind, system-level sustainability must also include storage, transmission, and demand-side flexibility (`clarke2022ipccar6wg3`, `denholm2021nrelstorage`).

## 10. Worked Examples

All numerical calculations below use **explicitly labeled hypothetical classroom datasets** (not real utility or national inventories).

**Example 1 — CO₂e Aggregation & IPCC GWP Vintage Sensitivity:** Suppose a hypothetical industrial energy process emits 100 kg CO₂, 2.0 kg fossil CH₄, and 0.5 kg N₂O:
- Under IPCC AR6 WGI (2021 original Table 7.15: 1.0, 29.8, 273): $m_{\text{CO}_2\text{e}}$ = 100(1.0) + 2.0(29.8) + 0.5(273) = 100 + 59.6 + 136.5 = 296.1 kg CO₂e.
- Under IPCC AR6 WGI (Oct 2025 Errata Table 7.15: 1.0, 28.1, 267): $m_{\text{CO}_2\text{e}}$ = 100(1.0) + 2.0(28.1) + 0.5(267) = 100 + 56.2 + 133.5 = 289.7 kg CO₂e (a 2.16% change arising purely from updated metric physics).

**Example 2 — Cradle-to-Grave Lifecycle Emissions Intensity:** A hypothetical renewable installation has 120,000 kg CO₂e upstream, 0 kg CO₂e operational, and 15,000 kg CO₂e downstream emissions, delivering 4,500,000 kWh over its lifetime:
- Total emissions = 135,000 kg = 135,000,000 g CO₂e.
- $\text{EF}_{\text{LC}}$ = 135,000,000 / 4,500,000 = 30.0 g CO₂e/kWh. Zero operational emissions does not mean zero lifecycle emissions.

**Example 3 — Weighted-Average Electricity Mix & EPBT:**
- Hypothetical 1,000 kWh mix: 500 kWh at 40 g CO₂e/kWh, 300 kWh at 15 g CO₂e/kWh, and 200 kWh at 500 g CO₂e/kWh:
  $$\overline{\text{EF}} = \frac{500(40) + 300(15) + 200(500)}{500 + 300 + 200} = \frac{20{,}000 + 4{,}500 + 100{,}000}{1000} = 124.5\,\text{g CO}_2\text{e/kWh}$$
  Notice that taking a naive unweighted average (40 + 15 + 500) / 3 = 185.0 g CO₂e/kWh would misstate the mix by nearly 50%.
- Hypothetical Energy Payback Time: embodied energy 2500 MJ divided by 1000 MJ/yr annual net output (same energy basis) gives EPBT = 2.50 years.

## 11. System Boundaries

Under ISO 14040/14044, changing boundaries from *gate-to-gate* (operational combustion only) to *cradle-to-gate* (through manufacturing) or *cradle-to-grave* (including decommissioning/recycling) fundamentally alters results (`iso2006lca14040`, `iso2006lca14044`). For fossil fuels, methane leakage rates across extraction and pipelines strongly influence gas and coal footprints (`unece2021lca`); for renewables, manufacturing grid electricity intensity and asset lifetime dominate (`heath2012lcaharm`).

## 12. Scientific Assumptions

- Comparable functional units (1 kWh delivered) across compared systems.
- Explicit documentation of GWP horizon/vintage, geographic region, and temporal baseline.
- Separation of descriptive scientific metrics from normative policy weighting across impact categories.

## 13. Environmental and Social Trade-Offs

Energy transitions involve genuine multi-dimensional trade-offs: shifting from fossil fuels to solar, wind, and batteries sharply reduces lifecycle greenhouse gases and local combustion air pollutants, while shifting upstream pressures toward mineral extraction, refining supply chains, land siting, and end-of-life recycling (`iea2021criticalminerals`, `unece2021lca`, `clarke2022ipccar6wg3`). Social equity dimensions—such as universal clean energy access, affordability, local community impacts of mining/siting, and workforce transition—are integral to sustainable development (`wced1987brundtland`, `clarke2022ipccar6wg3`).

## 14. Common Misconceptions

- **"Solar and wind have zero environmental impact."** False; operational combustion is zero, but upstream manufacturing, land, water, and materials impose measurable life-cycle impacts (`nrel2021lcaharmonization`, `unece2021lca`).
- **"CO₂-equivalent is a fixed physical property independent of time horizon."** False; short-lived methane has a much larger GWP over 20 years (~80) than over 100 years (~25–30), and values carry substantial physical uncertainty (`forster2021ipccar6wg1`, `ipcc2025ar6errata`).
- **"One study's regional LCA number applies universally worldwide."** False; regional solar irradiance, wind regimes, grid mixes, and fuel leakage rates produce wide valid ranges (`unece2021lca`, `heath2012lcaharm`).

## 15. Model Limitations

Attributional classroom LCA averages do not capture marginal grid displacement, market-mediated land-use change, local watershed stress, or socio-political supply-chain risks. Scientific assessment can quantify trade-offs and uncertainties (`jcgm2008gum`), whereas prioritizing among competing impact categories (e.g., climate vs. land vs. cost) involves societal value judgments beyond pure physics.

## 16. Scientific Citation Keys

`bipm2026si`, `jcgm2008gum`, `wced1987brundtland`, `iso2006lca14040`, `iso2006lca14044`, `heath2012lcaharm`, `schlomer2014ipccar5`, `forster2021ipccar6wg1`, `ipcc2025ar6errata`, `clarke2022ipccar6wg3`, `nrel2021lcaharmonization`, `unece2021lca`, `iea2021criticalminerals`, `iea2024batteries`, `iea2025efficiency`, `denholm2021nrelstorage`.

## 17. Connections to Related Concepts

- **Prerequisites:** `energy.fundamentals.solar-energy`, `energy.fundamentals.wind-energy`, `energy.fundamentals.energy-storage`.
- **Synthesizes:** Connects all Mission 08 energy conversion, efficiency, renewable resource, and storage foundations into system-level environmental evaluation.

## 18. Summary

Energy sustainability applies cradle-to-grave life-cycle accounting across standardized functional units to compare climate, energy, material, land, and water impacts transparently. Distinguishing operational from life-cycle footprints, documenting GWP vintages and uncertainties, and recognizing multi-dimensional trade-offs enable scientifically grounded evaluation of energy systems without conflating science with policy preference.
