module

public import QS.Lib.AngularEightInput
public import QS.Lib.AngularEightMinors
public import QS.Data.AngularEightMinors
import Mathlib.Algebra.BigOperators.Fin

/-!
# The eight-row determinant at one jet, direct route (M197)

The kernel checks the memo table of trailing minors (`tableOkH`, `decide +kernel`, no compiler); the
general soundness `det_eq_of_tableOkH` turns it into `Matrix.det` of the actual `rowMatrix` over `ℚ[D]`.
The plain Laplace check `detI 8` of the same matrix was killed at the 4 GB cap (M197 result).
-/

public section

namespace QS.AngularEight

open Polynomial

/-- **The kernel check:** every one of the 255 trailing minors, ending with the full determinant `detNum`
(sub-minors read at the untrusted hinted positions `minorHints`). -/
theorem tableOk_rows : tableOkH numFun 8 minorTable minorHints detNum = true := by decide +kernel

/-- The determinant of the integer rows `d_i C_i`. -/
theorem det_numMatrix :
    (Matrix.of fun i j : Fin 8 => evalI (X : ℚ[X]) (numEntry i j)).det = evalI (X : ℚ[X]) detNum :=
  det_eq_of_tableOkH _ numFun minorTable minorHints detNum tableOk_rows

/-- **The direct route:** the angular polynomial `𝒟(D)` of X155 (16) at the jet. -/
theorem det_rowMatrix :
    rowMatrix.det = C (∏ i : Fin 8, (den i : ℚ)⁻¹) * evalI (X : ℚ[X]) detNum := by
  have h : rowMatrix = Matrix.of fun i j => (fun i => C ((den i : ℚ)⁻¹)) i *
      (Matrix.of fun i j : Fin 8 => evalI (X : ℚ[X]) (numEntry i j)) i j := rfl
  rw [h, Matrix.det_mul_column, det_numMatrix, map_prod]

end QS.AngularEight
