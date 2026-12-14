STATUS 05:40 | now: interface check against 03/04 inputs, then result.md | since last: QS.RegularAngularAction.proof proved (axioms: propext, Classical.choice, Quot.sound), check.sh PASS at 603ba53 | next: interface test, comparator, result.md

## State for a fresh agent

`QS.RegularAngularAction.proof` (companion 02) is proved with no `sorry` (check.sh status table: `proved`).
Proof file `lean-pressure/QS/Proofs/RegularAngularAction.lean` applies
`QS.RegularAction.regularAngularAction_of_atlas` to `QS.JointBoozerAtlas.proof` (01, itself proved).

Modules (all `lean-pressure/QS/Proofs/`, namespace `QS.RegularAction`):
- `RegularActionReverse`: `IsRegularAngularAction.reverse` (the reversal clause, formal).
- `RegularActionSign`: `exists_smooth_sign` (global sign; continuous square root of `(A₀ + i a₀)²` on the
  simply connected interval, Mathlib `Complex.exists_continuousOn_pow_eq`).
- `RegularActionLeaf`: `Setting` (chosen primitive rep per leaf, sign, base angles, smooth signed
  profiles), `act`, `gen`, `profA`, `profa`; group law, freeness, orbit and orientation clauses.
- `RegularActionSmooth`: `Setting.act_smooth` via M196's `contDiffOn_orbit` on local families of 01.
- `RegularActionAlgebra`: `triple_map` (det via triple product), Binet–Cauchy, `cross_frameField_frameField`.
- `RegularActionCalc`: `field_act`, `det_act`, `fderiv_gen_eq_zero`, `lieBracket_eq_zero`,
  `inner_gradient_curl`, `divergence_eq_zero`.
- `RegularActionMain`: `exists_antideriv`, `val_change`, `exists_action`, `regularAngularAction_of_atlas`.
