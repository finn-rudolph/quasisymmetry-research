module

public import QS.Proofs.NineRowsGenericFibreScaledImage
import Mathlib.Tactic.NormNum

/-! Identify the moving tangent at the fixed direction and pass the
first-layer pair to the finite row computation over the scaled split algebra. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert Cert.Place TStar TStar.Grading
noncomputable section

theorem scaled_base {A : Type} [CommRing A] (r H h : A) (hh : h=r^3*H) (a : A) :
    scaledTest r H h hh (algebraMap A _ a) =
      algebraMap _ (HSplit (A ⧸ faceIdeal r 21) (faceQuot r 21 H)) (faceQuot r 21 a) := by
  apply QuadraticAlgebra.ext
  · rfl
  · change faceQuot r 21 (r^3*0)=0; rw [mul_zero,map_zero]

theorem rawInput_hom {A B : Type} [CommRing A] [CommRing B] (f : A →+* B) (σ : ℂ →+* A) (k : Constants ℂ)
    (q : Fin 3 → A) (y : Fin 5 → A) : f ∘ rawInput σ k q y=rawInput (f.comp σ) k (f ∘ q) (f ∘ y) := by
  funext j; by_cases h : j<7
  · suffices H : ∀ j : Fin 7, f (rawInput σ k q y j)=rawInput (f.comp σ) k (f ∘ q) (f ∘ y) j from H ⟨j,h⟩
    intro j; fin_cases j <;> first | rfl | exact map_pow f _ 2
  · simp [rawInput,Function.comp_apply,h]

theorem tangent_fixed_congr {A : Type} [CommRing A] [Algebra ℚ A] (L X : ℕ → A)
    (h0 : L 0=X 0) (h1 : L 1=3) (h2 : L 2=5) (h8 : L 8=X 2) (h13 : L 13=X 7) (h16 : L 16=X 10) (j : Fin 3) :
    tangentFactors (ringOps A) L j=tangentFactors (ringOps A) (tangentFixed (ringOps A) X) j := by
  simp only [tangentFactors,h0,h1,h2,h8,h13,h16,tangentFixed,ringOps,map_ofNat]

theorem tangent_fixed_value {A B : Type} [CommRing A] [Algebra ℚ A] [CommRing B] [Algebra ℚ B]
    (f : A →+* B) (L : ℕ → A) (X : ℕ → B) (v e : A) (hg : X 6=0)
    (ht : ∀ j,tangentFactors (ringOps B) (f ∘ L) j=tangentFactors (ringOps B) (tangentFixed (ringOps B) X) j)
    (hv : tangentFactors (ringOps A) L 0*v=tangentFactors (ringOps A) L 1)
    (he : tangentFactors (ringOps A) L 0*e=tangentFactors (ringOps A) L 2) :
    f v=(withoutH (firstPivot 0)).qeval X ∧ f e=(withoutH (firstPivot 2)).qeval X := by
  let T := tangentFactors (ringOps B) (tangentFixed (ringOps B) X)
  have hmap (j : Fin 3) : f (tangentFactors (ringOps A) L j)=T j := (tangent_factors_map f L j).trans (ht j)
  have hden : T 0=algebraMap ℚ B 600 := by
    change algebraMap ℚ B 40*(algebraMap ℚ B 3*algebraMap ℚ B 5)=_
    rw [← map_mul,← map_mul]; norm_num
  have hinv : algebraMap ℚ B (1/600)*T 0=1 := by rw [hden,← map_mul,show (1/600:ℚ)*600=1 by norm_num,map_one]
  have hj (a : A) (j : Fin 3) (h : tangentFactors (ringOps A) L 0*a=tangentFactors (ringOps A) L j) :
      f a=algebraMap ℚ B (1/600)*T j := by
    rw [← hmap,← h,map_mul,hmap,← mul_assoc,hinv,one_mul]
  have h1 := first_base_value X hg 0
  have h2 := first_base_value X hg 1
  constructor
  · exact (hj v 1 hv).trans (by simpa using h1.symm)
  · exact (hj e 2 he).trans (by simpa using h2.symm)

theorem axial_finite_image {A B : Type} [CommRing A] [Algebra ℚ A] [CommRing B] [Algebra ℚ B]
    (f : A →+* B) (x y : ℕ → A) (v e : A) (i : Fin 9) (r Z H : B)
    (hz : f (x 0)=r^2*Z) (hh : f (x 1)=r^3*H) (hr : r^22=0) (hg : f (x 6)=0)
    (hv : f v=(withoutH (firstPivot 0)).qeval (f ∘ x)) (he : f e=(withoutH (firstPivot 2)).qeval (f ∘ x))
    (hy : ∀ j, j≠4 → j≠5 → j≠6 → f (y j)=fixedSlots (f ∘ x) .g135 j)
    (checks : rowCoefficientCheck .g135 i=true ∧ quadraticCheck .g135 i=true) :
    let X := f ∘ x
    let D := layerRead x y (x 0) v e i
    (f D.1,f D.2)=(algebraMap ℚ B (rowFactor .g135 i)*(rowResidual .g135 i).1.qeval X,
      algebraMap ℚ B (rowFactor .g135 i)*(rowResidual .g135 i).2.qeval X) := by
  let X := f ∘ x
  have hm := layerRead_map f x y (x 0) v e i
  dsimp only at hm ⊢
  refine hm.trans ?_
  unfold layerRead
  rw [layered_fixed X _ _ hg hv he]
  exact (divided_congr _ _ _ hy _ i).trans (nil_fixed_row .g135 X r Z H 21 hz hh hr (by decide) i checks)

end
end QS.NineRowsGenericFibreProof
