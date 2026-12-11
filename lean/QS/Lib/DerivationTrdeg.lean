module

public import QS.Lib.AdjoinTrdeg
public import Mathlib.RingTheory.Derivation.MapCoeffs
import Mathlib.FieldTheory.Perfect
import Mathlib.RingTheory.AlgebraicIndependent.AlgebraicClosure

/-! A derivation on a characteristic-zero field contributes at most one new generator
per member of a transcendence basis. Its values may lie in a larger field. -/

public section

namespace QS

open IntermediateField Polynomial

variable {K B E : Type} [Field K] [Field B] [Field E]
  [Algebra K B] [Algebra B E] [Algebra K E] [IsScalarTower K B E]

omit [IsScalarTower K B E] in
private theorem derivative_mem_on_adjoin (D : Derivation K B E)
    (M : Submodule B E) (s : Set B) (hs : ∀ x ∈ s, D x ∈ M)
    (x : B) (hx : x ∈ adjoin K s) : D x ∈ M := by
  induction hx using IntermediateField.adjoin_induction with
  | mem x hx => exact hs x hx
  | algebraMap c => simp
  | add x y _ _ hx hy => simpa using M.add_mem hx hy
  | mul x y _ _ hx hy =>
    rw [Derivation.leibniz]
    exact M.add_mem (M.smul_mem _ hy) (M.smul_mem _ hx)
  | inv x _ hx =>
    rw [Derivation.leibniz_inv]
    exact M.smul_mem _ hx

omit [IsScalarTower K B E] in
private theorem derivative_mem_of_separable (D : Derivation K B E) (M : Submodule B E)
    (F : IntermediateField K B) (hF : ∀ y : F, D (y : B) ∈ M)
    (x : B) (hx : IsSeparable F x) : D x ∈ M := by
  let p := minpoly F x
  let d := D.compAlgebraMap F
  have hcoeff (q : F[X]) :
      PolynomialModule.eval x (PolynomialModule.map B LinearMap.id (d.mapCoeffs q)) ∈ M := by
    induction q using Polynomial.induction_on' with
    | add p q hp hq => simpa only [map_add] using M.add_mem hp hq
    | monomial n c =>
      simp only [Derivation.mapCoeffs_monomial, PolynomialModule.map_single, LinearMap.id_coe,
        id_eq, PolynomialModule.eval_single]
      exact M.smul_mem _ (hF c)
  have h := Derivation.apply_aeval_eq (A := F) D x p
  rw [minpoly.aeval, map_zero] at h
  let a : B := aeval x p.derivative
  have ha : a ≠ 0 := hx.aeval_derivative_ne_zero (minpoly.aeval F x)
  have he : a • D x = -_ := eq_neg_of_add_eq_zero_right h.symm
  have hm : a • D x ∈ M := he ▸ M.neg_mem (hcoeff p)
  simpa [smul_smul, ha] using M.smul_mem a⁻¹ hm

/-- Every position derivative is a linear combination over the position field
of the derivatives of a separating transcendence basis. -/
theorem derivation_mem_span_of_transcendenceBasis [CharZero B] {ι : Type} (b : ι → B)
    (hb : IsTranscendenceBasis K b) (D : Derivation K B E) (x : B) :
    D x ∈ Submodule.span B (Set.range fun i => D (b i)) := by
  let F := adjoin K (Set.range b)
  let M := Submodule.span B (Set.range fun i => D (b i))
  let _ : Algebra.IsAlgebraic F B := IntermediateField.isAlgebraic_adjoin_iff_top.mpr hb.isAlgebraic
  apply derivative_mem_of_separable D M F _ x (Algebra.IsSeparable.isSeparable F x)
  intro z
  apply derivative_mem_on_adjoin D M _ _ _ z.property
  rintro _ ⟨i,rfl⟩
  exact Submodule.subset_span ⟨i,rfl⟩

/-- Adjoining the values of a derivation on a transcendence basis contains its values
on the entire field, with relative transcendence degree at most that of the domain. -/
theorem exists_field_containing_derivatives [CharZero B] (D : Derivation K B E) :
    ∃ M : IntermediateField B E, (∀ x : B, D x ∈ M) ∧ Algebra.trdeg B M ≤ Algebra.trdeg K B := by
  obtain ⟨s, hs⟩ := exists_isTranscendenceBasis K B
  let y : s → E := fun x => D (x : B)
  let M := adjoin B (Set.range y)
  refine ⟨M, ?_, ?_⟩
  · have hspan : Submodule.span B (Set.range y) ≤ M.toSubalgebra.toSubmodule := by
      apply Submodule.span_le.mpr
      rintro _ ⟨v,rfl⟩
      exact subset_adjoin B _ ⟨v,rfl⟩
    exact fun x => hspan (derivation_mem_span_of_transcendenceBasis _ hs D x)
  · exact (trdeg_adjoin_range_le y).trans hs.cardinalMk_eq_trdeg.le

end QS
