module

import QS.Lib.AngularEightDirect

/-!
# M197: deliberately altered inputs must fail

One integer of the input rows changed by one (row 7, column `y`, constant term), one coefficient of the
claimed determinant changed by one, one sub-minor deleted from the table, the whole table emptied, or
one position hint changed: the kernel evaluates the check to `false` in each case (proved here, so a
checker that accepted the altered data would fail this build). The unaltered check is
`QS.AngularEight.tableOk_rows`.
-/

open QS.AngularEight

/-- One coefficient changed by one. -/
def bumpI : IPoly → IPoly
  | a :: p => (a + 1) :: p
  | [] => [1]

/-- The rows with entry `(7, 0)` changed by one in its constant term. -/
def numFunBad (i j : ℕ) : IPoly := if i = 7 ∧ j = 0 then bumpI (numFun i j) else numFun i j

/-- The table with its first level-3 entry removed. -/
def minorTableBad : List (List (List ℕ × List ℤ)) :=
  minorTable.mapIdx fun k t => if k = 2 then t.drop 1 else t

/-- The hints with the first hint of the first level-4 entry moved by one. -/
def minorHintsBad : List (List (List ℕ)) :=
  minorHints.mapIdx fun k t => if k = 3 then t.mapIdx fun i h => if i = 0 then bumpN h else h else t
where
  /-- One position moved by one. -/
  bumpN : List ℕ → List ℕ
    | a :: p => (a + 1) :: p
    | [] => [1]

/-- Altered input row: rejected. -/
example : tableOkH numFunBad 8 minorTable minorHints detNum = false := by decide +kernel

/-- Altered claimed determinant: rejected. -/
example : tableOkH numFun 8 minorTable minorHints (bumpI detNum) = false := by decide +kernel

/-- A missing sub-minor: rejected (the hinted positions no longer match). -/
example : tableOkH numFun 8 minorTableBad minorHints detNum = false := by decide +kernel

/-- Replacing the whole table by empty levels: rejected. -/
example : tableOkH numFun 8 [[], [], [], [], [], [], [], []] minorHints detNum = false := by decide +kernel

/-- A wrong position hint: rejected (fail-closed). -/
example : tableOkH numFun 8 minorTable minorHintsBad detNum = false := by decide +kernel
