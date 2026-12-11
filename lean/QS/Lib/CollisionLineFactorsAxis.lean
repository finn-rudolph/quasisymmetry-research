module

public import QS.Lib.CollisionFirstCoefficients
public import QS.Lib.CollisionCenteredReduction
import QS.Lib.CollisionAffineInput
import QS.Lib.CollisionPositionWitness
import QS.Proofs.VelocityBoundary
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/-! On the axis the frozen finite pivot candidate is an exact solution in
the power series ring. Keeping the radial variable gives the full common
imaginary factor, including its two different radial degrees. -/

public section
namespace QS.TStar.Grading.LineFactorProof
open Cert Cert.Place JetExpr
noncomputable section

abbrev includeC : ℂ →+* Series := PowerSeries.C
abbrev radial : Series := PowerSeries.X

@[expose] def axisFactor (k : Constants ℂ) (b d : ℂ) : Series :=
  includeC (4*(b-d))*radial^3 - includeC (6*(k.lGG+k.omG^2))*radial^4

private theorem axis_imag_value (k : Constants ℂ) (b d : ℂ) (hb : b ≠ 0) (hd : d ≠ 0)
    (hK : profileK k = 0) (i : Fin 24) :
    includeC (b*d)*(axisImagShape i).value (jetLetters includeC k ![1,b,d] radial) =
      includeC (collisionC i : ℂ)*axisFactor k b d := by
  have hr : algebraMap ℚ Series = includeC.comp (algebraMap ℚ ℂ) := Subsingleton.elim _ _
  have hb' : includeC b * includeC b⁻¹ = 1 := by rw [← map_mul,mul_inv_cancel₀ hb,map_one]
  have hd' : includeC d * includeC d⁻¹ = 1 := by rw [← map_mul,mul_inv_cancel₀ hd,map_one]
  calc
    _ = (includeC (collisionC i : ℂ)*axisFactor k b d) *
        (includeC b*includeC b⁻¹)*(includeC d*includeC d⁻¹) := by
      simp only [axisImagShape,value_sum,List.map_cons,List.map_nil,List.sum_cons,List.sum_nil,
        add_zero,JetExpr.value,inverseDen,value_sub,value_pow,jetLetters,Matrix.cons_val,hr,RingHom.comp_apply,
        eq_ratCast,inv_one,hK,map_zero,map_one,map_mul,map_add,map_sub,map_pow,map_ofNat,
        mul_zero,zero_mul,one_mul,mul_one,one_pow,axisFactor]
      norm_num
      simp only [map_ofNat]
      ring
    _ = _ := by rw [hb',hd',mul_one,mul_one]

theorem axis_series (k : Constants ℂ) (hk : k.dl = 1) (hh : k.hF ≠ 0)
    (b d : ℂ) (hb : b ≠ 0) (hd : d ≠ 0)
    (p : FirstCorrection Series) (hp : IsPivotCorrection includeC k ![1,b,d] radial p)
    (hg : profileG k = 0) (hK : profileK k = 0) :
    (∀ i : Fin 9, (lineLayer k ![1,b,d] p i).re = 0) ∧ p.s0 = 0 ∧
    ∀ i : Fin 9, (lineLayer k ![1,b,d] p i).im =
      includeC (collisionC (nineIndex i) : ℂ)*axisFactor k b d := by
  let q : Fin 3 → ℂ := ![1,b,d]
  have hq : ∀ j, q j ≠ 0 := by intro j; fin_cases j <;> first | exact one_ne_zero | exact hb | exact hd
  let x := jetLetters includeC k q radial
  have ha := frozen_affine_at includeC k hk q hq radial
  have h0 : x 0^0*x 7 = 0 := by simp [x,jetLetters,hg]
  have h10 : radial^10*includeC (profileG k) = 0 := by simp [hg]
  have hc := candidate_pivot includeC QS.VelocityBoundary.proof k (by rwa [hk,one_mul]) q hq radial ha h10
  obtain ⟨_,_,hu⟩ := collisionFormalPivot k hk hh q hq
  rw [(hu _ hp).trans (hu _ hc).symm]
  refine ⟨fun i => ?_,?_,fun i => ?_⟩
  · have H := centered_candidate_shape includeC k q hq radial ha h10 (nineIndex i)
    rw [centeredShape_value] at H
    simp [splitRoot,hg,hK,Fin.sum_univ_succ,centeredCoefficient,Matrix.cons_val] at H
    change includeC (b*d)*layerPart includeC k q radial (jetCandidate includeC k q radial) (nineIndex i) false = 0
    rw [H,mul_zero]
  · have H := JetExpr.vanishes_sound x (jetLetters_units _ k q hq radial) _ _ (axisCoordinate_checked 2) h0
    rw [value_sub,sub_eq_zero] at H
    apply H.trans
    simp [axisCoordinate,Matrix.cons_val,JetExpr.value,JetExpr.value_pow,jetLetters,x,hK]
  · have hi := JetExpr.vanishes_sound x (jetLetters_units _ k q hq radial) _ _ (axisImag_checked (nineIndex i)) h0
    rw [value_sub,sub_eq_zero] at hi
    change includeC (b*d)*layerPart includeC k q radial (jetCandidate includeC k q radial) (nineIndex i) true = _
    rw [layer_of_candidate _ k q radial ha,show (candidateLayer (nineIndex i) true).value _ = _ from hi]
    exact axis_imag_value k b d hb hd hK _

theorem axis_factor_order (k : Constants ℂ) :
    let v := includeC (collisionC (nineIndex 1) : ℂ)*axisFactor k 3 5
    (∀ n < 3, PowerSeries.coeff n v = 0) ∧ PowerSeries.coeff 3 v = 18 := by
  have h : collisionC (nineIndex 1) = -9/4 := by decide +kernel
  dsimp only
  rw [h]
  have coeff (n : ℕ) : PowerSeries.coeff n (includeC ((-9/4:ℚ):ℂ)*axisFactor k 3 5) =
      ((-9/4:ℚ):ℂ)*((if n = 3 then 4*(3-5) else 0) -
      (if n = 4 then 6*(k.lGG+k.omG^2) else 0)) := by
    rw [PowerSeries.coeff_C_mul,axisFactor,map_sub,PowerSeries.coeff_C_mul_X_pow,PowerSeries.coeff_C_mul_X_pow]
  constructor
  · intro n hn
    rw [coeff,if_neg (show n ≠ 3 by omega),if_neg (show n ≠ 4 by omega),sub_self,mul_zero]
  · rw [coeff]
    norm_num

end
end QS.TStar.Grading.LineFactorProof
