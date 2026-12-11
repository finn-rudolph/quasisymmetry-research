module

public import QS.Proofs.MovingWallOpenChart

/-! Restrict the open-chart polynomial vector field to either graph. A
polynomial multiple of the graph equation records each velocity identity. -/

@[expose] public section
namespace QS.TStar.MovingWall
open IntegerPolynomialIdentity

def lift3 (idx : Fin 3 → Fin 4) (f : Expr 3) := f.subst fun i => .var (idx i)
def lift1 (f : Expr 1) : Expr 4 := f.subst ![.var 0]

theorem eval_lift3 {K : Type} [CommRing K] (idx : Fin 3 → Fin 4) (f : Expr 3) (z : Fin 4 → K) :
    (lift3 idx f).eval z = f.eval (z ∘ idx) := Expr.eval_subst _ _ _
theorem eval_lift1 {K : Type} [CommRing K] (f : Expr 1) (z : Fin 4 → K) :
    (lift1 f).eval z = f.eval ![z 0] := by
  rw [lift1,Expr.eval_subst]
  congr 1; funext i; fin_cases i; rfl

def velocityRelation (idx : Fin 3 → Fin 4) (d : Expr 3) (v : Fin 3 → Expr 3)
    (f : Expr 4) (w : Fin 3 → Expr 4) (i : Fin 3) :=
  (((lift3 idx d).mul (velocities (idx i))).sub (den.mul (lift3 idx (v i)))).sub (f.mul (w i))

theorem restrict_motion {K : Type} [Field K] [CharZero K] (E : Derivation ℤ K K)
    (z : Fin 4 → K) (q : K) (h : OpenChart E z q) (hb : Transcendental ℤ (z 0))
    (idx : Fin 3 → Fin 4) (d : Expr 3) (v : Fin 3 → Expr 3) (f : Expr 4) (w : Fin 3 → Expr 4)
    (hf : f.eval z = 0) (ht : ∀ i, (velocityRelation idx d v f w i).test = true) :
    let x := z ∘ idx
    ∀ i, (d.eval x • E) (x i) = (v i).eval x := by
  have hn := parameter_factor_ne 0 z hb den denB (.lit 1) (by decide +kernel)
    (by simp [Expr.eval]) (by decide +kernel)
  dsimp only
  intro i
  have eq := Expr.test_sound (ht i) z
  simp only [velocityRelation,Expr.eval_sub,Expr.eval,eval_lift3,hf,zero_mul,sub_zero,←h.velocity] at eq
  apply mul_left_cancel₀ hn
  change den.eval z * (d.eval (z ∘ idx)* E (z (idx i))) = _
  linear_combination eq

theorem differentiated_zero {K : Type} [Field K] [CharZero K] (D : Derivation ℤ K K)
    (x : Fin 3 → K) (v : Fin 3 → Expr 3) (hv : ∀ i, D (x i) = (v i).eval x)
    (p r : Expr 3) (c : ℕ) (hc : c ≠ 0) (h : p.eval x = 0)
    (ht : ((p.deriv v).sub ((.lit c : Expr 3).mul r)).test = true) : r.eval x = 0 := by
  have eq := Expr.eq_of_test _ _ ht x
  rw [Expr.eval_deriv D x v hv,h,map_zero] at eq
  apply (mul_eq_zero.mp eq.symm).resolve_left
  change ((c : ℤ) : K) ≠ 0
  exact_mod_cast hc

end QS.TStar.MovingWall
