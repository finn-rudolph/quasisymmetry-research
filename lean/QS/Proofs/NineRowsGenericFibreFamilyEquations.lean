module

public import QS.Proofs.NineRowsGenericFibreFamily
import Mathlib.Tactic.FinCases

/-! The fourteen corrected equations as polynomial functions of the five
weighted coordinates. Their common zero condition commutes with any
homomorphism of rational algebras, including quotients and projections. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert TStar TStar.Grading
noncomputable section

def familySlots {A : Type} [CommRing A] (σ : ℂ →+* A) (k : Constants ℂ)
    (p : Fin 3 → A) (v : Fin 5 → A) (j : ℕ) : A :=
  if h : j<7 then ![p 0,p 1,p 2,v 0,v 1,v 2,v 3] ⟨j,h⟩ else σ (profileAt k j)

def equation {A : Type} [CommRing A] [Algebra ℚ A] (σ : ℂ →+* A) (k : Constants ℂ)
    (p : Fin 3 → A) (s z : A) (v : Fin 5 → A) : Fin 9 ⊕ Fin 5 → A
  | .inl i => familyRow i (familySlots σ k p v) z (v 4)
  | .inr l => dividedRow l (familySlots σ k p v) (familyParams σ k v (p 1) (p 2) s z) s (v 4)

theorem equation_map {A B : Type} [CommRing A] [CommRing B] [Algebra ℚ A] [Algebra ℚ B] (f : A →+* B)
    (σ : ℂ →+* A) (k : Constants ℂ) (p : Fin 3 → A) (s z : A) (v : Fin 5 → A) (i : Fin 9 ⊕ Fin 5) :
    f (equation σ k p s z v i) = equation (f.comp σ) k (f ∘ p) (f s) (f z) (f ∘ v) i := by
  have hq (r : ℚ) : f (algebraMap ℚ A r) = algebraMap ℚ B r :=
    DFunLike.congr_fun (Subsingleton.elim (f.comp (algebraMap ℚ A)) (algebraMap ℚ B)) r
  have hx : f ∘ familySlots σ k p v = familySlots (f.comp σ) k (f ∘ p) (f ∘ v) := by
    funext j
    by_cases hj : j<7
    · suffices ∀ j : Fin 7, f (familySlots σ k p v j) = familySlots (f.comp σ) k (f ∘ p) (f ∘ v) j from this ⟨j,hj⟩
      intro j; fin_cases j <;> rfl
    · simp [Function.comp_apply,familySlots,hj]
  have hy : f ∘ familyParams σ k v (p 1) (p 2) s z =
      familyParams (f.comp σ) k (f ∘ v) (f (p 1)) (f (p 2)) (f s) (f z) := by
    funext j
    by_cases hj : j<8
    · suffices ∀ j : Fin 8, f (familyParams σ k v (p 1) (p 2) s z j) =
          familyParams (f.comp σ) k (f ∘ v) (f (p 1)) (f (p 2)) (f s) (f z) j from this ⟨j,hj⟩
      intro j
      fin_cases j <;> first | rfl | (change f (_*(_-4)*s) = _; rw [map_mul,map_mul,map_sub,map_ofNat,hq]; rfl)
    · simp [Function.comp_apply,familyParams,hj]
  cases i with
  | inl i => rw [equation,familyRow_map,hx]; rfl
  | inr l => rw [equation,map_divided,hx,hy]; rfl

theorem family_slots_agree {A : Type} [CommRing A] (σ : ℂ →+* A) (k : Constants ℂ)
    (p : Fin 3 → A) (v : Fin 5 → A) : rawInput σ k p v = familySlots σ k p (velocities v) := rfl

theorem family_slots_top {A : Type} [CommRing A] [Algebra ℚ A] (σ : ℂ →+* A) (k : Constants ℂ)
    (p : Fin 3 → A) (h0 : p 0=1) (s z : A) (v : Fin 5 → A) (i : Fin 7) :
    familySlots σ k p v i = topSlot (familyParams σ k v (p 1) (p 2) s z) i := by
  fin_cases i <;> first | exact h0 | rfl

theorem h_times_correction {A : Type} [CommRing A] [Algebra ℚ A] (σ : ℂ →+* A) (k : Constants ℂ)
    (p : Fin 3 → A) (h0 : p 0=1) (s z : A) (hinv : s*(p 1*p 2)=1) (v : Fin 5 → A)
    (hr : ∀ i : Fin 9, equation σ k p s z v (.inl i)=0) (l : Fin 5) :
    v 4 * equation σ k p s z v (.inr l) = 0 := by
  let x := familySlots σ k p v
  let y := familyParams σ k v (p 1) (p 2) s z
  have h : ∀ i, familyRow i x (y 7) (v 4) = 0 := hr
  change v 4 * dividedRow l x y s (v 4) = 0
  rw [divided_identity l x y s (v 4) hinv (family_slots_top σ k p h0 s z v) (params_omega _ _ _ _ _ _ _ hinv)]
  simp [h]

theorem equations_of_regular_h {A : Type} [CommRing A] [Algebra ℚ A] [NoZeroDivisors A]
    (σ : ℂ →+* A) (k : Constants ℂ) (p : Fin 3 → A) (h0 : p 0=1) (s z : A) (hinv : s*(p 1*p 2)=1)
    (v : Fin 5 → A) (hv : v 4≠0) (hr : ∀ i : Fin 9, equation σ k p s z v (.inl i)=0) :
    ∀ j, equation σ k p s z v j=0 := by
  rintro (i|l)
  · exact hr i
  · exact (mul_eq_zero.mp (h_times_correction σ k p h0 s z hinv v hr l)).resolve_left hv

theorem equations_closed {A : Type} [CommRing A] [Algebra ℚ A] (σ : ℂ →+* A) (k : Constants ℂ)
    (d : Direction) (p : Fin 3 → A) (hp : ∀ j, p j = (dirNat d j : A)) (s : A) (hinv : s*(p 1*p 2)=1)
    (v : Fin 5 → A) (hr : ∀ j, equation σ k p s 0 v j = 0) :
    ∃ x : ℕ → A, (∀ i : Fin 5, x i = v i) ∧ ∀ f ∈ d.full, Cert.eval x f.2 = 0 := by
  have hz : p 0=1 := (hp 0).trans (by rw [show dirNat d 0=1 by cases d <;> rfl,Nat.cast_one])
  let x := familySlots σ k p v
  let y := familyParams σ k v (p 1) (p 2) s 0
  have h : correctedAt x y s (v 4) := ⟨fun i => hr (.inl i),fun l => hr (.inr l)⟩
  exact ⟨withH y (v 4),by intro j; fin_cases j <;> rfl,
    corrected_state d x y s (v 4) (family_slots_top σ k p hz s 0 v) (params_omega _ _ _ _ _ _ _ hinv)
      rfl (hp 1) (hp 2) hinv h⟩

end
end QS.NineRowsGenericFibreProof
