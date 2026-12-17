"""Educational computational examples for Energy Sustainability.

Concept ID: energy.fundamentals.sustainability
Version: 0.1.0
Scope: Transparent life-cycle accounting using explicitly labeled hypothetical datasets:
       CO2-equivalent aggregation, functional-unit lifecycle emissions intensity,
       generation-weighted mix intensity, energy payback time, and functional-unit comparisons.
       Not a regulatory inventory, commercial endorsement, or policy prescription.
"""

from __future__ import annotations

import math
from typing import Dict, List, Mapping, Sequence

# Explicitly labeled hypothetical classroom datasets (NOT real country/utility statistics).
SYNTHETIC_MIX_ENERGIES_KWH: tuple[float, ...] = (500.0, 300.0, 200.0)
SYNTHETIC_MIX_INTENSITIES_G_KWH: tuple[float, ...] = (40.0, 15.0, 500.0)

# Documented GWP-100 reference tables (explicitly versioned; user supplies choice explicitly):
# IPCC AR6 WGI (2021) Ch. 7 Table 7.15 (original published) vs. Oct 2025 IPCC Errata.
GWP100_IPCC_AR6_2021_ORIGINAL: Dict[str, float] = {
    "CO2": 1.0,
    "CH4_fossil": 29.8,
    "CH4_non_fossil": 27.0,
    "N2O": 273.0,
}
GWP100_IPCC_AR6_2025_ERRATA: Dict[str, float] = {
    "CO2": 1.0,
    "CH4_fossil": 28.1,
    "CH4_non_fossil": 25.3,
    "N2O": 267.0,
}


def _validate_finite_real(value: float, name: str) -> float:
    """Validate that value is a finite real number (excluding booleans)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number, got {type(value).__name__}.")
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite, got {value!r}.")
    return result


def co2_equivalent_kg(
    gas_masses_kg: Mapping[str, float],
    gwp_factors: Mapping[str, float],
) -> float:
    """Compute aggregated CO2-equivalent mass m_CO2e = sum_i (m_i * GWP_i) in kg CO2e.

    Requires explicit GWP factors to enforce transparency of time horizon and IPCC basis.
    """
    if len(gas_masses_kg) == 0:
        raise ValueError("gas_masses_kg must not be empty.")
    total_co2e = 0.0
    for gas, mass in gas_masses_kg.items():
        if gas not in gwp_factors:
            raise KeyError(f"Missing GWP factor for greenhouse gas {gas!r}.")
        m_val = _validate_finite_real(mass, f"gas_masses_kg[{gas!r}]")
        gwp_val = _validate_finite_real(gwp_factors[gas], f"gwp_factors[{gas!r}]")
        if m_val < 0.0:
            raise ValueError(f"Mass for {gas!r} must be nonnegative.")
        if gwp_val < 0.0:
            raise ValueError(f"GWP factor for {gas!r} must be nonnegative.")
        total_co2e += m_val * gwp_val
    return total_co2e


def lifecycle_emissions_intensity(
    upstream_kg_co2e: float,
    operational_kg_co2e: float,
    downstream_kg_co2e: float,
    lifetime_energy_kwh: float,
) -> float:
    """Compute cradle-to-grave lifecycle GHG intensity in g CO2e / kWh.

    Functional unit: 1 kWh of delivered electricity over system lifetime.
    """
    up = _validate_finite_real(upstream_kg_co2e, "upstream_kg_co2e")
    op = _validate_finite_real(operational_kg_co2e, "operational_kg_co2e")
    dn = _validate_finite_real(downstream_kg_co2e, "downstream_kg_co2e")
    e_life = _validate_finite_real(lifetime_energy_kwh, "lifetime_energy_kwh")
    if up < 0.0 or op < 0.0 or dn < 0.0:
        raise ValueError("Lifecycle stage emissions must be nonnegative.")
    if e_life <= 0.0:
        raise ValueError("lifetime_energy_kwh must be strictly positive.")
    total_g_co2e = (up + op + dn) * 1_000.0
    return total_g_co2e / e_life


def weighted_emissions_intensity(
    energies_kwh: Sequence[float],
    intensities_g_per_kwh: Sequence[float],
) -> float:
    """Compute generation-weighted average emissions intensity in g CO2e / kWh."""
    if len(energies_kwh) != len(intensities_g_per_kwh):
        raise ValueError("energies_kwh and intensities_g_per_kwh must have the same length.")
    if len(energies_kwh) == 0:
        raise ValueError("Input sequences must not be empty.")
    e_vals = [_validate_finite_real(e, f"energies_kwh[{i}]") for i, e in enumerate(energies_kwh)]
    i_vals = [
        _validate_finite_real(val, f"intensities_g_per_kwh[{i}]")
        for i, val in enumerate(intensities_g_per_kwh)
    ]
    for idx, (e, ef) in enumerate(zip(e_vals, i_vals)):
        if e < 0.0:
            raise ValueError(f"energies_kwh[{idx}] must be nonnegative.")
        if ef < 0.0:
            raise ValueError(f"intensities_g_per_kwh[{idx}] must be nonnegative.")
    total_e = sum(e_vals)
    if total_e <= 0.0:
        raise ValueError("Total generated energy must be strictly positive.")
    total_emissions_g = sum(e * ef for e, ef in zip(e_vals, i_vals))
    return total_emissions_g / total_e


def energy_payback_time_years(
    embodied_energy_mj: float,
    annual_net_energy_mj: float,
) -> float:
    """Compute conceptual Energy Payback Time EPBT = E_embodied / E_annual_net in years.

    Assumes numerator and denominator are expressed on the same consistent energy basis.
    """
    e_emb = _validate_finite_real(embodied_energy_mj, "embodied_energy_mj")
    e_ann = _validate_finite_real(annual_net_energy_mj, "annual_net_energy_mj")
    if e_emb < 0.0:
        raise ValueError("embodied_energy_mj must be nonnegative.")
    if e_ann <= 0.0:
        raise ValueError("annual_net_energy_mj must be strictly positive.")
    return e_emb / e_ann


def compare_functional_unit_impacts(
    systems: Sequence[Mapping[str, float]],
) -> List[Dict[str, float]]:
    """Normalize heterogeneous hypothetical energy systems to a shared 1 kWh functional unit.

    Each system mapping must contain:
