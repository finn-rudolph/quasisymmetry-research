module

public import QS.Lib.CollisionPivotJacobian
import Mathlib.Tactic.FinCases
import Mathlib.RingTheory.PowerSeries.Inverse

public section
namespace QS.TStar.Grading
open MvPolynomial

@[expose] def mapCorrection {R S : Type*} (f : R → S) (p : FirstCorrection R) : FirstCorrection S :=
  ⟨f p.v0,f p.v1,f p.e0,f p.e1,f p.s0,f p.s1⟩

@[expose] noncomputable def layerPart {R : Type} [CommRing R] (c : ℂ →+* R)
    (k : Constants ℂ) (q : Fin 3 → ℂ) (z : R) (p : FirstCorrection R) (i : Fin 24) (imag : Bool) : R :=
  let a := firstLayer c k q z p i
  if imag then a.im else a.re

theorem layerPart_eq {R : Type} [CommRing R] (c : ℂ →+* R) (k : Constants ℂ)
    (q : Fin 3 → ℂ) (z : R) (p : FirstCorrection R) (i : Fin 24) (imag : Bool) :
    layerPart c k q z p i imag =
      ∑ j, eval (pivotBase c (splitRoot c k q z)) (pderiv j (rowComponent c k q z i imag)) *
        correctionDirection p 1 j := by
  have H := congrArg TrivSqZeroExt.snd (liftedRow_jet c k q z p i imag)
  cases imag <;> exact H

theorem isPivot_iff_firstLayer {R : Type} [CommRing R] [Algebra ℚ R] (c : ℂ →+* R)
    (hv : QS.VelocityBoundary) (k : Constants ℂ) (hk : k.dl*k.hF ≠ 0)
    (q : Fin 3 → ℂ) (hq : ∀ j, q j ≠ 0) (z : R) (p : FirstCorrection R) :
    IsPivotCorrection c k q z p ↔ ∀ (j : Fin 3) (imag : Bool), layerPart c k q z p ⟨3*j.val,by omega⟩ imag = 0 := by
  constructor
  · intro h j imag
    rcases h j with ⟨_,_,h⟩
    unfold layerPart
    rw [h]; cases imag <;> rfl
  · intro h j
    let i : Fin 9 := ⟨3*j.val,by omega⟩
    have hh (im : Bool) := congrArg TrivSqZeroExt.fst (liftedRow_jet c k q z p (nineIndex i) im)
    simp only [pivotBase_top c k q z hv hk hq] at hh
    simp only [PowerSeries.coeff_zero_eq_constantCoeff_apply]
    exact ⟨hh false,hh true,QuadraticAlgebra.ext (h j false) (h j true)⟩

private theorem rowComponent_map {R S : Type} [CommRing R] [CommRing S] (f : R →+* S)
    (c : ℂ →+* R) (k : Constants ℂ) (q : Fin 3 → ℂ) (z : R) (i : Fin 24) (imag : Bool) :
    map f (rowComponent c k q z i imag) = rowComponent (f.comp c) k q (f z) i imag := by
  have h := eval_rowComponent ((C : S →+* MvPolynomial (Fin 7) S).comp f) c k q z i imag X
  rw [map_eq_eval₂Hom_C_comp]
  exact h

private theorem base_map {R S : Type} [CommRing R] [CommRing S] (f : R →+* S)
    (c : ℂ →+* R) (k : Constants ℂ) (q : Fin 3 → ℂ) (z : R) :
    f ∘ pivotBase c (splitRoot c k q z) = pivotBase (f.comp c) (splitRoot (f.comp c) k q (f z)) := by
  funext j
  fin_cases j <;> simp [pivotBase,splitRoot,Matrix.cons_val,Function.comp_def,map_mul,map_pow]

private theorem jacEntry_map {R S : Type} [CommRing R] [CommRing S] (f : R →+* S)
    (c : ℂ →+* R) (k : Constants ℂ) (q : Fin 3 → ℂ) (z : R) (i : Fin 24) (im : Bool) (j : Fin 7) :
    f (eval (pivotBase c (splitRoot c k q z)) (pderiv j (rowComponent c k q z i im))) =
    eval (pivotBase (f.comp c) (splitRoot (f.comp c) k q (f z))) (pderiv j (rowComponent (f.comp c) k q (f z) i im)) := by
  rw [map_eval,base_map,← pderiv_map,rowComponent_map]

theorem pivotMatrix_map {R S : Type} [CommRing R] [CommRing S] (f : R →+* S)
    (c : ℂ →+* R) (k : Constants ℂ) (q : Fin 3 → ℂ) (z : R) :
    f.mapMatrix (pivotMatrix c k q z) = pivotMatrix (f.comp c) k q (f z) :=
  Matrix.ext fun _ _ => jacEntry_map f c k q z _ _ _

theorem layerPart_map {R S : Type} [CommRing R] [CommRing S] (f : R →+* S)
    (c : ℂ →+* R) (k : Constants ℂ) (q : Fin 3 → ℂ) (z : R) (p : FirstCorrection R) (i : Fin 24) (im : Bool) :
    f (layerPart c k q z p i im) = layerPart (f.comp c) k q (f z) (mapCorrection f p) i im := by
  rw [layerPart_eq,layerPart_eq,map_sum]
  apply Finset.sum_congr rfl
  intro j _
  rw [map_mul,jacEntry_map]
  congr 1
  fin_cases j <;> first | rfl | exact map_one _

theorem formalPivotMatrix_unit (hv : QS.VelocityBoundary) (k : Constants ℂ) (hk : k.dl*k.hF ≠ 0)
    (q : Fin 3 → ℂ) (hq : ∀ j, q j ≠ 0) :
    IsUnit (pivotMatrix PowerSeries.C k q PowerSeries.X) := by
  rw [Matrix.isUnit_iff_isUnit_det,PowerSeries.isUnit_iff_constantCoeff]
  rw [pivot_det_specialization _ _ _ _ _ hv hk hq (by simp [splitRoot]) (by simp)]
  norm_num

end QS.TStar.Grading
