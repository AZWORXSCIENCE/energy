"""Educational computational examples for Solar Energy.

Concept ID: energy.fundamentals.solar-energy
Version: 0.1.0
Scope: Conceptual solar radiation accounting, irradiance vs. irradiation integration,
       idealized conversion efficiency, linearized PV temperature sensitivity, and
       descriptive capacity factor.
       Not for PV array sizing, electrical wiring, inverter specification, or generation forecasting.
"""

from __future__ import annotations

import math
from typing import Sequence

# Explicitly labeled synthetic hourly daylight irradiance profile (NOT a weather forecast).
SYNTHETIC_TIMES_S: tuple[float, ...] = (0.0, 3_600.0, 7_200.0, 10_800.0, 14_400.0, 18_000.0)
SYNTHETIC_IRRADIANCE_W_M2: tuple[float, ...] = (0.0, 300.0, 600.0, 800.0, 600.0, 200.0)


def _validate_finite_real(value: float, name: str) -> float:
    """Validate that value is a finite real number (excluding booleans)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number, got {type(value).__name__}.")
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite, got {value!r}.")
    return result


def global_horizontal_irradiance(
    dni_w_m2: float,
    zenith_deg: float,
    dhi_w_m2: float,
) -> float:
    """Compute Global Horizontal Irradiance GHI = DNI * cos(theta_z) + DHI in W/m^2.

    Valid for solar zenith angles theta_z in [0, 90] degrees (Sun at or above horizon).
    """
    dni = _validate_finite_real(dni_w_m2, "dni_w_m2")
    zen = _validate_finite_real(zenith_deg, "zenith_deg")
    dhi = _validate_finite_real(dhi_w_m2, "dhi_w_m2")
    if dni < 0.0:
        raise ValueError("dni_w_m2 must be nonnegative.")
    if dhi < 0.0:
        raise ValueError("dhi_w_m2 must be nonnegative.")
    if zen < 0.0 or zen > 90.0:
        raise ValueError("zenith_deg must lie within [0, 90] degrees.")
    cos_z = 0.0 if zen == 90.0 else math.cos(math.radians(zen))
    return dni * cos_z + dhi


def integrate_irradiance_trapezoid(
    times_s: Sequence[float],
    irradiance_w_m2: Sequence[float],
) -> float:
    """Integrate discrete irradiance G(t) [W/m^2] over time [s] to obtain irradiation H [J/m^2].

    Uses deterministic composite trapezoidal quadrature over strictly increasing timestamps.
    """
    if len(times_s) != len(irradiance_w_m2):
        raise ValueError("times_s and irradiance_w_m2 must have the same length.")
    if len(times_s) < 2:
        raise ValueError("At least two time-irradiance samples are required.")
    t_vals = [_validate_finite_real(t, f"times_s[{i}]") for i, t in enumerate(times_s)]
    g_vals = [_validate_finite_real(g, f"irradiance_w_m2[{i}]") for i, g in enumerate(irradiance_w_m2)]
    for i, g in enumerate(g_vals):
        if g < 0.0:
            raise ValueError(f"irradiance_w_m2[{i}] must be nonnegative, got {g}.")
    total_j_m2 = 0.0
    for i in range(len(t_vals) - 1):
        dt = t_vals[i + 1] - t_vals[i]
        if dt <= 0.0:
            raise ValueError("times_s must be strictly increasing.")
        total_j_m2 += 0.5 * (g_vals[i] + g_vals[i + 1]) * dt
    return total_j_m2


def idealized_solar_output_energy(
    irradiation_j_m2: float,
    area_m2: float,
    efficiency: float,
) -> float:
    """Compute idealized converted energy E_out = eta * A * H in joules."""
    h = _validate_finite_real(irradiation_j_m2, "irradiation_j_m2")
    a = _validate_finite_real(area_m2, "area_m2")
    eta = _validate_finite_real(efficiency, "efficiency")
    if h < 0.0:
        raise ValueError("irradiation_j_m2 must be nonnegative.")
    if a < 0.0:
        raise ValueError("area_m2 must be nonnegative.")
    if eta < 0.0 or eta > 1.0:
        raise ValueError("efficiency must lie in [0, 1].")
    return eta * a * h


def temperature_adjusted_pv_efficiency(
    eta_ref: float,
    beta_per_c: float,
    cell_temp_c: float,
    ref_temp_c: float = 25.0,
) -> float:
    """Compute linearized PV cell efficiency eta(T_c) = eta_ref * [1 - beta * (T_c - T_ref)].

    Represents an idealized linear temperature correlation (Skoplaki & Palyvos, 2009);
    valid only within operating temperatures where 0 <= eta(T_c) <= 1.
    """
    eta0 = _validate_finite_real(eta_ref, "eta_ref")
    beta = _validate_finite_real(beta_per_c, "beta_per_c")
    tc = _validate_finite_real(cell_temp_c, "cell_temp_c")
    tref = _validate_finite_real(ref_temp_c, "ref_temp_c")
    if eta0 < 0.0 or eta0 > 1.0:
        raise ValueError("eta_ref must lie in [0, 1].")
    if beta < 0.0:
        raise ValueError("beta_per_c must be nonnegative.")
    eta = eta0 * (1.0 - beta * (tc - tref))
    if eta < 0.0 or eta > 1.0:
        raise ValueError(
            f"Linearized model yielded out-of-range efficiency {eta}; temperature outside linear domain."
        )
    return eta


def capacity_factor(
    energy_generated_j: float,
    rated_power_w: float,
    period_s: float,
) -> float:
    """Compute descriptive dimensionless capacity factor CF = E_actual / (P_rated * dt)."""
    e = _validate_finite_real(energy_generated_j, "energy_generated_j")
    p = _validate_finite_real(rated_power_w, "rated_power_w")
    dt = _validate_finite_real(period_s, "period_s")
    if e < 0.0:
        raise ValueError("energy_generated_j must be nonnegative.")
    if p <= 0.0:
        raise ValueError("rated_power_w must be strictly positive.")
    if dt <= 0.0:
        raise ValueError("period_s must be strictly positive.")
    max_energy_j = p * dt
    if e > max_energy_j:
        raise ValueError("energy_generated_j cannot exceed rated_power_w * period_s.")
    return e / max_energy_j
