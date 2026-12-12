module

public import Mathlib.RingTheory.LocalRing.Quotient
public import Mathlib.RingTheory.IntegralClosure.IsIntegral.Basic
public import Mathlib.RingTheory.Adjoin.Basic
import Mathlib.LinearAlgebra.Dimension.Free
import Mathlib.Tactic.Ring

/-! A finite algebra of paired coordinates specializes over a local ring.
Nakayama bounds its generic span by the dimension of its residue algebra.
The generically nonzero homogenizer separates the field point from the
boundary jet where its fifth power vanishes. -/

public section
namespace QS.NineRowsGenericFibreProof
open Module Polynomial
noncomputable section

theorem integral_pair {R E T : Type} [CommRing R] [Field E] [CommRing T] [Algebra R E] [Algebra R T]
    (r s : R) (t : T) (n : ℕ) (ht : (t-algebraMap R T s)^n = 0) :
    IsIntegral R ((algebraMap R E r,t) : E × T) := by
  let p : R[X] := (X-C r)*(X-C s)^n
  refine ⟨p,(monic_X_sub_C r).mul ((monic_X_sub_C s).pow n),?_⟩
  change aeval ((algebraMap R E r,t) : E × T) p = 0
  simp only [p,map_mul,map_pow,map_sub,aeval_X,aeval_C]
  apply Prod.ext
  · change (algebraMap R E r-algebraMap R E r)*_ = 0; rw [sub_self,zero_mul]
  · change _*(t-algebraMap R T s)^n = 0; rw [ht,mul_zero]

theorem finite_pair_adjoin {R E T : Type} [CommRing R] [Field E] [CommRing T] [Algebra R E] [Algebra R T]
    (x : Fin 5 → E × T) (hv : ∀ j, ∃ r s : R, (x j).1 = algebraMap R E r ∧ ((x j).2-algebraMap R T s)^5=0) :
    Module.Finite R (Algebra.adjoin R (Set.range x)) := by
  apply Algebra.finite_adjoin_of_finite_of_isIntegral (Set.finite_range _)
  rintro _ ⟨j,rfl⟩
  obtain ⟨r,s,hr,hs⟩ := hv j
  have he : x j = (algebraMap R E r,(x j).2) := Prod.ext hr rfl
  exact he ▸ integral_pair r s _ 5 hs

theorem pair_generates {E T : Type} [Field E] [CommRing T] [Algebra E T] (x : Fin 5 → E × T)
    (hz : (x 4).1 ≠ 0) (hh : (x 4).2 ^ 5 = 0) (hT : Algebra.adjoin E (Set.range (fun j => (x j).2)) = ⊤) :
    Algebra.adjoin E (Set.range x) = ⊤ := by
  let B := Algebra.adjoin E (Set.range x)
  have hgen (j : Fin 5) : x j ∈ B := Algebra.subset_adjoin ⟨j,rfl⟩
  have he : (1,(0 : T)) ∈ B := by
    have hr := B.smul_mem (pow_mem (hgen 4) 5) ((x 4).1^5)⁻¹
    convert hr using 1
    apply Prod.ext
    · change 1 = ((x 4).1^5)⁻¹ * (x 4).1^5
      rw [inv_mul_cancel₀ (pow_ne_zero _ hz)]
    · change 0 = _ • ((x 4).2^5)
      rw [hh,smul_zero]
  have ha (v : E) : (v,(0 : T)) ∈ B := by simpa using B.smul_mem he v
  let π := AlgHom.snd E E T
  have hmap : B.map π = ⊤ := by
    apply top_unique
    rw [← hT]
    apply Algebra.adjoin_le
    rintro _ ⟨j,rfl⟩
    exact ⟨x j,hgen j,rfl⟩
  apply top_unique
  rintro ⟨a,t⟩ _
  have ht : t ∈ B.map π := by rw [hmap]; exact Algebra.mem_top
  obtain ⟨p,hp,hp'⟩ := ht
  change p.2 = t at hp'
  have heq : (a,t) = (a-p.1,0)+p := by ext <;> simp [hp']
  rw [heq]
  exact B.add_mem (ha _) hp

theorem generic_span_of_adjoin {R E A : Type} [CommRing R] [Field E] [CommRing A] [Algebra R A]
    [Algebra E A] (B : Subalgebra R A) (x : Fin 5 → A) (hx : ∀ j, x j ∈ B)
    (h : Algebra.adjoin E (Set.range x) = ⊤) : Submodule.span E (B : Set A) = ⊤ := by
  have hB : Algebra.adjoin E (B : Set A) = ⊤ := by
    apply top_unique
    rw [← h]
    exact Algebra.adjoin_mono (Set.range_subset_iff.mpr hx)
  have he := Algebra.adjoin_eq_span (R := E) (s := (B : Set A))
  change (Algebra.adjoin E (B : Set A)).toSubmodule = Submodule.span E (Submonoid.closure (B.toSubmonoid : Set A) : Set A) at he
  rw [Submonoid.closure_eq,hB] at he
  exact he.symm

theorem generic_rank_le_residue {R E A : Type} [CommRing R] [IsLocalRing R] [Field E] [Algebra R E]
    [CommRing A] [Algebra E A] [Algebra R A] [IsScalarTower R E A]
    (B : Subalgebra R A) [Module.Finite R B] (hs : Submodule.span E (B : Set A) = ⊤) :
    Module.finrank E A ≤ Module.finrank (R ⧸ IsLocalRing.maximalIdeal R)
      (B ⧸ (IsLocalRing.maximalIdeal R).map (algebraMap R B)) := by
  classical
  let k := R ⧸ IsLocalRing.maximalIdeal R
  letI : Field k := Ideal.Quotient.field (IsLocalRing.maximalIdeal R)
  let J := (IsLocalRing.maximalIdeal R).map (algebraMap R B)
  let S := B ⧸ J
  letI : Module.Finite k S := Module.Finite.of_restrictScalars_finite R _ _
  let b := Module.finBasis k S
  choose v hv using fun j => Ideal.Quotient.mk_surjective (b j)
  have hR : Submodule.span R (Set.range v) = ⊤ := by
    apply (IsLocalRing.quotient_span_eq_top_iff_span_eq_top (Set.range v)).mp
    rw [← Set.range_comp,show Ideal.Quotient.mk J ∘ v = b from funext hv]
    exact b.span_eq
  let P := Submodule.span E (Set.range fun j => (v j : A))
  have hab : (⊤ : Submodule R B) ≤ (P.restrictScalars R).comap B.val.toLinearMap := by
    rw [← hR]
    exact Submodule.span_le.mpr (fun _ ⟨j,e⟩ => e ▸ Submodule.subset_span ⟨j,rfl⟩)
  have hP : P = ⊤ := by
    apply top_unique
    rw [← hs]
    exact Submodule.span_le.mpr (fun a ha => hab (Submodule.mem_top (x := (⟨a,ha⟩ : B))))
  simpa using finrank_le_of_span_eq_top (v := fun j => (v j : A)) hP

end
end QS.NineRowsGenericFibreProof
