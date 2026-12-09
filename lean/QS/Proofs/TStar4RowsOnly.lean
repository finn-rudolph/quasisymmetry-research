module

public import QS.Statements.TStar4RowsOnly
import QS.Proofs.TStar4WitnessRows
import Mathlib.Tactic.NormNum

namespace QS

open TStar TStar.Witness

public theorem TStar4RowsOnly.proof : TStar4RowsOnly := by
  refine ⟨complexify moving, by norm_num [complexify, moving], point,
    fun j => point_row_zero _ _ (moving_rows j), .eta, ?_⟩
  have he : Data.D_e.numerator (values moving) = 2048 := by decide +kernel
  rw [point_Dcoord]
  change algebraMap ℚ ℂ Data.D_e.scale * ((Data.D_e.numerator (values moving) : ℤ) : ℂ) ≠ 0
  rw [he]
  norm_num [Data.D_e]

end QS
