"""Educational computational examples for Energy Storage.

Concept ID: energy.fundamentals.energy-storage
Version: 0.1.0
Scope: Abstract bounded discrete-time energy-accounting storage model, duration,
       round-trip efficiency, state of charge, and gravitational potential reference.
       Not a battery management system (BMS), charging protocol, or hardware guide.
"""

from __future__ import annotations

import math
from typing import Dict, List, Sequence

STANDARD_GRAVITY_M_S2: float = 9.80665

# Explicitly labeled synthetic abstract storage dispatch commands (joules per step):
# positive = requested charging input energy; negative = requested discharged output energy.
SYNTHETIC_STORAGE_COMMANDS_J: tuple[float, ...] = (500.0, 0.0, -300.0, 400.0, -400.0)


def _validate_finite_real(value: float, name: str) -> float:
    """Validate that value is a finite real number (excluding booleans)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number, got {type(value).__name__}.")
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite, got {value!r}.")
    return result


def storage_duration_s(energy_capacity_j: float, rated_power_w: float) -> float:
    """Compute nominal discharge duration t_dur = E_cap / P_rated in seconds."""
    e_cap = _validate_finite_real(energy_capacity_j, "energy_capacity_j")
    p_rat = _validate_finite_real(rated_power_w, "rated_power_w")
    if e_cap < 0.0:
        raise ValueError("energy_capacity_j must be nonnegative.")
    if p_rat <= 0.0:
        raise ValueError("rated_power_w must be strictly positive.")
    return e_cap / p_rat


def round_trip_efficiency(
    charge_efficiency: float,
    discharge_efficiency: float,
) -> float:
    """Compute ideal zero-standby round-trip efficiency eta_RT = eta_chg * eta_dis."""
    eta_c = _validate_finite_real(charge_efficiency, "charge_efficiency")
    eta_d = _validate_finite_real(discharge_efficiency, "discharge_efficiency")
    if eta_c <= 0.0 or eta_c > 1.0:
        raise ValueError("charge_efficiency must lie in (0, 1].")
    if eta_d <= 0.0 or eta_d > 1.0:
        raise ValueError("discharge_efficiency must lie in (0, 1].")
    return eta_c * eta_d


def state_of_charge(stored_energy_j: float, energy_capacity_j: float) -> float:
    """Compute dimensionless abstract storage state SoC = E_stored / E_cap in [0, 1]."""
    e_sto = _validate_finite_real(stored_energy_j, "stored_energy_j")
    e_cap = _validate_finite_real(energy_capacity_j, "energy_capacity_j")
    if e_cap <= 0.0:
        raise ValueError("energy_capacity_j must be strictly positive.")
    if e_sto < 0.0 or e_sto > e_cap:
        raise ValueError("stored_energy_j must lie within [0, energy_capacity_j].")
    return e_sto / e_cap


def gravitational_potential_storage(
    mass_kg: float,
    head_m: float,
    gravity_m_s2: float = STANDARD_GRAVITY_M_S2,
) -> float:
    """Compute idealized stored gravitational potential energy E = m * g * h in joules."""
    m = _validate_finite_real(mass_kg, "mass_kg")
    h = _validate_finite_real(head_m, "head_m")
    g = _validate_finite_real(gravity_m_s2, "gravity_m_s2")
    if m < 0.0:
        raise ValueError("mass_kg must be nonnegative.")
    if h < 0.0:
        raise ValueError("head_m must be nonnegative.")
    if g <= 0.0:
        raise ValueError("gravity_m_s2 must be strictly positive.")
    return m * g * h


def simulate_abstract_storage(
    initial_energy_j: float,
    capacity_j: float,
    charge_efficiency: float,
    discharge_efficiency: float,
    self_discharge_rate: float,
    step_commands_j: Sequence[float],
) -> Dict[str, object]:
    """Run a bounded discrete-time abstract energy-storage accounting model.

    At each step t:
1. Self-discharge loss = delta * E_t; remaining energy before transfer = (1 - delta) * E_t.
2. If command > 0 (charge request E_chg_req): accepted grid input is capped so
         stored energy does not exceed capacity_j:
           E_chg = min(E_chg_req, (capacity_j - E_after_self) / eta_chg)
           E_loss_chg = (1 - eta_chg) * E_chg
           E_{t+1} = E_after_self + eta_chg * E_chg
