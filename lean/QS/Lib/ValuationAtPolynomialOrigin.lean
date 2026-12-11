module

public import Mathlib.RingTheory.Valuation.LocalSubring
public import Mathlib.RingTheory.Adjoin.Polynomial.Transcendental
import Mathlib.RingTheory.LocalRing.ResidueField.Defs

/-! A valuation ring at the origin of a polynomial family in a field extension. -/

public section
namespace QS

/-- Embed the ambient field into any extension first. There is a valuation subring
containing all the polynomials in h over K and sending h to zero in its residue field. -/
theorem exists_valuation_at_polynomial_origin {K F L : Type*} [Field K] [Field F] [Field L]
    [Algebra K F] (h : F) (ht : Transcendental K h) (ι : F →+* L) :
    ∃ V : ValuationSubring L, (∀ x ∈ Algebra.adjoin K {h}, ι x ∈ V) ∧ ι h ∈ V.nonunits := by
  let A := Algebra.adjoin K {h}
  let f := ι.comp A.val.toRingHom
  let e := RingEquiv.ofBijective f.rangeRestrict ⟨fun _ _ he => ι.injective.comp Subtype.val_injective (congrArg Subtype.val he),f.rangeRestrict_surjective⟩
  let g := (Algebra.adjoin.evalOfTranscendental h ht (0 : K)).toRingHom.comp e.symm.toRingHom
  let P := RingHom.ker g
  obtain ⟨V, hle, hn⟩ := P.image_subset_nonunits_valuationSubring (RingHom.ker_ne_top g)
  refine ⟨V, fun x hx => hle ⟨(⟨x,hx⟩ : A),rfl⟩, ?_⟩
  let H : A := ⟨h,Algebra.self_mem_adjoin_singleton K h⟩
  apply hn
  refine ⟨e H,?_,rfl⟩
  change Algebra.adjoin.evalOfTranscendental h ht (0 : K) (e.symm (e H)) = 0
  rw [e.symm_apply_apply,Algebra.adjoin.evalOfTranscendental_eq_zero_iff]
  simp [H]

end QS
