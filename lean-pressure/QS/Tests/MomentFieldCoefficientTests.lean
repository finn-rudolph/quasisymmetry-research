module

import QS.Lib.MomentFieldCoefficientConst
import QS.Proofs.MomentFieldChain

/-!
# Tests of the coefficient equations (lane M219)

The hypotheses of `MomentFieldCoefficient*` are met in `ℂ⸨X⸩` with the ordinary derivative
(`laurent_isComplexConstants`), the coordinate `r = X` and the constants `k = ℝ(i)`; algebraicity
is taken in the library's form `ℝ(i, r)` and converted by `isAlgebraic_adjoin_I`.
-/

namespace QS.MomentFieldCoefficientTests

open QS.MomentField QS.PeriodicMoment QS.TaylorField
open scoped LaurentSeries

/-- The coordinate `X` of `ℂ⸨X⸩` has derivative `1`. -/
theorem laurent_deriv_X :
    LaurentSeries.derivative ℂ (V := ℂ)
      (HahnSeries.ofPowerSeries ℤ ℂ PowerSeries.X : ℂ⸨X⸩) = 1 := by
  rw [derivative_ofPowerSeries, PowerSeries.derivative_X, map_one]

/-- (ii) in `ℂ⸨X⸩`: an algebraic function `f` of `X` with `X f' = c` constant has `c = 0`. -/
example {f c : ℂ⸨X⸩}
    (hf : IsAlgebraic (IntermediateField.adjoin ℝ
      ({HahnSeries.C Complex.I, HahnSeries.ofPowerSeries ℤ ℂ PowerSeries.X} : Set ℂ⸨X⸩)) f)
    (hc : LaurentSeries.derivative ℂ (V := ℂ) c = 0)
    (h : HahnSeries.ofPowerSeries ℤ ℂ PowerSeries.X * LaurentSeries.derivative ℂ (V := ℂ) f = c) :
    c = 0 := by
  have hD := laurent_isComplexConstants.deriv
  rw [← h] at hc ⊢
  exact hD.mul_deriv_eq_zero_of_isAlgebraic
    (hK := charZero_of_injective_algebraMap (algebraMap ℂ (LaurentSeries ℂ)).injective)
    (hD.forall_mem_adjoin_I laurent_isComplexConstants.deriv_I) laurent_deriv_X
    (isAlgebraic_adjoin_I hf) hc

/-- (iii) in `ℂ⸨X⸩`: the only algebraic solution of `(X B + X² B')' - B/2 = 0` is `0`. -/
example {B : ℂ⸨X⸩}
    (hB : IsAlgebraic (IntermediateField.adjoin ℝ
      ({HahnSeries.C Complex.I, HahnSeries.ofPowerSeries ℤ ℂ PowerSeries.X} : Set ℂ⸨X⸩)) B)
    (h : LaurentSeries.derivative ℂ (V := ℂ)
        (HahnSeries.ofPowerSeries ℤ ℂ PowerSeries.X * B +
          HahnSeries.ofPowerSeries ℤ ℂ PowerSeries.X ^ 2 * LaurentSeries.derivative ℂ (V := ℂ) B)
        - B / 2 = 0) :
    B = 0 := by
  have hD := laurent_isComplexConstants.deriv
  exact hD.eq_zero_of_euler
    (hK := charZero_of_injective_algebraMap (algebraMap ℂ (LaurentSeries ℂ)).injective)
    (hD.forall_mem_adjoin_I laurent_isComplexConstants.deriv_I)
    laurent_deriv_X (isAlgebraic_adjoin_I hB) h

/-- Control: the affine functions `s + t X` are the `c = 0` branch of (i) (`r G G'' = 0`). -/
example (s t : ℂ) :
    HahnSeries.ofPowerSeries ℤ ℂ PowerSeries.X *
        (HahnSeries.C s + HahnSeries.C t * HahnSeries.ofPowerSeries ℤ ℂ PowerSeries.X : ℂ⸨X⸩) *
        LaurentSeries.derivative ℂ (V := ℂ) (LaurentSeries.derivative ℂ (V := ℂ)
          (HahnSeries.C s + HahnSeries.C t * HahnSeries.ofPowerSeries ℤ ℂ PowerSeries.X)) = 0 := by
  have hD := laurent_isComplexConstants.deriv
  have h1 : LaurentSeries.derivative ℂ (V := ℂ)
      (HahnSeries.C s + HahnSeries.C t * HahnSeries.ofPowerSeries ℤ ℂ PowerSeries.X : ℂ⸨X⸩) =
      HahnSeries.C t := by
    rw [hD.add, hD.mul, derivative_C, derivative_C, laurent_deriv_X, zero_mul, zero_add, mul_one,
      zero_add]
  rw [h1, derivative_C, mul_zero]

end QS.MomentFieldCoefficientTests
