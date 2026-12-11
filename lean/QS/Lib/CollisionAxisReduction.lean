module

public import QS.Lib.CollisionPositionWitness
import Mathlib.Tactic.FinCases

public section
namespace QS.TStar.Grading
open Cert.Place JetExpr

private theorem axisShape_axis (k : Constants ℂ) (q : Fin 3 → ℂ) (hq : ∀ j, q j ≠ 0)
    (hg : profileG k = 0) (i : Fin 24) :
    let x := jetLetters (RingHom.id ℂ) k q 1
    (centeredShape i).value x = (collisionC i : ℂ)*profileK k/(q 0^2*q 1*q 2) ∧
      (axisImagShape i).value x =
        (2*(collisionC i : ℂ)*q 0*(2*q 1-2*q 2-3*(k.lGG+k.omG^2))+
          (collisionKappa i : ℂ)*profileK k)/(q 0^2*q 1*q 2) := by
  constructor
  · rw [centeredShape_value]
    simp [Fin.sum_univ_succ,centeredCoefficient,hg,Matrix.cons_val]
  · simp only [axisImagShape,value_sum,List.map_cons,List.map_nil,List.sum_cons,List.sum_nil,
      JetExpr.value,inverseDen,value_sub,value_pow,jetLetters,RingHom.id_apply,one_pow,
      eq_ratCast]
    norm_num [inverseDen,value,value_pow,jetLetters,eq_ratCast]
    field_simp [hq 0,hq 1,hq 2]; ring

theorem axisCandidate_coordinates (k : Constants ℂ) (q : Fin 3 → ℂ) (hq : ∀ j, q j ≠ 0) (hg : profileG k = 0) :
    let p := jetCandidate (RingHom.id ℂ) k q 1
    let t := q 0
    let C := q 1
    let D := q 2
    let den := t^2*C*D
    let K := profileK k
    let W := k.lGG+k.omG^2
    p.s0 = -(9/56)*K/den ∧
      p.v0 = 2*(C+D)+k.omG/2*(C⁻¹-D⁻¹)+3/(20*t)*(C⁻¹+D⁻¹)+k.hF*k.omG/(10*t*C*D)+K/(126*den) ∧
      p.e0 = -2*D-k.omG/(2*C)-3/(40*t)*(C⁻¹+D⁻¹)-k.hF*k.omG/(20*t*C*D)-W/(8*t*C*D)-K/(252*den) := by
  let x := jetLetters (RingHom.id ℂ) k q 1
  have hz : x 0^0*x 7 = 0 := by simp [x,jetLetters,hg]
  have H (j : Fin 3) :=
    JetExpr.vanishes_sound x (jetLetters_units _ k q hq 1) _ _ (axisCoordinate_checked j) hz
  simp only [value_sub,sub_eq_zero] at H
  refine ⟨(H 2).trans ?_,(H 0).trans ?_,(H 1).trans ?_⟩
  all_goals
    norm_num [axisCoordinate,Matrix.cons_val,JetExpr.value_sum,JetExpr.value,JetExpr.value_pow,
      JetExpr.value_sub,x,jetLetters,inverseDen,eq_ratCast]
    field_simp [hq 0,hq 1,hq 2] <;> ring

theorem axisCandidate_residuals (k : Constants ℂ) (q : Fin 3 → ℂ) (hq : ∀ j, q j ≠ 0)
    (hg : profileG k = 0) (ha : AffineAt (RingHom.id ℂ) k q 1) (i : Fin 24) :
    let p := jetCandidate (RingHom.id ℂ) k q 1
    let r := firstLayer (RingHom.id ℂ) k q 1 p i
    let den := q 0^2*q 1*q 2
    r.re = (collisionC i : ℂ)*profileK k/den ∧
      r.im = (2*(collisionC i : ℂ)*q 0*(2*q 1-2*q 2-3*(k.lGG+k.omG^2))+
          (collisionKappa i : ℂ)*profileK k)/den := by
  let x := jetLetters (RingHom.id ℂ) k q 1
  have h0 : x 0^0*x 7 = 0 := by simp [x,jetLetters,hg]
  have hP := centered_candidate_shape (.id ℂ) k q hq 1 ha (by simp [hg]) i
  have hi := JetExpr.vanishes_sound x (jetLetters_units _ k q hq 1) _ _ (axisImag_checked i) h0
  rw [value_sub,sub_eq_zero] at hi
  have hs := axisShape_axis k q hq hg i
  constructor
  · simpa [splitRoot,hg,layerPart] using hP.trans hs.1
  · exact ((layer_of_candidate _ k q 1 ha i true).trans hi).trans hs.2

end QS.TStar.Grading