- 'lifetime_energy_kwh' (> 0)
- 'lifecycle_ghg_kg_co2e' (>= 0)
- 'lifecycle_water_l' (>= 0)
- 'embodied_energy_mj' (>= 0)
    Returns per-kWh intensities for transparent cross-system comparison.
    """
    if len(systems) == 0:
        raise ValueError("systems must not be empty.")
    results: List[Dict[str, float]] = []
    required_keys = (
        "lifetime_energy_kwh",
        "lifecycle_ghg_kg_co2e",
        "lifecycle_water_l",
        "embodied_energy_mj",
    )
    for idx, sys_data in enumerate(systems):
        for k in required_keys:
            if k not in sys_data:
                raise KeyError(f"systems[{idx}] is missing required key {k!r}.")
        e_kwh = _validate_finite_real(sys_data["lifetime_energy_kwh"], f"systems[{idx}].lifetime_energy_kwh")
        ghg_kg = _validate_finite_real(sys_data["lifecycle_ghg_kg_co2e"], f"systems[{idx}].lifecycle_ghg_kg_co2e")
        water_l = _validate_finite_real(sys_data["lifecycle_water_l"], f"systems[{idx}].lifecycle_water_l")
        emb_mj = _validate_finite_real(sys_data["embodied_energy_mj"], f"systems[{idx}].embodied_energy_mj")
        if e_kwh <= 0.0:
            raise ValueError(f"systems[{idx}].lifetime_energy_kwh must be strictly positive.")
        if ghg_kg < 0.0 or water_l < 0.0 or emb_mj < 0.0:
            raise ValueError(f"systems[{idx}] impact quantities must be nonnegative.")
        results.append(
            {
                "ghg_g_co2e_per_kwh": (ghg_kg * 1_000.0) / e_kwh,
                "water_l_per_kwh": water_l / e_kwh,
                "embodied_energy_mj_per_kwh": emb_mj / e_kwh,
            }
        )
    return results
