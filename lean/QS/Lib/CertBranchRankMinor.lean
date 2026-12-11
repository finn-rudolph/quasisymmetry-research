module

public import Mathlib.LinearAlgebra.Matrix.Rank
public import Mathlib.RingTheory.Localization.FractionRing

public section
namespace QS.Cert.BranchRank

variable {m n : Type} [Fintype m] [Fintype n]

omit [Fintype m] in
/-- Select columns spanning the column space, including the rank-zero case. -/
private theorem basis_columns {K : Type} [Field K] (A : Matrix m n K) {r : ℕ} (hr : A.rank = r) :
    ∃ a : Fin r → n, (A.submatrix id a).rank = r := by
  classical
  obtain ⟨κ,f,hf,hs,hi⟩ := exists_linearIndependent' K A.col
  let _ := Fintype.ofInjective f hf
  have hc : Fintype.card κ = r := by
    rw [← hr, A.rank_eq_finrank_span_cols, ← hs]
    exact linearIndependent_iff_card_eq_finrank_span.mp hi
  let equiv := Fintype.equivFinOfCardEq hc
  refine ⟨f ∘ equiv.symm, ?_⟩
  rw [Matrix.rank_eq_finrank_span_cols]
  change Module.finrank K (Submodule.span K (Set.range ((A.col ∘ f) ∘ equiv.symm))) = r
  rw [equiv.symm.surjective.range_comp, hs, ← A.rank_eq_finrank_span_cols, hr]

/-- Every finite matrix over a field has a nonzero minor of size equal to its rank. -/
theorem exists_rank_minor {K : Type} [Field K] (A : Matrix m n K) :
    ∃ (i : Fin A.rank → m) (j : Fin A.rank → n), (A.submatrix i j).det ≠ 0 := by
  classical
  obtain ⟨j,hj⟩ := basis_columns A rfl
  obtain ⟨i,hi⟩ := basis_columns (A.submatrix id j).transpose ((Matrix.rank_transpose _).trans hj)
  refine ⟨i,j,?_⟩
  apply IsUnit.ne_zero
  apply (Matrix.isUnit_iff_isUnit_det _).mp
  apply Matrix.mulVec_surjective_iff_isUnit.mp
  apply Matrix.mulVec_surjective_iff_rank_eq_card.mpr
  rw [Fintype.card_fin, ← Matrix.rank_transpose]
  exact hi

/-- Nonzero specialized minors lift across an injective generic map.
This applies even when individual column-relation diagonals specialize to zero. -/
theorem rank_specializes {R K L : Type} [CommRing R] [Field K] [Field L] (A : Matrix m n R)
    (φ : R →+* K) (ι : R →+* L) (hι : Function.Injective ι) :
    (A.map φ).rank ≤ (A.map ι).rank := by
  classical
  obtain ⟨i,j,h⟩ := exists_rank_minor (A.map φ)
  have hR : (A.submatrix i j).det ≠ 0 := by
    intro hz
    apply h
    rw [← φ.map_det_submatrix, hz, map_zero]
  have hL : ((A.map ι).submatrix i j).det ≠ 0 := by
    rw [← ι.map_det_submatrix]
    exact fun hz => hR (hι (hz.trans ι.map_zero.symm))
  simpa only [Matrix.rank_of_det_ne_zero hL, Fintype.card_fin] using
    Matrix.rank_submatrix_le (A.map ι) i j

end QS.Cert.BranchRank
