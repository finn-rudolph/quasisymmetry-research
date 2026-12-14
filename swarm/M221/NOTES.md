STATUS 12:25 | now: full check.sh run | since last: exists_power_rule PROVED (axioms propext, Classical.choice, Quot.sound), no GAP | next: check.sh, review of hypotheses, result.md

## State for a fresh agent

`QS.MomentField.exists_power_rule` (lean-pressure/QS/Lib/MomentFieldLocal.lean) is proved through
`exists_power_rule_data` (QS/Lib/MomentFieldPowerPlace.lean). New helper modules:

- `MomentFieldPowerCore`: order calculus. `powerRule_of_uniformizer` (reduction: orders in σℤ and
  ord(Dg) ≥ ord(Dτ) for units g ⇒ power rule with u = Dτ/(στ), θ = σ - ord Dτ);
  `ordGe_deriv_of_relation` (continuity of D at the place from a separable relation over a field
  with the power rule plus approximations, no completion); `exists_trunc`.
- `MomentFieldPowerRational`: ℝ(i, τ) = ℂ(τ) at τ = 0: `exists_zpow_mul_unit`,
  `powerRule_of_structure`, `mem_adjoin_pair_iff`.
- `MomentFieldPowerField`: exchange (`isAlgebraic_exchange`, Mathlib's algebraic matroid),
  `isAlgClosed_adjoin_I`, `IsOrder.exists_tie`, `exists_minpoly_natDegree_le`.
- `MomentFieldPowerPlace`: `exists_uniformizer` (discreteness), `exists_residue` (residue field ℂ),
  `exists_relation`, `deriv_ne_zero_of_isAlgebraic`, `exists_power_rule_data`.
