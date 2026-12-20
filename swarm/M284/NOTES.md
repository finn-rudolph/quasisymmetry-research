STATUS 08:25 | now: QS.InnerVariation.proof proved (std axioms), committing | since last: wrote and built QS/Proofs/InnerVariation.lean | next: result.md, final checks

## Route (for a fresh agent)

Target `QS.InnerVariation.proof` in `lean-pressure/QS/Proofs/InnerVariation.lean`.

1. Contradiction hypothesis + `IsFluxLabel.small` give isodynamic leaves `S_t` with `t < ε` for every `ε > 0`.
2. Cone two-ray lemma (`fderiv_eq_zero_of_frequently_leafwise`): `f` differentiable at `x ∈ Γ`, leafwise
   constant on leaves with arbitrarily small labels, then `fderiv f x = 0`. If `L = df_x ≠ 0`, take a unit
   `u` with `L u > 0`, the open cone `K = {h : ‖h‖ < δ, (a/2)‖h‖ < L h}` where `f(x+h) > f x > f(x-h)`;
   `Γᶜ` is dense (C¹ curve in ℝ³), so pick `z₊ ∈ x + K`, `z₋ ∈ x - K` off `Γ`; `shrinking` puts both outside
   `inside t` for small `t`; the segments from `x` meet `frontier (inside t) ⊆ S_t`. No constancy of `f` on Γ
   is needed (unlike `Axial.fderiv_eq_zero_of_leafwise`).
3. Apply to `p` (all leaves) and `strengthSq B` (isodynamic leaves): `dp = dF = 0` on Γ.
4. `Axial.gradient_strengthSq_eq` gives `DB(B) = 0` on Γ, so curvature `0` everywhere on Γ
   (`Axial.fieldCurvature_eq_zero_of_parallel`), against `Axial.exists_curved_on_axis`.

Departure: curvature route (already in Lean) instead of the planner's `γ'' = 0`.
Cache: `QS.Defs.QuasisymmetricFilling` and `QS.Statements.InnerVariation` were not built locally; built here.
