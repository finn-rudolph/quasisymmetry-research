module

public import QS.Lib.CollisionLiftPolynomial
public import QS.Lib.RadialVelocityBoundary
public import QS.Statements.VelocityBoundary
import Mathlib.Tactic.LinearCombination
import QS.Lib.VelocityFaceIdeals
import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.Tactic.FinCases

/-! The six affine equations of the bordered lift. -/

public section
namespace QS.TStar.Grading
open MvPolynomial

variable {R : Type} [CommRing R] (c : ℂ →+* R) (k : Constants ℂ) (q : Fin 3 → ℂ) (z : R)

@[expose] def pivotNine (n : Fin 6) : Fin 9 := ⟨3*(n.val/2), by omega⟩
@[expose] def pivotImag (n : Fin 6) : Bool := n.val % 2 == 1

@[expose] noncomputable def pivotMatrix : Matrix (Fin 6) (Fin 6) R := fun n j =>
  eval (pivotBase c (splitRoot c k q z))
    (pderiv j.castSucc (rowComponent c k q z (nineIndex (pivotNine n)) (pivotImag n)))

@[expose] noncomputable def pivotForcing (n : Fin 6) : R :=
  eval (pivotBase c (splitRoot c k q z))
    (pderiv 6 (rowComponent c k q z (nineIndex (pivotNine n)) (pivotImag n)))

theorem rowFamily_top [Algebra ℚ R] (hv : QS.VelocityBoundary) (hk : k.dl*k.hF ≠ 0)
    (hq : ∀ j, q j ≠ 0) (i : Fin 9) (t : Fin 7 → R) (h : t 6 = 0) :
    let A := QuadraticAlgebra R (t 4) (t 5)
    let inc := algebraMap R A
    rowFamily c k q z t (nineIndex i) =
      aeval ![1,(⟨0,1⟩ : A),⟨t 0,t 1⟩,⟨t 2,t 3⟩,
        inc (c (profileG k/(16*q 0*q 1*q 2)) * z^3)] (boundaryForm i) := by
  let A := QuadraticAlgebra R (t 4) (t 5)
  let inc := algebraMap R A
  let scalar := inc.comp c
  let unit := q 0 ^ unitExponent (nineIndex i) * q 1 * q 2
  have hn : unit ≠ 0 := mul_ne_zero (mul_ne_zero (zpow_ne_zero _ (hq 0)) (hq 1)) (hq 2)
  dsimp only [rowFamily]
  rw [h,map_zero,radial_top_formula _ hv k hk q hq,← mul_assoc,← map_mul,inv_mul_cancel₀ hn,map_one,one_mul]
  simp only [map_mul,map_pow,RingHom.comp_apply]

theorem pivotBase_top [Algebra ℚ R] (hv : QS.VelocityBoundary) (hk : k.dl*k.hF ≠ 0)
    (hq : ∀ j, q j ≠ 0) (i : Fin 9) (imag : Bool) :
    eval (pivotBase c (splitRoot c k q z)) (rowComponent c k q z (nineIndex i) imag) = 0 := by
  let U := splitRoot c k q z
  let G := c (profileG k/(16*q 0*q 1*q 2))*z^3
  let b := pivotBase c U
  let A := QuadraticAlgebra R (b 4) (b 5)
  let inc := algebraMap R A
  let x : ℕ → A := fun n => match n with
    | 0 => ⟨0,1⟩
    | 1 => ⟨U,-1⟩
    | 2 => ⟨-(c (1/2))*U,1⟩
    | _ => inc G
  have hu : 3*U = 4*G := by
    have hd : 3*(profileG k/(12*q 0*q 1*q 2)) = 4*(profileG k/(16*q 0*q 1*q 2)) := by
      field_simp [hq 0,hq 1,hq 2]; ring
    have H := congrArg c hd
    simp only [map_mul,map_ofNat] at H
    dsimp [U,splitRoot,G]
    rw [← mul_assoc,H,mul_assoc]
  have hhalf : 2*c (1/2) = 1 := by
    have H := congrArg c (show (2:ℂ)*(1/2)=1 by norm_num)
    simpa only [map_mul,map_ofNat,map_one] using H
  have h1 : 3*(x 0+x 1)-4*x 3 = 0 := by
    apply QuadraticAlgebra.ext
    · change 3*(0+U)+0*0*(1+(-1)) - (4*G+0*0*0) = 0
      linear_combination hu
    · change 3*(1+(-1))+0*(0+U)+U*0*(1+(-1)) - (4*0+0*G+U*0*0) = 0
      ring
  have h2 : 2*x 2-(x 0-x 1) = 0 := by
    apply QuadraticAlgebra.ext
    · change 2*(-c (1/2)*U)+0*0*1-(0-U) = 0
      linear_combination -U*hhalf
    · change 2*1+0*(-c (1/2)*U)+U*0*1-(1-(-1)) = 0
      ring
  have h3 : x 0*x 1 = 0 := by
    apply QuadraticAlgebra.ext
    · change 0*U+0*1*(-1) = (0:R)
      ring
    · change 0*(-1)+1*U+U*1*(-1) = 0
      ring
  have hs := faceOne_span x
  rw [h1,h2,h3] at hs
  have hm := Ideal.subset_span (Set.mem_range_self (f := fun j : Fin 9 =>
    aeval ![1,x 0,x 1,x 2,x 3] (boundaryForm j)) i)
  rw [hs] at hm
  have hz : aeval ![1,x 0,x 1,x 2,x 3] (boundaryForm i) = 0 := by simpa using hm
  have ht := rowFamily_top c k q z hv hk hq i b rfl
  change rowFamily c k q z b (nineIndex i) = aeval ![1,x 0,x 1,x 2,x 3] (boundaryForm i) at ht
  rw [hz] at ht
  rw [← eval₂_id]
  rw [eval_rowComponent]
  change (if imag then (rowFamily c k q z b (nineIndex i)).im else (rowFamily c k q z b (nineIndex i)).re) = 0
  rw [ht]; cases imag <;> rfl

