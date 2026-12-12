module

public import QS.Proofs.NineRowsGenericFibreLifts
import Mathlib.Algebra.Polynomial.Coeff
import Mathlib.Algebra.Polynomial.Eval.Defs
import Mathlib.Tactic.FinCases

/-! The divided rows specialize to all five frozen corrected forms even
if the homogenizer is a zero divisor. Cancel the indeterminate over A
before evaluating it at the desired value. -/

@[expose] public section
namespace QS.NineRowsGenericFibreProof
open Cert TStar.Grading Polynomial
noncomputable section

def withH {A : Type} (y : ℕ → A) (h : A) (j : ℕ) := if j=4 then h else y j

private theorem dir_zero (d : Direction) : dirNat d 0 = 1 := by cases d <;> rfl

theorem dir_prod_ne (d : Direction) : directionProd d ≠ 0 := by cases d <;> decide +kernel

theorem dir_inv {A : Type} [CommRing A] [Algebra ℚ A] (d : Direction) :
    algebraMap ℚ A (directionProd d)⁻¹ * ((dirNat d 1 : A) * (dirNat d 2 : A)) = 1 := by
  have hp : algebraMap ℚ A (directionProd d) = (dirNat d 1 : A)*(dirNat d 2 : A) := by
    simp [directionProd]
  rw [← hp,← map_mul,inv_mul_cancel₀ (dir_prod_ne d),map_one]

theorem normalized_state {A : Type} [CommRing A] [Algebra ℚ A] (d : Direction) (i : Fin 9)
    (x y : ℕ → A) (h : A) (hs : ∀ j : Fin 7, x j = topSlot y j)
    (hc : y 5 = (dirNat d 1 : A)) (hd : y 6 = (dirNat d 2 : A)) :
    rowMultiplier i (algebraMap ℚ A (directionProd d)⁻¹) * familyRow i x 0 h =
      algebraMap ℚ A (correctionScale d)*(liftWeight i : A)*Cert.eval (withH y h) (d.fullAt i) := by
  let v := withH y h
  have hp (j : Fin 3) : x j = (dirNat d j : A) := by
    fin_cases j
    · change x 0 = (dirNat d 0 : A)
      rw [dir_zero,Nat.cast_one]
      exact hs 0
    · exact (hs 1).trans hc
    · exact (hs 2).trans hd
  have hv (j : Fin 4) : x (j.val+3) = v j := by
    fin_cases j
    exacts [hs 3,hs 4,hs 5,hs 6]
  have he := (stateArray_value d i x v hp hv (state_array_checks d i)).2
  change familyRow i x 0 h = _ at he
  rw [he,← mul_assoc]
  congr 1
  have H := congrArg (algebraMap ℚ A) (stateNormalizers d i)
  simpa only [stateNormalizer,rowMultiplier,map_mul,map_pow,map_intCast] using H

private theorem multiplied_state {A : Type} [CommRing A] [Algebra ℚ A] (d : Direction) (l : Fin 5)
    (x y : ℕ → A) (h : A) (hs : ∀ j : Fin 7, x j = topSlot y j)
    (ho : x 12 = 4+16*y 5*y 6*y 4) (hz : y 7 = 0)
    (hc : y 5 = (dirNat d 1 : A)) (hd : y 6 = (dirNat d 2 : A)) :
    h * dividedRow l x y (algebraMap ℚ A (directionProd d)⁻¹) h =
      h * (algebraMap ℚ A (correctionScale d)*(liftHead l : A)*Cert.eval (withH y h) (d.fullAt (9+l.val))) := by
  let v := withH y h
  let t := algebraMap ℚ A (correctionScale d)
  let s := algebraMap ℚ A (directionProd d)⁻¹
  have hsum := state_correction_sum d l v
  let f (p : CPoly × Fin 9) := Cert.eval v (d.fullAt p.2) * ((-(liftWeight p.2 : A))*Cert.eval v (atGZero p.1))
  have H : ((liftTerms l).map f).sum = -(Cert.eval v (d.fullAt (9+l.val))*((liftHead l : A)*h)) := by
    apply eq_neg_of_add_eq_zero_right
    exact hsum
  have hsum' : ((liftTerms l).map (fun p => (Cert.eval (boundaryInput y) p.1 * rowMultiplier p.2 s)*
        familyRow p.2 x (y 7) h)).sum = (-t)*((liftTerms l).map f).sum := by
    rw [← List.sum_map_mul_left]
    congr 1
    apply List.map_congr_left
    intro p hp
    have h0 := layer_at_zero y v hz (fun j => by simp [v,withH,show j.val≠4 by omega]) p.1 (layer_coeffs l p hp)
    rw [hz,mul_assoc,normalized_state d p.2 x y h hs hc hd,h0]
    dsimp only [f,t,v]; ring
  rw [divided_identity l x y _ h (by rw [hc,hd]; exact dir_inv d) hs ho,hsum',H]
  dsimp only [t,v]; ring

theorem divided_state {A : Type} [CommRing A] [Algebra ℚ A] (d : Direction) (l : Fin 5)
    (x y : ℕ → A) (h : A) (hs : ∀ j : Fin 7, x j = topSlot y j)
    (ho : x 12 = 4+16*y 5*y 6*y 4) (hz : y 7 = 0)
    (hc : y 5 = (dirNat d 1 : A)) (hd : y 6 = (dirNat d 2 : A)) :
    dividedRow l x y (algebraMap ℚ A (directionProd d)⁻¹) h =
      algebraMap ℚ A (correctionScale d)*(liftHead l : A)*Cert.eval (withH y h) (d.fullAt (9+l.val)) := by
  let c := Polynomial.C (R := A)
  let x' := c ∘ x
  let y' := c ∘ y
  have hs' (j : Fin 7) : x' j = topSlot y' j := by
    change c (x j) = _
    rw [hs]; fin_cases j <;> simp [topSlot,y',c,Matrix.cons_val]
  have ho' : x' 12 = 4+16*y' 5*y' 6*y' 4 := by simp only [x',y',Function.comp_apply,ho,map_add,map_mul,map_ofNat]
  have hz' : y' 7 = 0 := by simp [y',hz]
  have hc' : y' 5 = (dirNat d 1 : A[X]) := by simp [y',hc]
  have hd' : y' 6 = (dirNat d 2 : A[X]) := by simp [y',hd]
  have H := Polynomial.isRegular_X.left (multiplied_state d l x' y' X hs' ho' hz' hc' hd')
  let φ := Polynomial.evalRingHom h
  have hq (r : ℚ) : φ (algebraMap ℚ A[X] r) = algebraMap ℚ A r :=
    DFunLike.congr_fun (Subsingleton.elim (φ.comp (algebraMap ℚ A[X])) (algebraMap ℚ A)) r
  have hval (v : ℕ → A[X]) (p : CPoly) : φ (Cert.eval v p) = Cert.eval (φ ∘ v) p := by
    simp [Cert.eval,mono,map_list_sum,List.map_map,Function.comp_def]
  have he (v : ℕ → A) : φ ∘ (c ∘ v) = v := by funext j; simp [φ,c]
  have hh' : φ ∘ withH y' X = withH y h := by
    funext j; by_cases hj : j=4 <;> simp [φ,c,y',withH,hj]
  have H' := congrArg φ H
  rw [map_divided,show φ ∘ x' = x from he x,show φ ∘ y' = y from he y,hq,show φ X = h from eval_X,
    map_mul,map_mul,hq,map_intCast,hval,hh'] at H'
  exact H'

end
end QS.NineRowsGenericFibreProof
