module

public import QS.Statements.TParts_witness_stationary
import QS.Proofs.TStar4WitnessRows
import QS.Proofs.TStarPrimes
import Mathlib.RingTheory.AlgebraicIndependent.Transcendental
import Mathlib.RingTheory.Algebraic.Basic
import Mathlib.Tactic.NormNum

/-! The witness is the kernel of the evaluation at X91's stationary point `(1, 1, -1, 2, 0, 0, 0)`
(`QS/Proofs/TStar4WitnessPoint.lean`), at X91's constants `stationary`. -/

namespace QS

open TStar TStar.Witness

private theorem stationary_field (i : Coord) :
    (fieldTable i).numerator (values stationary) = 0 := by
  cases i <;> decide +kernel

private theorem point_surjective : Function.Surjective point := fun c =>
  ⟨algebraMap ℂ ChartRing c, by simp⟩

public theorem TParts_witness_stationary.proof : TParts_witness_stationary := by
  have hprime : (RingHom.ker point).IsPrime := RingHom.ker_isPrime point
  refine ⟨complexify stationary, by norm_num [complexify, stationary], RingHom.ker point, hprime,
    ?_, ?_, ?_, ?_, ?_⟩
  · apply Ideal.span_le.mpr
    rintro _ ⟨⟨n, j⟩, rfl⟩
    change point ((D (complexify stationary))^[n] (row (complexify stationary) j)) = 0
    cases n with
    | zero => exact point_row_zero _ _ (stationary_rows j)
    | succ n =>
      rw [Function.iterate_succ_apply']
      exact point_D_zero _ stationary_field _
  · intro f _
    exact RingHom.mem_ker.mpr (point_D_zero _ stationary_field f)
  · refine ⟨1, RingHom.mem_ker.mpr ?_⟩
    simp [coord, point_proj, polyPoint, x, coordinateValue]
  · rintro ⟨i, hi⟩
    exact hi (RingHom.mem_ker.mpr (point_D_zero _ stationary_field _))
  · rw [trdegMod_eq_trdeg_quotient,
      (Ideal.quotientKerAlgEquivOfSurjective point_surjective).trdeg_eq]
    have halg : Algebra.IsAlgebraic ℂ ℂ := ⟨fun z => isAlgebraic_algebraMap (A := ℂ) z⟩
    exact trdeg_eq_zero

end QS
