module

public import QS.Proofs.MovingWallBranch
public import QS.Proofs.MovingWallGProjection

namespace QS.TStar.MovingWall.G
open IntegerPolynomialIdentity

private def axes : Fin 3 → Fin 4 := ![0,1,2]
private noncomputable def field : Fin 3 → Expr 3 := ![speed0,speed1,speed2]
private noncomputable def witnesses : Fin 3 → Expr 4 := ![speedWitness0,speedWitness1,speedWitness2]

/-- On G, y is determined by the other three letters. The differential of G
on the original four-dimensional vector field supplies the first tangency
equation. Its next two derivatives use the restricted field. -/
public theorem impossible {K : Type} [Field K] [CharZero K] (E : Derivation ℤ K K)
    (z : Fin 4 → K) (q : K) (h : OpenChart E z q) (hb : Transcendental ℤ (z 0))
    (hg : gFactor.eval z = 0) : False := by
  let x := z ∘ axes
  let D := den.eval x • E
  have hv : ∀ i, D (x i) = (field i).eval x :=
    restrict_motion E z q h hb axes den field gFactor witnesses hg (by decide +kernel)
  let D4 := MovingWall.den.eval z • E
  have hv4 (i : Fin 4) : D4 (z i) = (velocities i).eval z := h.velocity i
  have tangent := Expr.eq_of_test
    (((lift1 tangentDen).mul (gFactor.deriv velocities)).sub ((lift1 tangentNum).mul (lift3 axes eq0)))
    (tangentWitness.mul gFactor) (by decide +kernel) z
  simp only [Expr.eval_sub,Expr.eval,eval_lift1,eval_lift3,Expr.eval_deriv D4 z velocities hv4,
    hg,map_zero,mul_zero,zero_sub,neg_eq_zero] at tangent
  have h0 : eq0.eval x = 0 := (mul_eq_zero.mp tangent).resolve_left (parameter_ne hb tangentNum (by decide +kernel))
  have h1 := differentiated_zero D x field hv eq0 eq1 2 (by decide) h0 (by decide +kernel)
  have h2 := differentiated_zero D x field hv eq1 eq2 2 (by decide) h1 (by decide +kernel)
  apply projected_false x hb _ h0 h1 h2
  apply parameter_factor_ne 0 ![x 0,x 1] (show Transcendental ℤ (x 0) from hb) common (common.subst ![.var 0,.lit 0]) (.lit 1)
    (by decide +kernel) (by simp [Expr.eval]) (by decide +kernel)

end QS.TStar.MovingWall.G
