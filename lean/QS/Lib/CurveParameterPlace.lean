module

public import QS.Defs.Places
import QS.Lib.ParameterValuation
import QS.Lib.DivisorialPlaceConstruction
import QS.Proofs.SurfaceParameters
import QS.Proofs.Places
import Mathlib.RingTheory.AlgebraicIndependent.AlgebraicClosure
import Mathlib.RingTheory.AlgebraicIndependent.TranscendenceBasis
import Mathlib.RingTheory.EssentialFiniteness

namespace QS.TStar

/-- A transcendental parameter of a chart curve has a zero on its complete model. -/
public theorem exists_curve_parameter_zero (I : Ideal ChartRing) [I.IsPrime]
    (hI : trdegMod I = 1) (t : FunctionField I) (ht : Transcendental ℂ t) :
    ∃ ν : AddValuation (FunctionField I) (WithTop ℤ), IsPlace ν ∧ 0 < ν t := by
  let F := FunctionField I
  let L := IntermediateField.adjoin ℂ {t}
  let : Algebra.EssFiniteType ℂ F := functionField_essFiniteType I
  let : Algebra.EssFiniteType L F := Algebra.EssFiniteType.of_comp ℂ L F
  have hi : AlgebraicIndependent ℂ (fun _ : Fin 1 => t) :=
    algebraicIndependent_unique_type_iff.mpr ht
  have hb := hi.isTranscendenceBasis_of_trdeg_le_of_finite (by
    change trdegMod I ≤ _
    simp [hI])
  have halg := IntermediateField.isAlgebraic_adjoin_iff_top.mpr hb.isAlgebraic
  rw [Set.range_const] at halg
  let : FiniteDimensional L F := Algebra.finite_of_essFiniteType_of_isAlgebraic
  obtain ⟨ν, hν, hc, p, hp⟩ := exists_parameter_valuation t ht
  refine ⟨ν, isPlace_of_residueIndep (residueIndep_empty hc Fin.elim0) ?_ hp hc, hν⟩
  simpa [trdegMod] using hI.le

end QS.TStar
