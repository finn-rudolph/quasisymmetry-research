module

public import QS.Proofs.AlgFastBranchDimension
public import QS.Lib.ParticularAlgConstants
import Mathlib.RingTheory.AlgebraicIndependent.Transcendental
import Mathlib.Logic.Equiv.Fin.Basic
import Mathlib.Algebra.Polynomial.Div

/-! A proper section of a surface carries at most one independent
function. The argument applies to any prime on that section. -/

@[expose] public section

namespace QS.ParticularAlg.Fast.Branch

noncomputable section

open AlgebraicIndependent

variable {A K : Type} [CommRing A] [IsDomain A] [Algebra ℂ A] [Field K] [Algebra ℂ K]

theorem closure_field {S : Set K} {x : K} :
    x ∈ (matroid ℂ K).closure S ↔ IsAlgebraic (IntermediateField.adjoin ℂ S) x := by
  rw [matroid_closure_eq, IntermediateField.isAlgebraic_adjoin_iff]
  exact Subalgebra.mem_algebraicClosure _ _

theorem one_of_simple {u : K}
    (h : ∀ y : K, IsAlgebraic (IntermediateField.adjoin ℂ {u}) y) : DegreeOne K := by
  intro x hx y
  have he : x ∉ (matroid ℂ K).closure ∅ := by
    intro he
    rw [matroid_closure_eq,Algebra.adjoin_empty,SetLike.mem_coe,
      Subalgebra.mem_algebraicClosure] at he
    exact hx (Subalgebra.isAlgebraic_of_isAlgebraic_bot he)
  have hu : u ∈ (matroid ℂ K).closure {x} := by
    have h₁ := Matroid.mem_closure_insert (f := u) he
    rw [show insert u (∅ : Set K) = {u} by ext; simp,
      show insert x (∅ : Set K) = {x} by ext; simp] at h₁
    exact h₁ (closure_field.mpr (h x))
  apply closure_field.mp
  have hsub : ({u} : Set K) ⊆ (matroid ℂ K).closure {x} := Set.singleton_subset_iff.mpr hu
  exact Matroid.closure_subset_closure_of_subset_closure hsub (closure_field.mpr (h y))

theorem Two.fiber (h : Two A) (σ : A →ₐ[ℂ] K)
    {c : A} (hc : c ≠ 0) (he : σ c = 0) (u : Fin 2 → A)
    (hu : AlgebraicIndependent ℂ (σ ∘ u)) : False := by
  have hu' : AlgebraicIndependent ℂ u := hu.of_comp σ
  let B := Algebra.adjoin ℂ (Set.range u)
  have inj (x : B) (hx : σ x.val = 0) : x = 0 := by
    have hh : MvPolynomial.aeval (σ ∘ u) = σ.comp (MvPolynomial.aeval u) := by ext; simp
    have ht : hu'.repr x = 0 := by
      apply (algebraicIndependent_iff_injective_aeval.mp hu)
      rw [hh,AlgHom.comp_apply,hu'.aeval_repr,hx,map_zero]
    exact Subtype.ext (by rw [← hu'.aeval_repr x,ht,map_zero]; rfl)
  have ht : Transcendental B c := by
    intro ha
    obtain ⟨q,hq,hz⟩ := ha.exists_coeff_ne_zero_and_aeval_eq_zero (mem_nonZeroDivisors_of_ne_zero hc)
    have hp := congrArg σ hz
    nth_rw 1 [← Polynomial.X_mul_divX_add q] at hp
    rw [map_add,map_mul,Polynomial.aeval_X,Polynomial.aeval_C,map_add,map_mul,he,zero_mul,
      zero_add,map_zero σ] at hp
    exact hq (inj _ hp)
  have hi := (hu'.option_iff_transcendental c).mpr ht
  have h₃ := hi.comp (finSuccEquiv' (0 : Fin 3)) (finSuccEquiv' _).injective
  exact (by decide : ¬ 3 ≤ 2) (h 3 _ (algebraicIndependent_iff_injective_aeval.mp h₃))

theorem Two.image (h : Two A) (σ : A →ₐ[ℂ] K)
    {c t : A} (hc : c ≠ 0) (he : σ c = 0) (ht : Transcendental ℂ (σ t))
    (f : ∀ z : K, ∃ a b : A, σ a / σ b = z) : DegreeOne K := by
  have hi (a : A) : IsAlgebraic (IntermediateField.adjoin ℂ {σ t}) (σ a) := by
    by_contra hn
    let u := fun _ : Fin 1 => σ t
    have hu : AlgebraicIndependent ℂ u := algebraicIndependent_unique_type_iff.mpr ht
    have ho := (hu.option_iff_transcendental (σ a)).mpr (by
      have hr : Set.range u = {σ t} := Set.range_const
      rw [hr,← IntermediateField.transcendental_adjoin_iff]
      exact hn)
    let e := finSuccEquiv' (0 : Fin 2)
    let v : Fin 2 → A := fun i => (e i).elim a (fun _ => t)
    apply h.fiber σ hc he v
    have hv : σ ∘ v = (fun o : Option (Fin 1) => o.elim (σ a) u) ∘ e := by
      funext i
      simp only [Function.comp_apply,v]
      cases e i <;> rfl
    rw [hv]
    exact ho.comp _ e.injective
  apply one_of_simple (u := σ t)
  intro y
  obtain ⟨a,b,rfl⟩ := f y
  exact mem_algebraicClosure_iff.mp (div_mem (mem_algebraicClosure_iff.mpr (hi a))
    (mem_algebraicClosure_iff.mpr (hi b)))

end

end QS.ParticularAlg.Fast.Branch
