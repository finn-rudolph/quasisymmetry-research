module

public import QS.Defs.Places
import QS.Proofs.Places
import Mathlib.RingTheory.AlgebraicIndependent.Transcendental
import Mathlib.RingTheory.Algebraic.Basic

namespace QS.TStar

variable {F : Type} [Field F] [Algebra ℂ F] {ν : AddValuation F (WithTop ℤ)}
variable {ι : Type} {f : ι → F}

public theorem ResidueIndep.independent (h : ResidueIndep ν f) : AlgebraicIndependent ℂ f := by
  apply algebraicIndependent_iff.mpr
  intro p hp
  by_contra hne
  simpa [hp] using h.2 p hne

/-- Adding a nonzero element of positive valuation to independent residue parameters gives
one more algebraically independent element of the function field. -/
public theorem ResidueIndep.independent_with_parameter (h : ResidueIndep ν f)
    {t : F} (ht : 0 < ν t) (hne : t ≠ 0) :
    AlgebraicIndependent ℂ (fun o : Option ι => o.elim t f) := by
  apply (h.independent.option_iff_transcendental t).mpr
  let A := Algebra.adjoin ℂ (Set.range f)
  have hc (a : A) (ha : a ≠ 0) : ν (a : F) = 0 := by
    obtain ⟨P, hP⟩ := Algebra.exists_mvPolynomial_eq_of_adjoin (Set.Subset.refl (Set.range f)) a
    rw [← hP]
    apply h.2
    rintro rfl
    exact ha (Subtype.ext (by simpa using hP.symm))
  intro halg
  obtain ⟨y, hy, b, hb, he⟩ := halg.exists_ne_zero_eq_adjoin_mul (mem_nonZeroDivisors_of_ne_zero hne)
  have hyb : y ∈ valRing ν := by
    clear he
    induction hy using Algebra.adjoin_induction with
    | mem z hz =>
      obtain rfl := Set.mem_singleton_iff.mp hz
      exact (mem_valRing ν _).mpr ht.le
    | algebraMap a =>
      by_cases ha : a = 0
      · simp [ha]
      · exact (mem_valRing ν _).mpr (hc a ha).ge
    | add _ _ _ _ ha hb => exact add_mem ha hb
    | mul _ _ _ _ ha hb => exact mul_mem ha hb
  have hpos : 0 < ν (t * y) := by
    rw [ν.map_mul]
    exact ht.trans_le (le_add_of_nonneg_right ((mem_valRing ν _).mp hyb))
  rw [he] at hpos
  change 0 < ν (b : F) at hpos
  rw [hc b hb] at hpos
  exact lt_irrefl _ hpos

end QS.TStar
