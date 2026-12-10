module

public import QS.Lib.DivisorialCoefficientField
import Mathlib.RingTheory.Valuation.IsTrivialOn
import Mathlib.RingTheory.AlgebraicIndependent.TranscendenceBasis

/-! A uniformizer and a sufficiently large independent family of residues certify a divisor. -/

public section
namespace QS.TStar

variable {F : Type} [Field F] [Algebra ℂ F] {ν : AddValuation F (WithTop ℤ)}

theorem ResidueIndep.succ_le_trdeg {r : ℕ} {f : Fin r → F} (hf : ResidueIndep ν f)
    {p : F} (hp : ν p = 1) : (r : Cardinal)+1 ≤ Algebra.trdeg ℂ F := by
  let k := IntermediateField.adjoin ℂ (Set.range f)
  let x (i : Fin r) : k := ⟨f i, IntermediateField.subset_adjoin _ _ ⟨i,rfl⟩⟩
  have hx : AlgebraicIndependent ℂ x := (k.val.algebraicIndependent_iff k.val.injective).mp
    hf.algebraicIndependent
  have hr : (r : Cardinal) ≤ Algebra.trdeg ℂ k := by simpa using hx.cardinalMk_le_trdeg
  let : (AddValuation.toValuation ν).IsTrivialOn k :=
    ⟨fun u hu => hf.trivial_on_adjoin u.2 (by simpa using hu)⟩
  have ht : Transcendental k p :=
    Valuation.transcendental_of_ne_one k p (uniformizer_ne_zero hp)
      (v := AddValuation.toValuation ν) (show ν p ≠ 0 by rw [hp]; decide)
  have h1 : AlgebraicIndependent k (fun _ : Fin 1 => p) := algebraicIndependent_unique_type_iff.mpr ht
  rw [← trdeg_add_eq ℂ k]
  exact add_le_add hr (by simpa using h1.cardinalMk_le_trdeg)

theorem isPlace_of_residueIndep {r : ℕ} {f : Fin r → F} (hf : ResidueIndep ν f)
    (htr : Algebra.trdeg ℂ F ≤ r+1) {p : F} (hp : ν p = 1)
    (hc : ∀ c : ℂ, c ≠ 0 → ν (algebraMap ℂ F c) = 0) : IsPlace ν := by
  refine ⟨hc, ⟨p,hp⟩, r, htr.antisymm (hf.succ_le_trdeg hp), ⟨f,hf⟩, ?_⟩
  rintro ⟨g,hg⟩
  have h := (hg.succ_le_trdeg hp).trans htr
  simp only [Nat.cast_add_one] at h
  have : (r : ℕ)+1+1 ≤ r+1 := by exact_mod_cast h
  omega

end QS.TStar
