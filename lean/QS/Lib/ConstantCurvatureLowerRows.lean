module

public import QS.Lib.ConstantCurvatureRaw
public import QS.Lib.ChartExpressions

/-! The acceleration and trace rows vanish identically on the chart vector field.
Substitute its checked normalized jets of orders two and three at frame scale one. -/

@[expose] public section
namespace QS.TStar.FixedCurvature
open Cert Cert.ChartRowCert ChartCalc ChartRows

noncomputable section

private def invBase : Expr :=
  (((Expr.invVar 0).mul (.invVar 1)).mul (.invVar 2)).pow 4

private def jetExpr (p : CPoly) (d n : ℕ) : Expr :=
  (Expr.raw Expr.var 21 p d).mul (invBase.pow n)

private def normalizedExpr : Bool → ℕ → Expr
  | _, 0 => .rat 1
  | false, 1 => .var 4
  | true, 1 => .var 5
  | false, 2 => jetExpr ChartJet.r2 ChartJet.r2Den 1
  | true, 2 => jetExpr ChartJet.s2 ChartJet.s2Den 1
  | false, 3 => jetExpr ChartJet.r3 ChartJet.r3Den 2
  | true, 3 => jetExpr ChartJet.s3 ChartJet.s3Den 2
  | _, _ => .rat 0

private def lowerLetter : ℕ → Expr
  | 0 => .var 21
  | 1 => .rat 1
  | 2 => .invVar 0
  | 3 => .rat 1
  | 4 => .var 0
  | 5 => .var 3
  | 6 => ((Expr.var 3).mul (.invVar 0)).add (.var 7)
  | n+7 => if n < 13 then .var (n+8) else
    let j := n-13
    if j%2 = 0 then ((Expr.var 0).mul (.var 1)).mul (normalizedExpr false (j/2))
    else ((Expr.var 2).mul (.invVar 0)).mul (normalizedExpr true (j/2))

def lowerRow (trace : Bool) : CPoly := if trace then JetRows.W11 else JetRows.C3

private theorem lowerCheck (b : Bool) :
    (Expr.raw lowerLetter 28 (lowerRow b) 1).zeroCheck 65793 = true := by
  cases b <;> decide +kernel

theorem lower_raw_mem (k : Constants ℂ) (I : Ideal ChartRing) [I.IsPrime] (b : Bool) :
    eval (rawLetter k) (lowerRow b) ∈ I := by
  apply mem_prime_of_complex_points
  intro φ _
  let v := fun i => φ (chartVal k i)
  let env := fun i => if i < 21 then v i else Complex.I
  have ht : v 0 ≠ 0 := (isUnit_coord_t.map φ).ne_zero
  have hc : v 1 ≠ 0 := (isUnit_coord_c.map φ).ne_zero
  have hd : v 2 ≠ 0 := (isUnit_coord_d.map φ).ne_zero
  have hB : mono env 65793 ≠ 0 := by
    rw [mono_eq_prod_of_lt env (N := 3) (by decide +kernel)]
    norm_num [Finset.prod_range_succ,digit,env,ht,hc,hd]
  have evj (p : CPoly) (d n : ℕ) (z : ChartRing) (H : ChartJet.Packed k p d n z)
      (hdn : d ≠ 0) (hP : p.all (fun t => t.2 < 256^21) = true) :
      (jetExpr p d n).value env = φ z := by
    have ep := packed_point k φ H
    change eval v p = _ at ep
    rw [show ChartJet.B = 263172 from rfl, mon263172] at ep
    simp only [jetExpr,Expr.value,Expr.raw_value _ _ _ _ _ hP, invBase]
    change eval env p / d * (((env 0)⁻¹ * (env 1)⁻¹ * (env 2)⁻¹)^4)^n = _
    rw [eval_eq_of_bound env v 21 p (fun i hi => if_pos hi) hP,ep]
    simp only [env,if_pos (by decide : 0 < 21),if_pos (by decide : 1 < 21),if_pos (by decide : 2 < 21)]
    let b := v 0^4 * v 1^4 * v 2^4
    let bi := ((v 0)⁻¹ * (v 1)⁻¹ * (v 2)⁻¹)^4
    have hh : b * bi = 1 := by dsimp [b,bi]; field_simp
    change ↑d * b^n * φ z / ↑d * bi^n = _
    calc
      _ = ((d : ℂ)/d) * ((b * bi)^n) * φ z := by rw [mul_pow]; ring
      _ = _ := by rw [div_self (Nat.cast_ne_zero.mpr hdn),hh,one_pow,one_mul,one_mul]
  have jets (c : Bool) (n : ℕ) (hn : n < 4) :
      (normalizedExpr c n).value env = φ (ringJet k c n) := by
    cases c <;> interval_cases n
    · simp [normalizedExpr,ringJet,Expr.value,env,v,chartVal]
    · simp [normalizedExpr,ringJet,Expr.value,env,v,chartVal]
    · exact evj _ _ _ _ (ChartJet.packed_r2 k) (by decide +kernel) (by decide +kernel)
    · exact evj _ _ _ _ (ChartJet.packed_r3 k) (by decide +kernel) (by decide +kernel)
    · simp [normalizedExpr,ringJet,Expr.value,env,v,chartVal]
    · simp [normalizedExpr,ringJet,Expr.value,env,v,chartVal]
    · exact evj _ _ _ _ (ChartJet.packed_s2 k) (by decide +kernel) (by decide +kernel)
    · exact evj _ _ _ _ (ChartJet.packed_s3 k) (by decide +kernel) (by decide +kernel)
  have hz := Expr.value_zero_of_check env hB _ (lowerCheck b)
  have hp : (lowerRow b).all (fun t => t.2 < 256^28) = true := by cases b <;> decide +kernel
  rw [Expr.raw_value _ _ _ _ _ hp,Nat.cast_one,div_one] at hz
  change φ.toRingHom (eval _ _) = 0
  rw [map_eval]
  convert hz using 1
  apply eval_eq_of_bound _ _ 28 _ _ hp
  intro i hi
  change φ (rawLetter k i) = _
  rw [map_raw]
  interval_cases i <;> simp [lowerLetter,rawAt,Expr.value,div_eq_mul_inv] <;> simp [jets,env,v,div_eq_mul_inv]
end
end QS.TStar.FixedCurvature
