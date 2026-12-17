"""Educational computational examples for Wind Energy.

Concept ID: energy.fundamentals.wind-energy
Version: 0.1.0
Scope: Idealized wind kinetic energy flux, cubic velocity scaling, Betz-Joukowsky actuator-disk
       limit, time-averaging nonlinearity (Jensen's inequality), and introductory Weibull PDF.
       Not for turbine blade design, mechanical sizing, siting, or operational control.
"""

from __future__ import annotations

import math
from typing import Dict, Sequence

# Exact idealized bare actuator-disk upper limit: 16 / 27 (Betz-Joukowsky limit).
BETZ_LIMIT: float = 16.0 / 27.0

# Reference dry-air density at sea level and 15 degC (ISA): 1.225 kg/m^3.
STANDARD_AIR_DENSITY_KG_M3: float = 1.225

# Explicitly labeled synthetic classroom wind-speed observations (m/s).
SYNTHETIC_WIND_SPEEDS_M_S: tuple[float, ...] = (3.0, 6.0, 9.0)


def _validate_finite_real(value: float, name: str) -> float:
    """Validate that value is a finite real number (excluding booleans)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number, got {type(value).__name__}.")
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite, got {value!r}.")
    return result


def wind_power_density(air_density_kg_m3: float, wind_speed_m_s: float) -> float:
    """Compute idealized wind kinetic energy flux (P/A) = 0.5 * rho * v^3 in W/m^2."""
    rho = _validate_finite_real(air_density_kg_m3, "air_density_kg_m3")
    v = _validate_finite_real(wind_speed_m_s, "wind_speed_m_s")
    if rho <= 0.0:
        raise ValueError("air_density_kg_m3 must be strictly positive.")
    if v < 0.0:
        raise ValueError("wind_speed_m_s must be nonnegative.")
    return 0.5 * rho * (v ** 3)


def available_wind_power(
    air_density_kg_m3: float,
    swept_area_m2: float,
    wind_speed_m_s: float,
) -> float:
    """Compute idealized kinetic energy flow rate P = 0.5 * rho * A * v^3 in watts."""
    area = _validate_finite_real(swept_area_m2, "swept_area_m2")
    if area < 0.0:
        raise ValueError("swept_area_m2 must be nonnegative.")
    return wind_power_density(air_density_kg_m3, wind_speed_m_s) * area


def normalized_cubic_power_ratio(speed_a_m_s: float, speed_b_m_s: float) -> float:
    """Compute dimensionless idealized power ratio P_b / P_a = (v_b / v_a)^3 (constant rho, A)."""
    va = _validate_finite_real(speed_a_m_s, "speed_a_m_s")
    vb = _validate_finite_real(speed_b_m_s, "speed_b_m_s")
    if va <= 0.0:
        raise ValueError("speed_a_m_s must be strictly positive.")
    if vb < 0.0:
        raise ValueError("speed_b_m_s must be nonnegative.")
    return (vb / va) ** 3


def actuator_disk_power_coefficient(axial_induction: float) -> float:
    """Compute 1D ideal actuator-disk power coefficient C_P(a) = 4 * a * (1 - a)^2.

    Valid in classical momentum theory for axial induction factor a in [0, 0.5];
    achieves Betz-Joukowsky maximum C_P = 16/27 at a = 1/3.
    """
    a = _validate_finite_real(axial_induction, "axial_induction")
    if a < 0.0 or a > 0.5:
        raise ValueError("axial_induction must lie in [0, 0.5] under 1D momentum theory.")
    return 4.0 * a * ((1.0 - a) ** 2)


def idealized_extracted_wind_power(
    air_density_kg_m3: float,
    swept_area_m2: float,
    wind_speed_m_s: float,
    power_coefficient: float,
) -> float:
    """Compute idealized extracted mechanical power P_ext = C_P * 0.5 * rho * A * v^3 in watts.

    Enforces 0 <= C_P <= 16/27 for a bare actuator-disk wind energy converter.
    """
    cp = _validate_finite_real(power_coefficient, "power_coefficient")
    if cp < 0.0 or cp > BETZ_LIMIT + 1e-15:
        raise ValueError("power_coefficient must lie within [0, 16/27] for an ideal bare actuator disk.")
    return min(cp, BETZ_LIMIT) * available_wind_power(air_density_kg_m3, swept_area_m2, wind_speed_m_s)


def compare_mean_cube_vs_cube_mean(wind_speeds_m_s: Sequence[float]) -> Dict[str, float]:
    """Compare mean(v^3) against (mean(v))^3 to quantify cubic averaging bias.

    Returns mean speed, (mean v)^3, mean(v^3), and the Energy Pattern Factor K_e = mean(v^3) / (mean v)^3.
    By Jensen's inequality for convex g(v) = v^3 on v >= 0, mean(v^3) >= (mean v)^3.
    """
    if len(wind_speeds_m_s) == 0:
        raise ValueError("wind_speeds_m_s must not be empty.")
    speeds = [_validate_finite_real(v, f"wind_speeds_m_s[{i}]") for i, v in enumerate(wind_speeds_m_s)]
    for i, v in enumerate(speeds):
        if v < 0.0:
            raise ValueError(f"wind_speeds_m_s[{i}] must be nonnegative, got {v}.")
    n = float(len(speeds))
    mean_v = sum(speeds) / n
    cube_of_mean = mean_v ** 3
    mean_of_cubes = sum(v ** 3 for v in speeds) / n
    if cube_of_mean == 0.0:
        epf = 1.0
    else:
        epf = mean_of_cubes / cube_of_mean
    return {
        "mean_speed_m_s": mean_v,
        "cube_of_mean_m3_s3": cube_of_mean,
        "mean_of_cubes_m3_s3": mean_of_cubes,
        "energy_pattern_factor": epf,
    }


def weibull_pdf(wind_speed_m_s: float, shape_k: float, scale_c_m_s: float) -> float:
    """Evaluate introductory two-parameter Weibull wind-speed probability density f(v) [s/m]."""
    v = _validate_finite_real(wind_speed_m_s, "wind_speed_m_s")
    k = _validate_finite_real(shape_k, "shape_k")
    c = _validate_finite_real(scale_c_m_s, "scale_c_m_s")
    if v < 0.0:
        raise ValueError("wind_speed_m_s must be nonnegative.")
    if k <= 0.0:
        raise ValueError("shape_k must be strictly positive.")
    if c <= 0.0:
        raise ValueError("scale_c_m_s must be strictly positive.")
    if v == 0.0:
        if k > 1.0:
            return 0.0
        if k == 1.0:
            return 1.0 / c
        raise ValueError("Weibull PDF diverges at v = 0 when shape_k < 1.")
    ratio = v / c
    return (k / c) * (ratio ** (k - 1.0)) * math.exp(-(ratio ** k))
