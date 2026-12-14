module

import QS.Proofs.TaylorFieldMixedArc
import QS.Proofs.PeriodicMomentMixedArc
import Mathlib.Analysis.SpecialFunctions.ExpDeriv

/-!
# Tests of the Taylor field library (M207)

* The formal route proves M204's open step `PeriodicMoment.mixed_arc_S_const` with its exact
  statement (`mixed_arc_S_const_of_formal`).
* Small controls of the Taylor map on explicit functions.
-/

namespace QS.TaylorFieldTests

open PowerSeries QS.TaylorField
open scoped ContDiff

/-- `mixed_arc_S_const_of_formal` has the type of M204's `mixed_arc_S_const`. -/
example : type_of% @PeriodicMoment.mixed_arc_S_const :=
  @PeriodicMoment.mixed_arc_S_const_of_formal

/-- The Taylor series of `s ↦ s` at `s₀` is `C s₀ + X`. -/
example (s₀ : ℝ) : taylorSeries (fun s : ℝ => s) s₀ = C s₀ + X := by
  ext n
  rw [coeff_taylorSeries, iteratedDeriv_fun_id]
  rcases n with _ | _ | n <;> simp [coeff_X]

/-- A formal identity read at the center: `exp' = exp`. -/
example (s₀ : ℝ) :
    d⁄dX (taylorSeries Real.exp s₀) = taylorSeries Real.exp s₀ := by
  rw [← taylorSeries_deriv, Real.deriv_exp]

end QS.TaylorFieldTests
