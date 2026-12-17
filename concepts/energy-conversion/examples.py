"""Educational computational examples for Energy Conversion.

Concept ID: energy.fundamentals.energy-conversion
Version: 0.1.0
Scope: Foundational energy science and idealized energy-accounting models only.
       Not for electrical installation, live equipment operation, or engineering sizing.
"""

from __future__ import annotations

import math
from typing import Dict

# Exact SI and accepted energy conversion factors to joules (J).
# Source basis: BIPM SI Brochure (9th ed., V4.01, 2026) and NIST SP 811 (2008, App. B.8).
ENERGY_TO_JOULES: Dict[str, float] = {
    "J": 1.0,
    "kJ": 1_000.0,
    "MJ": 1_000_000.0,
    "GJ": 1_000_000_000.0,
    "Wh": 3_600.0,
    "kWh": 3_600_000.0,
    "MWh": 3_600_000_000.0,
}

# Conventional standard acceleration of gravity (m/s^2), 3rd CGPM (1901).
STANDARD_GRAVITY_M_S2: float = 9.80665

# Explicitly labeled synthetic classroom dataset (not real-world equipment data).
SYNTHETIC_CONVERSION_CASE: Dict[str, float] = {
    "energy_in_j": 5_000.0,
    "useful_output_j": 1_750.0,
    "power_w": 1_500.0,
    "duration_s": 7_200.0,
}


def _validate_finite_real(value: float, name: str) -> float:
    """Validate that value is a finite real number (excluding booleans)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number, got {type(value).__name__}.")
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite, got {value!r}.")
    return result


def convert_energy(value: float, from_unit: str, to_unit: str) -> float:
    """Convert an energy quantity between supported SI and watt-hour units.

    Units supported: J, kJ, MJ, GJ, Wh, kWh, MWh.
    Exact identity: 1 kWh = 3.6e6 J.
    """
    val = _validate_finite_real(value, "value")
    if from_unit not in ENERGY_TO_JOULES:
        raise ValueError(f"Unsupported from_unit: {from_unit!r}.")
    if to_unit not in ENERGY_TO_JOULES:
        raise ValueError(f"Unsupported to_unit: {to_unit!r}.")
    joules = val * ENERGY_TO_JOULES[from_unit]
    return joules / ENERGY_TO_JOULES[to_unit]


def energy_from_power(power_w: float, duration_s: float) -> float:
    """Compute transferred energy E = P * dt in joules for constant or average power."""
    p = _validate_finite_real(power_w, "power_w")
    dt = _validate_finite_real(duration_s, "duration_s")
    if p < 0.0:
        raise ValueError("power_w must be nonnegative.")
    if dt < 0.0:
        raise ValueError("duration_s must be nonnegative.")
    return p * dt


def average_power(energy_j: float, duration_s: float) -> float:
    """Compute average power P_avg = E / dt in watts."""
    e = _validate_finite_real(energy_j, "energy_j")
    dt = _validate_finite_real(duration_s, "duration_s")
    if e < 0.0:
        raise ValueError("energy_j must be nonnegative.")
    if dt <= 0.0:
        raise ValueError("duration_s must be strictly positive.")
    return e / dt


def kinetic_energy(mass_kg: float, speed_m_s: float) -> float:
    """Compute classical translational kinetic energy E_k = 0.5 * m * v^2 in joules."""
    m = _validate_finite_real(mass_kg, "mass_kg")
    v = _validate_finite_real(speed_m_s, "speed_m_s")
    if m < 0.0:
        raise ValueError("mass_kg must be nonnegative.")
    if v < 0.0:
        raise ValueError("speed_m_s must be nonnegative.")
    return 0.5 * m * (v ** 2)


def gravitational_potential_energy(
    mass_kg: float,
    height_m: float,
    gravity_m_s2: float = STANDARD_GRAVITY_M_S2,
) -> float:
    """Compute near-surface gravitational potential energy E_p = m * g * h in joules."""
    m = _validate_finite_real(mass_kg, "mass_kg")
    h = _validate_finite_real(height_m, "height_m")
    g = _validate_finite_real(gravity_m_s2, "gravity_m_s2")
    if m < 0.0:
        raise ValueError("mass_kg must be nonnegative.")
    if g <= 0.0:
        raise ValueError("gravity_m_s2 must be strictly positive.")
    return m * g * h


def steady_energy_balance(energy_in_j: float, useful_output_j: float) -> Dict[str, float]:
    """Compute steady-state energy balance E_in = E_useful + E_loss (Delta E_sys = 0).

    Verifies conservation of energy for a passive converter with no internal storage change.
    """
    e_in = _validate_finite_real(energy_in_j, "energy_in_j")
    e_use = _validate_finite_real(useful_output_j, "useful_output_j")
    if e_in < 0.0:
        raise ValueError("energy_in_j must be nonnegative.")
    if e_use < 0.0:
        raise ValueError("useful_output_j must be nonnegative.")
    if e_use > e_in:
        raise ValueError("useful_output_j cannot exceed energy_in_j in a passive steady-state system.")
    e_loss = e_in - e_use
    residual = e_in - (e_use + e_loss)
    return {
        "energy_in_j": e_in,
        "useful_output_j": e_use,
        "dissipated_loss_j": e_loss,
        "conservation_residual_j": residual,
    }


def closed_system_internal_energy_change(
    heat_in_j: float,
    work_by_system_j: float,
) -> float:
    """Compute closed-system First Law change Delta U = Q - W in joules.

    Sign convention: Q > 0 is heat transferred into the system;
    W > 0 is work performed by the system on its surroundings.
    """
    q = _validate_finite_real(heat_in_j, "heat_in_j")
    w = _validate_finite_real(work_by_system_j, "work_by_system_j")
    return q - w
