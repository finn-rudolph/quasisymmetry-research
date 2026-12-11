module

public import QS.Data.MovingWallFProjection
public import QS.Lib.PolynomialChartSpecialization
import Mathlib.Tactic.Ring

namespace QS.TStar.MovingWall.F
open IntegerPolynomialIdentity

private noncomputable def projected (p : List (List ℤ)) : Expr 3 := Expr.dense2 (.var 0) (.var 1) p
private noncomputable def g : Expr 3 := common.subst ![.var 0,.var 1]

private noncomputable def projection (u v j : Expr 3) (p : List (List ℤ)) : Expr 3 :=
  ((u.mul eq0).add (v.mul j)).sub (g.mul (projected p))

private theorem firstCheck : (projection left1 right1 eq1 proj1).test = true := by decide +kernel
private theorem secondCheck : (projection left2 right2 eq2 proj2).test = true := by decide +kernel

/-- The integer Bézout identities for eliminating the third chart variable,
followed by coprimality on the degree-preserving fiber b=2. -/
public theorem projected_false {K : Type} [Field K] [CharZero K] (x : Fin 3 → K)
    (hb : Transcendental ℤ (x 0)) (hg : common.eval ![x 0,x 1] ≠ 0)
    (h0 : eq0.eval x = 0) (h1 : eq1.eval x = 0) (h2 : eq2.eval x = 0) : False := by
  have drop (u v j : Expr 3) (p : List (List ℤ)) (hj : j.eval x = 0)
      (ht : (projection u v j p).test = true) : (projected p).eval x = 0 := by
    have h := Expr.test_sound ht x
    simp only [projection,Expr.eval_sub,Expr.eval,h0,hj,mul_zero,add_zero,zero_sub,neg_eq_zero] at h
    apply (mul_eq_zero.mp h).resolve_left
    rw [g,Expr.eval_subst]
    convert hg using 2
    congr 1; funext i; fin_cases i <;> rfl
  apply exclude_common_root x (.var 0) (.var 1) proj1 proj2 101 1000
    (by unfold coprimeFiber; decide +kernel) (by decide +kernel) hb
    (drop _ _ _ _ h1 firstCheck) (drop _ _ _ _ h2 secondCheck) (by decide +kernel)

end QS.TStar.MovingWall.F
