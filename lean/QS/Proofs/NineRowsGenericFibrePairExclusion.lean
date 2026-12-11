module

public import QS.Proofs.NineRowsGenericFibrePairBound
import Mathlib.LinearAlgebra.Dimension.Constructions

/-! Applying the seven-dimensional chart bound to the two factors. -/

public section
namespace QS.NineRowsGenericFibreProof
open Cert TStar TStar.Grading
noncomputable section

attribute [local instance] Ideal.Quotient.field

theorem pair_excludes_point {R E T : Type} [CommRing R] [IsLocalRing R] [Field E] [CommRing T]
    [Algebra R E] [Algebra E T] [Algebra R T] [IsScalarTower R E T] [Algebra ℚ R] [Algebra ℚ E] [Algebra ℚ T]
    [Module.Finite E T] (σ : ℂ →+* R) (k : Constants ℂ) (d : Direction) (j : Fin 3)
    (p : Fin 3 → R) (s z : R) (hinv : s*(p 1*p 2)=1) (hz : Ideal.Quotient.mk (IsLocalRing.maximalIdeal R) z=0)
    (hdir : ∀ i, Ideal.Quotient.mk (IsLocalRing.maximalIdeal R) (p i)=(dirNat d i : R ⧸ IsLocalRing.maximalIdeal R))
    (v : Fin 5 → R) (t : Fin 5 → T) (hv : v (centreOf j).index=1) (ht : t (centreOf j).index=1)
    (hh : algebraMap R E (v 4) ≠ 0) (ht4 : (t 4)^5=0) (hn : ∀ i, (t i)^5=0 ∨ t i=1)
    (hgen : Algebra.adjoin E (Set.range t)=⊤) (h7 : 7 ≤ Module.finrank E T)
    (hR : ∀ i, equation σ k p s z v i=0)
    (hT : ∀ i, equation ((algebraMap R T).comp σ) k (algebraMap R T ∘ p) (algebraMap R T s) (algebraMap R T z) t i=0) :
    False := by
  let x (i : Fin 5) : E × T := (algebraMap R E (v i),t i)
  have hfin : Module.Finite R (Algebra.adjoin R (Set.range x)) := by
    apply finite_pair_adjoin x
    intro i
    rcases hn i with h|h
    · exact ⟨v i,0,rfl,by simpa [x] using h⟩
    · exact ⟨v i,1,rfl,by simp [x,h]⟩
  have hg : Algebra.adjoin E (Set.range x)=⊤ := pair_generates x hh ht4 hgen
  have hi : x (centreOf j).index=1 := by ext <;> simp [x,hv,ht]
  let α := algebraMap R (E × T)
  have he (i) : equation (α.comp σ) k (α ∘ p) (α s) (α z) x i = 0 := by
    apply Prod.ext
    · have H := congrArg (algebraMap R E) (hR i)
      rw [equation_map,map_zero] at H
      exact (equation_map (RingHom.fst E T) _ k _ _ _ _ i).trans H
    · exact (equation_map (RingHom.snd E T) _ k _ _ _ _ i).trans (hT i)
  letI : IsScalarTower R E (E × T) := IsScalarTower.of_algebraMap_eq' (by
    ext r <;> first | rfl | exact DFunLike.congr_fun (IsScalarTower.algebraMap_eq R E T) r)
  have hu := corrected_generic_bound (E := E) σ k d x p s z hinv hz hdir j hi hfin hg he
  have hprod : Module.finrank E (E × T) = 1+Module.finrank E T := by rw [Module.finrank_prod,Module.finrank_self]
  omega

theorem pair_excludes_comp {R E T : Type} [CommRing R] [IsLocalRing R] [Field E] [CommRing T]
    [Algebra R E] [Algebra E T] [Algebra ℚ R] [Algebra ℚ E] [Algebra ℚ T]
    [Module.Finite E T] (σ : ℂ →+* R) (k : Constants ℂ) (d : Direction) (j : Fin 3)
    (p : Fin 3 → R) (s z : R) (hinv : s*(p 1*p 2)=1) (hz : Ideal.Quotient.mk (IsLocalRing.maximalIdeal R) z=0)
    (hdir : ∀ i, Ideal.Quotient.mk (IsLocalRing.maximalIdeal R) (p i)=(dirNat d i : R ⧸ IsLocalRing.maximalIdeal R))
    (v : Fin 5 → R) (t : Fin 5 → T) (hv : v (centreOf j).index=1) (ht : t (centreOf j).index=1)
    (hh : algebraMap R E (v 4) ≠ 0) (ht4 : (t 4)^5=0) (hn : ∀ i, (t i)^5=0 ∨ t i=1)
    (hgen : Algebra.adjoin E (Set.range t)=⊤) (h7 : 7 ≤ Module.finrank E T)
    (hR : ∀ i, equation σ k p s z v i=0)
    (hT : ∀ i, equation (((algebraMap E T).comp (algebraMap R E)).comp σ) k (((algebraMap E T).comp (algebraMap R E)) ∘ p) (((algebraMap E T).comp (algebraMap R E)) s) (((algebraMap E T).comp (algebraMap R E)) z) t i=0) :
    False := by
  letI : Algebra R T := ((algebraMap E T).comp (algebraMap R E)).toAlgebra
  letI : IsScalarTower R E T := IsScalarTower.of_algebraMap_eq' rfl
  exact pair_excludes_point (R := R) (E := E) (T := T) σ k d j p s z hinv hz hdir v t hv ht hh ht4 hn hgen h7 hR hT

end
end QS.NineRowsGenericFibreProof
