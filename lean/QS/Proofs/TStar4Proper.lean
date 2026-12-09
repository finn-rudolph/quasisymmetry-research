module

public import QS.Statements.TStar4Proper
import QS.Proofs.TStar4WitnessRows
import Mathlib.Tactic.NormNum

namespace QS

open TStar TStar.Witness

private theorem stationary_field (i : Coord) :
    (fieldTable i).numerator (values stationary) = 0 := by
  cases i <;> decide +kernel

public theorem TStar4Proper.proof : TStar4Proper := by
  refine ⟨complexify stationary, by norm_num [complexify, stationary], ?_⟩
  have inclusion : J (complexify stationary) ≤ RingHom.ker point.toRingHom := by
    apply Ideal.span_le.mpr
    rintro _ ⟨⟨n, j⟩, rfl⟩
    change point ((D (complexify stationary))^[n] (row (complexify stationary) j)) = 0
    cases n with
    | zero => exact point_row_zero _ _ (stationary_rows j)
    | succ n =>
      rw [Function.iterate_succ_apply']
      exact point_D_zero _ stationary_field _
  intro htop
  have h := inclusion ((Ideal.eq_top_iff_one _).mp htop)
  simpa using (show point 1 = 0 from h)

end QS
