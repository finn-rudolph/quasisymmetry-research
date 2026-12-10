module

public import QS.Statements.NoSurfaceAlgCentre
import QS.Proofs.AlgebraicCentreReduction
import QS.Proofs.SurfaceParameters
import QS.Proofs.OneSlopeSurface
import QS.Lib.GenericParameterPlace

namespace QS

open TStar
open scoped IntermediateField

/-- The remaining raw-row exclusion at a pole of the position sum, generic in the
curvature parameter. Both stationary metric slopes have already been excluded. -/
theorem algebraicCentre_positionPole (k : Constants ℂ) (hk : k.dl * k.hF ≠ 0)
    (I : Ideal ChartRing) [I.IsPrime] (hJ : J k ≤ I) (hD : IsDStable k I)
    (hm : Moving k I) (hdim : trdegMod I = 2)
    (ha : ¬ ConstMod I (coord .a))
    (hb : ¬ ConstMod I (coord .a + algebraMap ℂ ChartRing k.dl * coord .t))
    (hx : IsAlgebraic ℂ⟮toFF I (coord .t)⟯ (toFF I (xMean k)))
    (ν : AddValuation (FunctionField I) (WithTop ℤ)) (hν : IsPlace ν)
    (hp : 0 < ν (toFF I (coord .c + coord .d))⁻¹)
    (ht : ResidueIndep ν ![toFF I (coord .t)]) : False := sorry

public theorem NoSurfaceAlgCentre.proof : NoSurfaceAlgCentre := by
  intro k hk I hI hJ hD hm hdim ht hrel
  have hdl := left_ne_zero_of_mul hk
  have hx := algebraic_of_relation_mod I _ _ ht hrel
  have imposs (h : trdegMod I ≤ 1) : False := by
    rw [hdim] at h
    norm_num at h
  have slopes := fun h => imposs (OneSlopeSurface.proof k hdl I hI hJ hD h)
  let t := toFF I (coord .t)
  let s := toFF I (coord .c + coord .d)
  have hs : Transcendental ℂ⟮t⟯ s := fun hs =>
    imposs (trdeg_le_one_of_algebraic_centre_sum k hdl I hD hx hs)
  have hi := independent_pair_of_transcendental s⁻¹ t (transcendental_of_nonconstant I _ ht)
    (fun h => hs (IsAlgebraic.inv_iff.mp h))
  let : Algebra.EssFiniteType ℂ (FunctionField I) := functionField_essFiniteType I
  obtain ⟨ν, hν, hp, htr⟩ := exists_generic_parameter_place _ _ hi hdim
  exact algebraicCentre_positionPole k hk I hJ hD hm hdim (fun h => slopes (.inl h))
    (fun h => slopes (.inr h)) hx ν hν hp htr

end QS
