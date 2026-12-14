STATUS 05:36 | now: running check.sh on 2c85760 | since last: Model instance proved (no sorry) on smooth J, rows applied pointwise and as vanishing, remaining obligation stated as Prop, dictionary checked exactly (dict_check PASS) | next: check.sh, result.md; then reviewable extras

## State (for a fresh agent)
Modules (all in `lean-pressure/`, built, no `sorry` except `PressureRowModelPhysical` via frozen `PressureRows.proof`):
- `QS/Lib/PressureRowModelRing.lean`: `smooth J : Subalgebra ℝ (↥J → ℝ)` (extension by zero is C^∞ on J),
  `D hJ : Derivation ℝ`, `δ hJ : IntDerivation (smooth J)` (= `Derivation ℤ`, elaborated via `[CommRing A]`
  so it matches `Model`'s instances), `ev l`, `lift J f`, `ev_δ_of`, `ev_δ_iterate`, `δ_lift`.
- `QS/Lib/PressureRowModelVars.lean`: `vars d i` (39 pilot variables), smoothness under `RegularOn`,
  pointwise rates (`deriv_vars_*`), `ratesOn_of_riccatiOn`.
- `QS/Lib/PressureRowModel.lean`: `point d J`, `model_of_ratesOn`, `model_of_riccatiOn`, `model_of_P4`,
  `model_of_hasPressureRows`, `inputValue`, `ev_eval_point`, `rates_at`, `consts_at`, `guards_at`,
  `contDiffOn_inputValue`, `deriv_inputValue_of_check`.
- `QS/Lib/PressureRowModelRows.lean`: `row_C_at/M/N`, `C/M/N_of_inputs`, `reduced_of_inputs`,
  `PilotRegime`, `InputsIdentifiedOn`, `InputIdentification`, `reduced_of_P5`, `physical_reduced`.
- `QS/Lib/PressureRowModelPhysical.lean`: `exists_physical_model` (uses `QS.PressureRows.proof`).
- `QS/Tests/PressureRowModelControls.lean`: witness data of 19 (cos/sin pairs) give a Model; δ is d/dl.
- `swarm/M201/dict_check.py` (+ `.txt`): jets at `vars` = 3Q2, 24C32, 12Q3, 360C43 of X175's
  transliteration of the frozen recursion (plateau, 7 draws); 4 controls disagree.

Decisions: ring of functions on the subtype J (not germs, not power series): evaluation at every point of J
is a ring map, `deriv` commutes with it on open J; no fraction field. RatesOn clause 1 is automatic from
the definition of pD when k ≠ 0.
