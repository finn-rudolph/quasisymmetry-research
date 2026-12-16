module

public import QS.Proofs.AlgFastConicImage
public import QS.Proofs.AlgFastBranchFaces
public import QS.Lib.IndependentClockExclusionSpecial

/-! Use the entire residue field of a rational order, with its
induced embedding of complex constants. -/

@[expose] public section

namespace QS.Conic20

open ParticularAlg ParticularAlg.Fast.Branch ActiveClock MomentField IsLocalRing

noncomputable section

theorem residue_field {K : Type} [Field K] {o : K → ℚ} (ho : IsOrder o)
    (i : ℂ →+* K) (hi : ∀ c, OrdGe o (i c) 0) :
    ∃ (F : Type) (_ : Field F) (_ : Algebra ℂ F) (π : ho.valuationSubring.toSubring →+* F),
      (∀ a, π a = 0 ↔ Higher o a.val 0) ∧
      ∀ c, π ⟨i c,ho.mem_valuationSubring.mpr (hi c)⟩ = algebraMap ℂ F c := by
  let V := ho.valuationSubring
  let j : ℂ →+* V := i.codRestrict V.toSubring (fun c => ho.mem_valuationSubring.mpr (hi c))
  let f := residue V
  exact ⟨ResidueField V,inferInstance,(f.comp j).toAlgebra,f,
    fun a => ClockExclusion.Special.small (v := ho) a,fun _ => rfl⟩

theorem at_centre {k g : Germ} (v : Place k g)
    {A : Subalgebra ℂ Germ} (ha : A.toSubring ≤ v.V.toSubring) :
    ∃ (F : Type) (_ : Field F) (_ : Algebra ℂ F) (π : A.toSubring →+* F), Centre v.V π := by
  obtain ⟨F,_,_,f,hf,hc⟩ := residue_field v.order (algebraMap ℂ Germ)
    (fun c => v.bounded ((base k).algebraMap_mem c))
  let j : A.toSubring →+* v.order.valuationSubring.toSubring := Subring.inclusion
    (fun _ hx => v.order.mem_valuationSubring.mpr (ha hx))
  exact ⟨F,inferInstance,inferInstance,f.comp j,ha,hc,fun a =>
    v.small_iff.symm.trans (hf (j a)).symm⟩

end

end QS.Conic20
