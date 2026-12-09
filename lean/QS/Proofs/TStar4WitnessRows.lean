module

public import QS.Proofs.TStar4WitnessPoint
import Mathlib.Tactic.FinCases

/-! Exact reductions on 96 terms at a time keep the largest row within the lane memory cap.
The kernel checks both the value of every block and the sum of the block values. -/

public section

namespace QS.TStar.Witness

private def blockValue (k : Constants ℤ) (b : List (ℤ × ℕ)) : ℤ :=
  (b.map fun (c, m) => c * ((factors m).map (values k)).prod).sum

private theorem byBlocks (s : TermTable) (k : Constants ℤ) (sums : List ℤ)
    (blocks : s.chunks.map (blockValue k) = sums) (total : sums.sum = 0) :
    s.numerator (values k) = 0 :=
  (congrArg List.sum blocks).trans total

-- Each witness checks 169 separate block equalities across the four rows.
set_option maxHeartbeats 3000000

theorem stationary_rows (j : Fin 4) : (rowTable j).numerator (values stationary) = 0 := by
  apply byBlocks _ _ (stationarySums j)
  · fin_cases j <;>
      simp [rowTable, stationarySums, Data.R0_Xi, Data.R1_W12, Data.R2_W21, Data.R3_H04] <;>
      (repeat' apply And.intro) <;> decide +kernel
  · fin_cases j <;> decide +kernel

theorem moving_rows (j : Fin 4) : (rowTable j).numerator (values moving) = 0 := by
  apply byBlocks _ _ (movingSums j)
  · fin_cases j <;>
      simp [rowTable, movingSums, Data.R0_Xi, Data.R1_W12, Data.R2_W21, Data.R3_H04] <;>
      (repeat' apply And.intro) <;> decide +kernel
  · fin_cases j <;> decide +kernel

end QS.TStar.Witness
