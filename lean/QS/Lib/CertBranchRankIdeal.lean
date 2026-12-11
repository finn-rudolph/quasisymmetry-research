module

public import QS.Lib.CertBranchRankRows
public import Mathlib.LinearAlgebra.Matrix.Rank
import Mathlib.Algebra.Algebra.Tower

public section
namespace QS.Cert.BranchRank
open MvPolynomial
open scoped Pointwise
noncomputable section

@[expose] def matrixAt {K : Type} [Field K] (c : Certificate) (x : ℕ → K) :
    Matrix (Row c) (Col c.order) K := Matrix.of fun i j => Cert.eval x (entry c i j)

variable {K : Type} [Field K]

private def numClass (x : ℕ → K) (e : ℕ) (f : Jet) : JetRing K e :=
  Ideal.Quotient.mk _ (numerator x f.terms)

private theorem ideal_numerators [CharZero K] (c : Certificate) (x : ℕ → K)
    (hf : ∀ f ∈ c.generators, f.valid c.point.length = true) :
    jetIdeal x c.order c.generators = Ideal.span (Set.range
      (fun i : Fin c.generators.length => numClass x c.order c.generators[i])) := by
  let scaled (f : Jet) : JetRing K c.order := (f.den : K)⁻¹ • numClass x c.order f
  have eqScaled (f : Jet) : Ideal.Quotient.mk (jetModulus K c.order)
      (C (f.den : K)⁻¹ * numerator x f.terms) = scaled f := by
    rw [← smul_eq_C_mul]
    exact (Ideal.Quotient.mkₐ K (jetModulus K c.order)).toLinearMap.map_smul _ _
  change Ideal.span ((fun f => Ideal.Quotient.mk _ (C (f.den : K)⁻¹ * numerator x f.terms)) ''
    {f | f ∈ c.generators}) = _
  simp_rw [eqScaled]
  apply le_antisymm <;> apply Ideal.span_le.mpr
  · rintro _ ⟨f,hf',rfl⟩
    obtain ⟨k,hk,rfl⟩ := List.getElem_of_mem hf'
    apply ((Ideal.span _).restrictScalars K).smul_mem
    exact Ideal.subset_span ⟨⟨k,hk⟩,rfl⟩
  · rintro _ ⟨i,rfl⟩
    have hmem := List.getElem_mem (l := c.generators) i.isLt
    have hn : (c.generators[i].den : K) ≠ 0 := by
      exact_mod_cast (valid_terms (hf _ hmem)).1.ne'
    have hh : scaled c.generators[i] ∈ Ideal.span (scaled '' {f | f ∈ c.generators}) :=
      Ideal.subset_span ⟨_,hmem,rfl⟩
    change numClass x c.order c.generators[i] ∈ Ideal.span (scaled '' {f | f ∈ c.generators})
    have := ((Ideal.span _).restrictScalars K).smul_mem (c.generators[i].den : K) hh
    simpa only [scaled,smul_smul,mul_inv_cancel₀ hn,one_smul,Submodule.restrictScalars_mem] using this

private def multiple (c : Certificate) (x : ℕ → K) (i : Row c) : JetRing K c.order :=
  jetMono K i.2 * numClass x c.order c.generators[i.1]

private theorem span_multiples [CharZero K] (c : Certificate) (x : ℕ → K) (he : c.order < 256)
    (hf : ∀ f ∈ c.generators, f.valid c.point.length = true) :
    Submodule.span K (Set.range (multiple c x)) = (jetIdeal x c.order c.generators).restrictScalars K := by
  rw [ideal_numerators c x hf]
  change _ = (Submodule.span (JetRing K c.order) (Set.range (fun i : Fin c.generators.length => numClass x c.order c.generators[i]))).restrictScalars K
  rw [← Submodule.span_smul_of_span_eq_top (span_jetMonos K he)]
  congr 1
  ext v
  constructor
  · rintro ⟨⟨i,b⟩,rfl⟩
    exact ⟨_,⟨b,rfl⟩,_,⟨i,rfl⟩,rfl⟩
  · rintro ⟨_,⟨b,rfl⟩,_,⟨i,rfl⟩,rfl⟩
    exact ⟨(i,b),rfl⟩

/-- The shifted numerator rows span precisely the checked jet ideal over a characteristic-zero field. -/
theorem ideal_rank [CharZero K] (c : Certificate) (x : ℕ → K) (he : c.order < 256)
    (hf : ∀ f ∈ c.generators, f.valid c.point.length = true) :
    Module.finrank K (jetIdeal x c.order c.generators) = (matrixAt c x).rank := by
  let E := coordEquiv K he
  let S := (jetIdeal x c.order c.generators).restrictScalars K
  have hrows : (matrixAt c x).row = E ∘ multiple c x := by
    funext i j
    exact (product_coordinate x he (hf _ (List.getElem_mem i.1.isLt)) i.2 j).symm
  have hs : S.map E.toLinearMap = Submodule.span K (Set.range (matrixAt c x).row) := by
    change ((jetIdeal x c.order c.generators).restrictScalars K).map E.toLinearMap = _
    rw [← span_multiples c x he hf, Submodule.map_span, hrows, Set.range_comp]
    rfl
  rw [Matrix.rank_eq_finrank_span_row, ← hs]
  exact (Submodule.equivMapOfInjective _ E.injective S).finrank_eq

end
end QS.Cert.BranchRank
