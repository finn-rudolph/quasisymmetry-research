module

public import QS.Proofs.MovingWallBranch
public import QS.Proofs.MovingWallFProjection
import Mathlib.Tactic.FieldSimp

namespace QS.TStar.MovingWall.F
open IntegerPolynomialIdentity

private def axes : Fin 3 → Fin 4 := ![0,1,3]
private noncomputable def field : Fin 3 → Expr 3 := ![speed0,speed1,speed2]
private noncomputable def witnesses : Fin 3 → Expr 4 := ![speedWitness0,speedWitness1,speedWitness2]
private def dyFactor : Expr 3 := (Expr.var 2).sub (.lit 1)
private noncomputable def rate := den.mul dyFactor

private theorem denom_ne {K : Type} [Field K] [CharZero K] (x : Fin 3 → K)
    (hb : Transcendental ℤ (x 0)) (hy : x 2-1 ≠ 0) (d : Expr 3) (k : ℕ)
    (c : Expr 1) (hc : c.eval ![(2 : ℤ)] ≠ 0)
    (ht : (d.sub ((c.subst ![.var 0]).mul (dyFactor.pow k))).test = true) : d.eval x ≠ 0 := by
  apply parameter_factor_ne 0 x hb d c _ hc _ ht
  simpa [dyFactor,Expr.eval_pow,Expr.eval_sub,Expr.eval] using pow_ne_zero k hy

private noncomputable def atYTwo (d : Expr 3) : Expr 1 := d.subst ![.var 0,.lit 0,.lit 2]

/-- The normalized X-derivative of X^k p/d. The expression records its
equality to X^(k-1) n/t after denominators have been multiplied out. -/
private noncomputable def derivativeRelation (k : ℕ) (p d n t : Expr 3) :=
  (n.mul ((d.pow 2).mul rate)).sub
    (t.mul (((((Expr.lit k).mul p).mul d).mul rate).add
      (((p.deriv field).mul d).sub (p.mul (d.deriv field)))))

private theorem weighted_step {K : Type} [Field K] [CharZero K] (E : Derivation ℤ K K)
    (x : Fin 3 → K) (hv : ∀ i, (den.eval x • E) (x i) = (field i).eval x)
    (hr : rate.eval x ≠ 0) (k : ℕ) (p d n t : Expr 3) (hd : d.eval x ≠ 0) (ht : t.eval x ≠ 0)
    (h : (derivativeRelation k p d n t).test = true) :
    let T := (x 2-1)⁻¹ • E
    n.eval x/t.eval x = (k : K)*(p.eval x/d.eval x) + T (p.eval x/d.eval x) := by
  let T := (x 2-1)⁻¹ • E
  have hy : x 2-1 ≠ 0 := right_ne_zero_of_mul (show den.eval x*(x 2-1) ≠ 0 by
    simpa only [rate,dyFactor,Expr.eval_sub,Expr.eval,Int.cast_one] using hr)
  have diff (f : Expr 3) : (f.deriv field).eval x = rate.eval x * T (f.eval x) := by
    rw [Expr.eval_deriv _ _ _ hv]
    simp only [T,smul_apply,smul_eq_mul,rate,dyFactor,Expr.eval_sub,Expr.eval,Int.cast_one]
    field_simp
  have e := Expr.test_sound h x
  simp only [derivativeRelation,Expr.eval_sub,Expr.eval_pow,Expr.eval,Int.cast_natCast,diff] at e
  change _ = _ + T _
  rw [T.leibniz_div,smul_eq_mul,smul_eq_mul]
  field_simp [hd,ht]
  apply mul_left_cancel₀ hr
  linear_combination e

