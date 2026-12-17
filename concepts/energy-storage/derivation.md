# Derivations: Energy Storage

- **Concept ID:** `energy.fundamentals.energy-storage`
- **Version:** `0.1.0`

## Derivation 1: Round-Trip Efficiency and Storage Duration

- **Starting Physical Principle:** Energy conservation across sequential charging and discharging conversion stages (`luo2015storage`, `irena2017storage`).
- **Variables and Units:** Grid charging input $E_{\text{chg}}$ [J], stored increment $\Delta E_{\text{sto}}$ [J], delivered discharging output $E_{\text{dis}}$ [J], efficiencies $\eta_{\text{chg}}, \eta_{\text{dis}} \in (0, 1]$ [1], energy capacity $E_{\text{cap}}$ [J], rated power $P_{\text{rated}}$ [W].
- **System Boundary:** Complete storage unit including input and output conversion interfaces.
- **Assumptions:** Zero standby self-discharge ($\delta = 0$) over a single charge-then-discharge cycle returning to initial state $E_0$.

**Step-by-Step Derivation:**
1. Charging transfers $\Delta E_{\text{sto}} = \eta_{\text{chg}} E_{\text{chg}}$ into internal storage.
2. Discharging that exact stored increment delivers $E_{\text{dis}} = \eta_{\text{dis}} \Delta E_{\text{sto}} = \eta_{\text{dis}} \eta_{\text{chg}} E_{\text{chg}}$.
3. Therefore zero-standby round-trip efficiency is:
   $$\eta_{\text{RT}} \equiv \frac{E_{\text{dis}}}{E_{\text{chg}}} = \eta_{\text{chg}}\eta_{\text{dis}}$$
4. From $E = P\Delta t$ at constant rated discharge power $P_{\text{rated}} > 0$, nominal discharge duration is:
   $$t_{\text{dur}} = \frac{E_{\text{cap}}}{P_{\text{rated}}}$$

- **Dimensional Consistency:** $[\eta_{\text{RT}}] = 1$; $[t_{\text{dur}}] = [\text{J}]/[\text{W}] = \text{s}$.
- **Limitations:** Real cycles with nonzero idle dwell time suffer additional self-discharge losses, lowering effective cycle efficiency below $\eta_{\text{chg}}\eta_{\text{dis}}$.
- **References:** `luo2015storage`, `irena2017storage`, `denholm2021nrelstorage`.

## Derivation 2: Discrete-Time Bounded Storage Conservation Balance

- **Starting Physical Principle:** First Law of Thermodynamics applied to a time-varying control volume with internal stored energy $E_t \in [0, E_{\text{cap}}]$ (`moebs2016up1`, `jaffe2018physics`).
- **Variables and Units:** State $E_t$ [J], self-discharge fraction $\delta \in [0, 1)$ [1], accepted charge input $E_{\text{chg},t} \ge 0$ [J], delivered discharge output $E_{\text{dis},t} \ge 0$ [J], step losses $L_{\text{self},t}, L_{\text{chg},t}, L_{\text{dis},t}$ [J].
- **System Boundary:** Storage reservoir plus charging/discharging conversion interface over steps $t = 0, \dots, T-1$.
- **Assumptions:** Standby loss precedes transfer in each step; no simultaneous charge and discharge within a step.

**Step-by-Step Derivation:**
1. Self-discharge loss at step $t$: $L_{\text{self},t} = \delta E_t$, leaving $E_t' = E_t - L_{\text{self},t} = (1-\delta)E_t$.
2. Charging transfer adds $\eta_{\text{chg}} E_{\text{chg},t}$ with conversion loss $L_{\text{chg},t} = (1-\eta_{\text{chg}})E_{\text{chg},t}$, so $\eta_{\text{chg}}E_{\text{chg},t} = E_{\text{chg},t} - L_{\text{chg},t}$.
3. Discharging transfer removes $E_{\text{drawn},t} = E_{\text{dis},t}/\eta_{\text{dis}}$ with conversion loss $L_{\text{dis},t} = E_{\text{drawn},t} - E_{\text{dis},t}$, so $E_{\text{drawn},t} = E_{\text{dis},t} + L_{\text{dis},t}$.
4. Substituting into the state update $E_{t+1} = E_t' + \eta_{\text{chg}}E_{\text{chg},t} - E_{\text{drawn},t}$:
   $$E_{t+1} - E_t = E_{\text{chg},t} - E_{\text{dis},t} - \left(L_{\text{self},t} + L_{\text{chg},t} + L_{\text{dis},t}\right)$$
5. Telescoping the sum from $t = 0$ to $T-1$ yields exact global energy conservation:
   $$E_0 + \sum_{t=0}^{T-1} E_{\text{chg},t} = E_T + \sum_{t=0}^{T-1} E_{\text{dis},t} + \sum_{t=0}^{T-1}\left(L_{\text{self},t} + L_{\text{chg},t} + L_{\text{dis},t}\right)$$
6. Capacity bounds $0 \le E_{t+1} \le E_{\text{cap}}$ require:
   $$E_{\text{chg},t} = \min\!\left(E_{\text{chg,req},t},\; \frac{E_{\text{cap}} - E_t'}{\eta_{\text{chg}}}\right), \qquad E_{\text{dis},t} = \min\!\left(E_{\text{dis,req},t},\; \eta_{\text{dis}} E_t'\right)$$

- **Dimensional Consistency:** Every term has unit J ($\text{M L}^2\text{T}^{-2}$).
- **Interpretation and Limitations:** Guarantees zero conservation error by construction; does not capture power-rate limits, voltage-current electrochemistry, or nonlinear degradation.
- **References:** `luo2015storage`, `chen2009storage`, `jaffe2018physics`.