private theorem pivotJet (p : FirstCorrection R) (n : Fin 6) :
    let i := nineIndex (pivotNine n)
    let a := liftedRow c k q z p i
    let P := rowComponent c k q z i (pivotImag n)
    firstJetHom R (if pivotImag n then a.im else a.re) =
    tangentPair (eval (pivotBase c (splitRoot c k q z)) P)
      (((pivotMatrix c k q z).mulVec (correctionVector p)) n + pivotForcing c k q z n) := by
  dsimp only
  rw [liftedRow_jet,Fin.sum_univ_castSucc]
  congr 2
  change _ * 1 = _
  rw [mul_one]
  rfl

theorem isPivot_iff_matrix [Algebra ℚ R] (hv : QS.VelocityBoundary) (hk : k.dl*k.hF ≠ 0)
    (hq : ∀ j, q j ≠ 0) (p : FirstCorrection R) :
    IsPivotCorrection c k q z p ↔ (pivotMatrix c k q z).mulVec (correctionVector p) =
      -pivotForcing c k q z := by
  let f := fun n => liftedRow c k q z p (nineIndex (pivotNine n))
  have H (n : Fin 6) := pivotJet c k q z p n
  simp only [pivotBase_top c k q z hv hk hq] at H
  constructor
  · intro hp
    funext n
    have hn := hp (⟨n.val/2, by omega⟩ : Fin 3)
    have hs := congrArg TrivSqZeroExt.snd (H n)
    have hzero : PowerSeries.coeff 1 (if pivotImag n then (f n).im else (f n).re) = 0 := by
      cases h : pivotImag n
      · exact congrArg QuadraticAlgebra.re hn.2.2
      · exact congrArg QuadraticAlgebra.im hn.2.2
    change PowerSeries.coeff 1 _ = _ + _ at hs
    change _ = -_
    exact eq_neg_of_add_eq_zero_left (hs.symm.trans hzero)
  · intro hm j
    let even : Fin 6 := ⟨2*j.val, by omega⟩
    let odd : Fin 6 := ⟨2*j.val+1, by omega⟩
    have he : pivotImag even = false := by simp [pivotImag,even]
    have ho : pivotImag odd = true := by simp [pivotImag,odd]
    have hi : pivotNine even = ⟨3*j.val, by omega⟩ := Fin.ext (by dsimp [pivotNine,even]; omega)
    have hi' : pivotNine odd = pivotNine even := Fin.ext (by dsimp [pivotNine,even,odd]; omega)
    have H' (n : Fin 6) : firstJetHom R (if pivotImag n then (f n).im else (f n).re) = 0 := by
      have hn := congrFun hm n
      change _ = -_ at hn
      change firstJetHom R _ = tangentPair 0 0
      simpa only [hn,neg_add_cancel] using H n
    have h₀ := H' even
    have h₁ := H' odd
    simp only [f,he,ho,hi',hi,Bool.false_eq_true,if_false,if_true] at h₀ h₁
    dsimp only [IsPivotCorrection]
    simp only [PowerSeries.coeff_zero_eq_constantCoeff_apply]
    exact ⟨congrArg TrivSqZeroExt.fst h₀,congrArg TrivSqZeroExt.fst h₁,
      QuadraticAlgebra.ext (congrArg TrivSqZeroExt.snd h₀) (congrArg TrivSqZeroExt.snd h₁)⟩

theorem existsUnique_of_pivot_unit [Algebra ℚ R] (hv : QS.VelocityBoundary) (hk : k.dl*k.hF ≠ 0)
    (hq : ∀ j, q j ≠ 0) (hJ : IsUnit (pivotMatrix c k q z)) :
    ∃! p, IsPivotCorrection c k q z p := by
  obtain ⟨J,hJ⟩ := hJ
  let b := -pivotForcing c k q z
  let v := (↑J⁻¹ : Matrix (Fin 6) (Fin 6) R).mulVec b
  have hv' : (pivotMatrix c k q z).mulVec v = b := by
    dsimp [v]; rw [← hJ,Matrix.mulVec_mulVec,Units.mul_inv,Matrix.one_mulVec]
  refine ⟨vectorCorrection v, (isPivot_iff_matrix c k q z hv hk hq _).mpr (by
    rw [correctionVector_vectorCorrection]; exact hv'), ?_⟩
  intro p hp
  have E := (isPivot_iff_matrix c k q z hv hk hq p).mp hp
  rw [← hJ] at E
  have h := congrArg ((↑J⁻¹ : Matrix (Fin 6) (Fin 6) R).mulVec) E
  rw [Matrix.mulVec_mulVec,Units.inv_mul,Matrix.one_mulVec] at h
  exact congrArg vectorCorrection h

end QS.TStar.Grading