/-- A normalized quadratic profile is A+B w+C w² where T w=-w for w=1/X.
The three weighted X-derivatives therefore annihilate it. -/
public theorem impossible {K : Type} [Field K] [CharZero K] (E : Derivation ℤ K K)
    (z : Fin 4 → K) (q : K) (h : OpenChart E z q) (hb : Transcendental ℤ (z 0))
    (hf : fFactor.eval z = 0) (hdb : E (z 0) ≠ 0) (hy : z 3-1 ≠ 0)
    (a b c w : K) (ha : E a = 0) (hB : E b = 0) (hc : E c = 0)
    (hw : E w = -w*(z 3-1)) (hq : q = a+b*w+c*w^2) : False := by
  let x := z ∘ axes
  let D := den.eval x • E
  let T := (x 2-1)⁻¹ • E
  have hv : ∀ i, D (x i) = (field i).eval x :=
    restrict_motion E z q h hb axes den field fFactor witnesses hf (by decide +kernel)
  have hd := denom_ne x hb hy den 0 (atYTwo den) (by decide +kernel) (by decide +kernel)
  have h0 := denom_ne x hb hy divisor0 0 (atYTwo divisor0) (by decide +kernel) (by decide +kernel)
  have h1 := denom_ne x hb hy divisor1 1 (atYTwo divisor1) (by decide +kernel) (by decide +kernel)
  have h2 := denom_ne x hb hy divisor2 2 (atYTwo divisor2) (by decide +kernel) (by decide +kernel)
  have h3 := denom_ne x hb hy divisor3 3 (atYTwo divisor3) (by decide +kernel) (by decide +kernel)
  have hn := parameter_factor_ne 0 z hb MovingWall.den denB (.lit 1) (by decide +kernel)
    (by simp [Expr.eval]) (by decide +kernel)
  have H := Expr.eq_of_test
    ((profileNum.mul (lift3 axes divisor0)).sub (((Expr.lit 4).mul MovingWall.den).mul (lift3 axes num0)))
    (profileWitness.mul fFactor) (by decide +kernel) z
  simp only [Expr.eval_sub,Expr.eval,eval_lift3,Int.cast_ofNat,hf,mul_zero,←h.profile] at H
  have start : num0.eval x/divisor0.eval x = q := by
    apply (div_eq_iff h0).mpr
    apply mul_left_cancel₀ (mul_ne_zero (by norm_num : (4 : K) ≠ 0) hn)
    linear_combination -H
  have hr : rate.eval x ≠ 0 := by
    simpa only [rate,dyFactor,Expr.eval,Expr.eval_sub,Int.cast_one] using mul_ne_zero hd (show x 2-1 ≠ 0 from hy)
  have s1 := weighted_step E x hv hr 2 num0 divisor0 num1 divisor1 h0 h1 (by decide +kernel)
  have s2 := weighted_step E x hv hr 1 num1 divisor1 num2 divisor2 h1 h2 (by decide +kernel)
  have s3 := weighted_step E x hv hr 0 num2 divisor2 num3 divisor3 h2 h3 (by decide +kernel)
  have tw : T w = -w := by
    change (z 3-1)⁻¹*E w = -w
    rw [hw]; field_simp
  have hA : T a = 0 := by simp [T,smul_apply,smul_eq_mul,ha]
  have hB' : T b = 0 := by simp [T,smul_apply,smul_eq_mul,hB]
  have hC : T c = 0 := by simp [T,smul_apply,smul_eq_mul,hc]
  change _ = _ + T _ at s1 s2 s3
  rw [start,hq] at s1
  have v1 : num1.eval x/divisor1.eval x = 2*a+b*w := by
    simp only [map_add,T.leibniz,T.leibniz_pow,smul_eq_mul,nsmul_eq_mul,Nat.cast_ofNat,
      Nat.reduceSub,pow_one,hA,hB',hC,tw] at s1
    linear_combination s1
  rw [v1] at s2
  have dn : T (2 : K) = 0 := T.map_natCast 2
  have v2 : num2.eval x/divisor2.eval x = 2*a := by
    simp only [map_add,T.leibniz,smul_eq_mul,hA,hB',tw,dn,Nat.cast_one] at s2
    linear_combination s2
  rw [v2] at s3
  have e0 : eq0.eval x = 0 := by
    change num3.eval x = 0
    apply (div_eq_zero_iff.mp _).resolve_right h3
    simpa [T.leibniz,dn,hA] using s3
  have e1 := differentiated_zero D x field hv eq0 eq1 1 (by decide) e0 (by decide +kernel)
  have e2 := differentiated_zero D x field hv eq1 eq2 1 (by decide) e1 (by decide +kernel)
  have hl : x 1-2 ≠ 0 := by
    intro hl
    have he := Expr.eq_of_test speed0
      ((den.mul ((Expr.var 0).sub (.lit 4))).mul ((Expr.var 1).sub (.lit 2))) (by decide +kernel) x
    simp only [Expr.eval_sub,Expr.eval,Int.cast_ofNat,hl,mul_zero] at he
    exact hdb ((mul_eq_zero.mp ((hv 0).trans he)).resolve_left hd)
  apply projected_false x hb _ e0 e1 e2
  apply parameter_factor_ne 0 ![x 0,x 1] (show Transcendental ℤ (x 0) from hb) common (common.subst ![.var 0,.lit 3])
    (((Expr.var 1).sub (.lit 2)).pow 3) (by decide +kernel) _ (by decide +kernel)
  simpa only [Expr.eval_pow,Expr.eval_sub,Expr.eval,Int.cast_ofNat,Matrix.cons_val_one,
    Matrix.cons_val_zero] using pow_ne_zero 3 hl

end QS.TStar.MovingWall.F
