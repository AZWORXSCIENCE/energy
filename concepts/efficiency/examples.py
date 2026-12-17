"""Educational computational examples for Energy Efficiency.

Concept ID: energy.fundamentals.efficiency
Version: 0.1.0
Scope: Idealized dimensionless efficiency ratios, sequential conversions, Carnot bounds,
       coefficient of performance (COP), energy intensity, and GUM uncertainty propagation.
       Not for equipment selection, HVAC sizing, or installation design.
"""

from __future__ import annotations

import math
from typing import Dict, Sequence

# Explicitly labeled synthetic classroom datasets (not manufacturer specifications).
SYNTHETIC_CASCADE_EFFICIENCIES: tuple[float, ...] = (0.40, 0.90, 0.80)
SYNTHETIC_HEAT_PUMP_CASE: Dict[str, float] = {
    "heat_delivered_j": 1_200.0,
    "work_input_j": 300.0,
}


def _validate_finite_real(value: float, name: str) -> float:
    """Validate that value is a finite real number (excluding booleans)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number, got {type(value).__name__}.")
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite, got {value!r}.")
    return result


def conversion_efficiency(useful_output_j: float, energy_input_j: float) -> float:
    """Compute dimensionless energy conversion efficiency eta = E_useful / E_in in [0, 1]."""
    e_use = _validate_finite_real(useful_output_j, "useful_output_j")
    e_in = _validate_finite_real(energy_input_j, "energy_input_j")
    if e_in <= 0.0:
        raise ValueError("energy_input_j must be strictly positive.")
    if e_use < 0.0:
        raise ValueError("useful_output_j must be nonnegative.")
    if e_use > e_in:
        raise ValueError("useful_output_j cannot exceed energy_input_j for conversion efficiency.")
    return e_use / e_in


def efficiency_percent(useful_output_j: float, energy_input_j: float) -> float:
    """Compute energy conversion efficiency expressed as a percentage in [0, 100]."""
    return 100.0 * conversion_efficiency(useful_output_j, energy_input_j)


def sequential_efficiency(stage_efficiencies: Sequence[float]) -> float:
    """Compute combined efficiency for a strictly non-branching series conversion chain.

    Assumes no intermediate energy recycling, no external auxiliary energy inputs,
    and consistent system boundaries across consecutive stages.
    """
    if len(stage_efficiencies) == 0:
        raise ValueError("stage_efficiencies must contain at least one stage.")
    combined = 1.0
    for idx, eta in enumerate(stage_efficiencies):
        val = _validate_finite_real(eta, f"stage_efficiencies[{idx}]")
        if val < 0.0 or val > 1.0:
            raise ValueError(
                f"Each stage efficiency must lie in [0, 1], got {val} at index {idx}."
            )
        combined *= val
    return combined


def carnot_efficiency(t_cold_k: float, t_hot_k: float) -> float:
    """Compute the ideal reversible Carnot heat-engine upper bound eta_C = 1 - T_C / T_H.

    Temperatures must be absolute temperatures in kelvin (K) with 0 < T_C < T_H.
    """
    tc = _validate_finite_real(t_cold_k, "t_cold_k")
    th = _validate_finite_real(t_hot_k, "t_hot_k")
    if tc <= 0.0 or th <= 0.0:
        raise ValueError("Absolute temperatures in kelvin must be strictly positive.")
    if tc >= th:
        raise ValueError("t_cold_k must be strictly less than t_hot_k.")
    return 1.0 - (tc / th)


def coefficient_of_performance(
    thermal_transfer_j: float,
    work_input_j: float,
    mode: str = "heating",
) -> float:
    """Compute dimensionless Coefficient of Performance (COP) for a thermal transfer cycle.

    In 'heating' mode (heat pump): COP_HP = Q_H / W_in, where Q_H = Q_C + W_in >= W_in.
    In 'cooling' mode (refrigerator): COP_R = Q_C / W_in, where Q_C >= 0.
    COP > 1 does not violate energy conservation because ambient thermal energy Q_C is transferred.
    """
    q = _validate_finite_real(thermal_transfer_j, "thermal_transfer_j")
    w = _validate_finite_real(work_input_j, "work_input_j")
    if w <= 0.0:
        raise ValueError("work_input_j must be strictly positive.")
    if mode == "heating":
        if q < w:
            raise ValueError(
                "For heating mode, delivered heat Q_H must be at least work_input_j (Q_C >= 0)."
            )
        return q / w
    if mode == "cooling":
        if q < 0.0:
            raise ValueError("For cooling mode, extracted heat Q_C must be nonnegative.")
        return q / w
    raise ValueError("mode must be 'heating' or 'cooling'.")


def carnot_cop(t_cold_k: float, t_hot_k: float, mode: str = "heating") -> float:
    """Compute ideal reversible Carnot COP for heating or cooling between reservoirs T_C < T_H."""
    tc = _validate_finite_real(t_cold_k, "t_cold_k")
    th = _validate_finite_real(t_hot_k, "t_hot_k")
    if tc <= 0.0 or th <= 0.0:
        raise ValueError("Absolute temperatures in kelvin must be strictly positive.")
    if tc >= th:
        raise ValueError("t_cold_k must be strictly less than t_hot_k.")
    if mode == "heating":
        return th / (th - tc)
    if mode == "cooling":
        return tc / (th - tc)
    raise ValueError("mode must be 'heating' or 'cooling'.")


def energy_intensity(energy_j: float, output_activity: float) -> float:
    """Compute energy intensity I_E = E / Y (energy per unit physical or economic output)."""
    e = _validate_finite_real(energy_j, "energy_j")
    y = _validate_finite_real(output_activity, "output_activity")
    if e < 0.0:
        raise ValueError("energy_j must be nonnegative.")
    if y <= 0.0:
        raise ValueError("output_activity must be strictly positive.")
    return e / y


def efficiency_uncertainty_gum(
    useful_output_j: float,
    u_useful_j: float,
    energy_input_j: float,
    u_input_j: float,
) -> Dict[str, float]:
    """Propagate uncorrelated standard uncertainties for eta = E_useful / E_in (JCGM 100:2008).

    Uses first-order Taylor expansion: u(eta)/eta = sqrt((u_use/E_use)^2 + (u_in/E_in)^2).
    """
    eta = conversion_efficiency(useful_output_j, energy_input_j)
    u_use = _validate_finite_real(u_useful_j, "u_useful_j")
    u_in = _validate_finite_real(u_input_j, "u_input_j")
    if u_use < 0.0 or u_in < 0.0:
        raise ValueError("Standard uncertainties must be nonnegative.")
    e_use = float(useful_output_j)
    e_in = float(energy_input_j)
    if e_use == 0.0:
        u_eta = u_use / e_in
        rel_u = math.inf if u_eta > 0.0 else 0.0
        return {
            "efficiency": eta,
            "standard_uncertainty": u_eta,
            "relative_uncertainty": rel_u,
        }
    rel_u = math.hypot(u_use / e_use, u_in / e_in)
    u_eta = eta * rel_u
    return {
        "efficiency": eta,
        "standard_uncertainty": u_eta,
        "relative_uncertainty": rel_u,
    }
