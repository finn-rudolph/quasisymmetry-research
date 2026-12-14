module

import QS.Lib.AngularEightTruncated

/-!
# M197: altered inputs to the truncated route must fail

The truncated route reads only the leading coefficients `coeff_{r_i + c_j} C_i[j]` and the entry lengths.
A change in a leading coefficient of the input (row 7, column `y`, coefficient `D^6`) is rejected by the
memo table of `L`. A wrong claimed `det L` is rejected, and so is a row weight lowered by one (row 7: `2 → 1`),
because every row of `L` has a nonzero entry (`det L ≠ 0`). A change below the leading coefficients
(the constant-term change of `AngularEightNegative`) does not reach this route, by design. The unaltered
checks are `QS.AngularEight.degOk_eq` and `QS.AngularEight.tableOk_lead`.
-/

open QS.AngularEight

/-- The weighted leading matrix of rows with `coeff_6 C_7[y]` changed by one. -/
def leadFunBad (i j : ℕ) : IPoly :=
  [(numFun i j).getD (rL i + cL j) 0 + if i = 7 ∧ j = 0 then 1 else 0]

/-- Altered leading coefficient of the input: rejected. -/
example : tableOkH leadFunBad 8 leadTable leadHints leadDet = false := by decide +kernel

/-- Altered claimed `det L`: rejected. -/
example : tableOkH leadFun 8 leadTable leadHints [leadDet.getD 0 0 + 1] = false := by decide +kernel

/-- Row weight `r_7` lowered from 2 to 1: the degree check rejects. -/
example : (allFin 8 fun i => allFin 8 fun j =>
    Nat.ble (numFun i j).length ((if (i : ℕ) = 7 then 1 else rL i) + cL j + 1)) = false := by
  decide +kernel