3. If command < 0 (discharge request E_dis_req = -command): delivered output is capped
         by available stored energy:
           E_dis = min(E_dis_req, eta_dis * E_after_self)
           E_drawn = E_dis / eta_dis
           E_loss_dis = E_drawn - E_dis
           E_{t+1} = E_after_self - E_drawn
4. Conservation identity verified across all steps:
           E_initial + total_charge_in == E_final + total_discharge_out + total_losses.
    """
    e_init = _validate_finite_real(initial_energy_j, "initial_energy_j")
    cap = _validate_finite_real(capacity_j, "capacity_j")
    eta_c = _validate_finite_real(charge_efficiency, "charge_efficiency")
    eta_d = _validate_finite_real(discharge_efficiency, "discharge_efficiency")
    delta = _validate_finite_real(self_discharge_rate, "self_discharge_rate")

    if cap <= 0.0:
        raise ValueError("capacity_j must be strictly positive.")
    if e_init < 0.0 or e_init > cap:
        raise ValueError("initial_energy_j must lie within [0, capacity_j].")
    if eta_c <= 0.0 or eta_c > 1.0:
        raise ValueError("charge_efficiency must lie in (0, 1].")
    if eta_d <= 0.0 or eta_d > 1.0:
        raise ValueError("discharge_efficiency must lie in (0, 1].")
    if delta < 0.0 or delta >= 1.0:
        raise ValueError("self_discharge_rate must lie in [0, 1).")

    commands = [_validate_finite_real(c, f"step_commands_j[{i}]") for i, c in enumerate(step_commands_j)]

    state_j = e_init
    state_history_j: List[float] = [state_j]
    total_charge_in_j = 0.0
    total_discharge_out_j = 0.0
    total_self_discharge_loss_j = 0.0
    total_charge_loss_j = 0.0
    total_discharge_loss_j = 0.0
    total_curtailed_charge_j = 0.0
    total_unserved_discharge_j = 0.0

    for cmd in commands:
        loss_self = delta * state_j
        e_after_self = state_j - loss_self
        total_self_discharge_loss_j += loss_self

        if cmd > 0.0:
            headroom = cap - e_after_self
            max_grid_in = headroom / eta_c
            actual_in = min(cmd, max_grid_in)
            curtailed = cmd - actual_in
            stored_add = eta_c * actual_in
            loss_chg = actual_in - stored_add
            state_j = e_after_self + stored_add
            total_charge_in_j += actual_in
            total_charge_loss_j += loss_chg
            total_curtailed_charge_j += curtailed
        elif cmd < 0.0:
            req_out = -cmd
            max_out = eta_d * e_after_self
            actual_out = min(req_out, max_out)
            unserved = req_out - actual_out
            drawn = actual_out / eta_d
            loss_dis = drawn - actual_out
            state_j = e_after_self - drawn
            total_discharge_out_j += actual_out
            total_discharge_loss_j += loss_dis
            total_unserved_discharge_j += unserved
        else:
            state_j = e_after_self

        # Numerical guard against tiny floating-point overshoot beyond [0, cap].
        if state_j < 0.0 and abs(state_j) <= 1e-12 * cap:
            state_j = 0.0
        elif state_j > cap and abs(state_j - cap) <= 1e-12 * cap:
            state_j = cap

        state_history_j.append(state_j)

    total_losses_j = (
        total_self_discharge_loss_j + total_charge_loss_j + total_discharge_loss_j
    )
    residual_j = (e_init + total_charge_in_j) - (
        state_j + total_discharge_out_j + total_losses_j
    )

    return {
        "final_energy_j": state_j,
        "final_soc": state_j / cap,
        "state_history_j": state_history_j,
        "total_charge_in_j": total_charge_in_j,
        "total_discharge_out_j": total_discharge_out_j,
        "total_self_discharge_loss_j": total_self_discharge_loss_j,
        "total_charge_loss_j": total_charge_loss_j,
        "total_discharge_loss_j": total_discharge_loss_j,
        "total_losses_j": total_losses_j,
        "total_curtailed_charge_j": total_curtailed_charge_j,
        "total_unserved_discharge_j": total_unserved_discharge_j,
        "conservation_residual_j": residual_j,
    }
