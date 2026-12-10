module

public import QS.Data.QZeroPencil
public import QS.Statements.QZeroJets
public import QS.Lib.ChartExpressions
public import Mathlib.Algebra.Polynomial.Roots
import QS.Lib.CertChart
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! Put z = K̄/K and write g = A K + B K̄ and ḡ = C K − A K̄.
C3 and H03 are homogeneous. W11 has two weights, tied by
δ = K² (C − 2 A z − B z²). Check the resulting univariate polynomials
against the three actual rows before using any of their coefficients. -/

@[expose] public section

namespace QS.QZeroPencil

open ChartCalc TStar Polynomial
open scoped Polynomial

noncomputable section

abbrev Coeffs := List (List (ℤ × List ℕ))

private def difference (p q : Expr) := p.add q.neg

private def D : Expr :=
  difference (difference (.var 4) (((Expr.rat 2).mul (.var 2)).mul (.var 1)))
    ((Expr.var 3).mul ((Expr.var 1).pow 2))

private def letter : ℕ → Expr
  | 0 | 1 => .rat 0
  | 5 => ((Expr.var 0).pow 2).mul D
  | i => .var i

private def rawLetter : ℕ → Expr
  | 0 => .var 6
  | 1 => .var 0
  | 2 => (Expr.var 1).mul (.var 0)
  | 3 => .invVar 0
  | 4 => (Expr.invVar 1).mul (.invVar 0)
  | 5 => (Expr.var 0).mul ((Expr.var 2).add ((Expr.var 3).mul (.var 1)))
  | 6 => (Expr.var 0).mul (difference (.var 4) ((Expr.var 2).mul (.var 1)))
  | i+7 => if i < 13 then .var (i+7) else .rat 0

private def termExpr (t : ℤ × List ℕ) : Expr :=
  t.2.foldr (fun j e => (letter j).mul e) (.rat t.1)

private def horner : Coeffs → Expr
  | [] => .rat 0
  | c :: cs => (Expr.sum (c.map termExpr)).add ((Expr.var 1).mul (horner cs))

private def raw (p : Cert.CPoly) (n : ℕ) := Expr.raw rawLetter 34 p n

private theorem checkC3 :
    (difference (raw JetRows.C3 JetRows.C3_den)
      (((Expr.var 0).pow 4).mul (horner C3))).zeroCheck 257 = true := by decide +kernel

private theorem checkH03 :
    (difference (((Expr.rat 24).mul ((Expr.var 1).pow 3)).mul (raw JetRows.H03 JetRows.H03_den))
      (((Expr.var 0).pow 3).mul (horner H03))).zeroCheck 257 = true := by decide +kernel

private theorem checkW11 :
    (difference (D.mul (raw JetRows.W11 JetRows.W11_den))
      (((Expr.var 6).mul ((Expr.var 0).pow 2)).mul (horner W11))).zeroCheck 257 = true := by decide +kernel

def coeffValue (v : ℕ → ℂ) (c : List (ℤ × List ℕ)) : ℂ :=
  (c.map fun t => (t.1 : ℂ) * (t.2.map v).prod).sum

def pencil (v : ℕ → ℂ) : Coeffs → ℂ[X]
  | [] => 0
  | c :: cs => Polynomial.C (coeffValue v c) + X * pencil v cs

private theorem term_value (x : ℕ → ℂ) (n : ℤ) (js : List ℕ) :
    (termExpr (n,js)).value x = (n : ℂ) * (js.map (fun j => (letter j).value x)).prod := by
  induction js with
  | nil => simp [termExpr, Expr.value]
  | cons j js ih =>
    change (letter j).value x * (termExpr (n,js)).value x = _
    rw [ih]
    simp [mul_left_comm]

private theorem horner_value (x : ℕ → ℂ) (cs : Coeffs) :
    (horner cs).value x = (pencil (fun j => (letter j).value x) cs).eval (x 1) := by
  induction cs with
  | nil => simp [horner,pencil,Expr.value]
  | cons c cs ih =>
    simp only [horner, Expr.value, Expr.sum_value, pencil, eval_add, eval_C, eval_mul, eval_X, ih]
    congr 1
    simp only [coeffValue,List.map_map,Function.comp_def]
    exact congrArg List.sum (List.map_congr_left fun t _ => term_value x t.1 t.2)

def values (A B C d : ℂ) (k : Constants ℂ) : ℕ → ℂ
  | 0 | 1 => 0
  | 2 => A
  | 3 => B
  | 4 => C
  | 5 => d
  | 6 => Complex.I
  | i => jetVal 0 0 0 0 (fun _ => 0) (fun _ => 0) k i

private def point (K z : ℂ) (v : ℕ → ℂ) : ℕ → ℂ
  | 0 => K
  | 1 => z
  | i => v i

theorem zero_rows {K z A B C d : ℂ} (k : Constants ℂ) (hK : K ≠ 0) (hz : z ≠ 0)
    (hd : K^2 * (C - 2*A*z - B*z^2) = d)
    (h : let x := jetVal K (z*K) (K*(A+B*z)) (K*(C-A*z)) (fun _ => 0) (fun _ => 0) k
         jetValue JetRows.C3 JetRows.C3_den x = 0 ∧ jetValue JetRows.H03 JetRows.H03_den x = 0 ∧
         jetValue JetRows.W11 JetRows.W11_den x = 0) :
    let v := values A B C d k
    (pencil v C3).eval z = 0 ∧ (pencil v H03).eval z = 0 ∧ (pencil v W11).eval z = 0 := by
  let v := values A B C d k
  let x := point K z v
  have hb : Cert.mono x 257 ≠ 0 := by
    rw [Cert.mono_eq_prod_of_lt x (N := 2) (by decide +kernel)]
    simpa [Finset.prod_range_succ, Cert.digit, x, point] using mul_ne_zero hK hz
  have hr : (fun j => (rawLetter j).value x) =
      jetVal K (z*K) (K*(A+B*z)) (K*(C-A*z)) (fun _ => 0) (fun _ => 0) k := by
    funext j
    match j with
    | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | _+20 =>
      simp [rawLetter,Expr.value,x,point,v,values,jetVal,difference,sub_eq_add_neg,mul_comm]
  have hv : (fun j => (letter j).value x) = v := by
    funext j
    match j with
    | 0 | 1 | 2 | 3 | 4 | 5 | _+6 =>
      simp [letter,Expr.value,x,point,v,values,D,difference,← hd,sub_eq_add_neg,mul_assoc]
  have rawEq (p den) (hp : p.all (fun t : ℤ × ℕ => t.2 < 256^34) = true) :
      (raw p den).value x = jetValue p den
        (jetVal K (z*K) (K*(A+B*z)) (K*(C-A*z)) (fun _ => 0) (fun _ => 0) k) := by
    rw [raw, Expr.raw_value _ _ _ _ _ hp, hr, jetValue]
  have hc := Expr.value_zero_of_check x hb _ checkC3
  have hh := Expr.value_zero_of_check x hb _ checkH03
  have hw := Expr.value_zero_of_check x hb _ checkW11
  obtain ⟨c, f, w⟩ := h
  simp only [difference,Expr.value,rawEq _ _ (by decide +kernel : JetRows.C3.all _ = true),
    c, zero_add, neg_eq_zero,horner_value,hv] at hc
  simp only [difference,Expr.value,rawEq _ _ (by decide +kernel : JetRows.H03.all _ = true),
    f, mul_zero, zero_add, neg_eq_zero,horner_value,hv] at hh
  simp only [difference,Expr.value,rawEq _ _ (by decide +kernel : JetRows.W11.all _ = true),
    w, mul_zero, zero_add, neg_eq_zero,horner_value,hv] at hw
  exact ⟨(mul_eq_zero.mp hc).resolve_left (pow_ne_zero _ hK),
    (mul_eq_zero.mp hh).resolve_left (pow_ne_zero _ hK),
    (mul_eq_zero.mp hw).resolve_left (mul_ne_zero Complex.I_ne_zero (pow_ne_zero _ hK))⟩


private theorem pencil_coeff (v : ℕ → ℂ) (cs : Coeffs) (i : ℕ) :
    (pencil v cs).coeff i = coeffValue v (cs[i]?.getD []) := by
  induction cs generalizing i with
  | nil => simp [pencil,coeffValue]
  | cons c cs ih =>
    cases i <;> simp [pencil,coeff_X_mul,ih]

/-- Only six coefficients of the three pencils enter. In particular a zero H03
pencil forces 4 ω_F = 17 whether or not ω_G vanishes. -/
theorem obstruction {A B C d : ℂ} (k : Constants ℂ) (hB : B ≠ 0) (hC : C ≠ 0)
    (hF : k.hF = A^2 + B*C)
    (hc : pencil (values A B C d k) C3 = 0) (hh : pencil (values A B C d k) H03 = 0)
    (hw : pencil (values A B C d k) W11 = 0) : False := by
  let v := values A B C d k
  have van {cs : Coeffs} (hp : pencil v cs = 0) (i : ℕ) : coeffValue v (cs[i]?.getD []) = 0 := by
    rw [← pencil_coeff, hp, coeff_zero]
  have c1 := van hc 1
  have c3 := van hc 3
  have f0 := van hh 0
  have f1 := van hh 1
  have f6 := van hh 6
  have w2 := van hw 2
  norm_num [C3, coeffValue, v, values, jetVal] at c1 c3
  norm_num [H03, coeffValue, v, values, jetVal] at f0 f1 f6
  norm_num [W11, coeffValue, v, values, jetVal] at w2
  have h1 : A*(k.omF-4) + k.omG*k.hF = 0 := by
    apply (mul_eq_zero.mp (show C * _ = 0 by linear_combination -c1)).resolve_left hC
  have h3 : A*(k.omF-4) - k.omG*k.hF = 0 := by
    apply (mul_eq_zero.mp (show B * _ = 0 by linear_combination c3)).resolve_left hB
  have F : 4*k.omF - 17 = 0 := by
    by_cases G : k.omG = 0
    · rw [G] at f1
      apply (mul_eq_zero.mp (show C^2 * _ = 0 by linear_combination f1)).resolve_left (pow_ne_zero _ hC)
    · have q : 4*A*k.omG + 4*k.omF - 17 = 0 := by
        apply (mul_eq_zero.mp (show C^3*k.omG * _ = 0 by linear_combination -f0)).resolve_left
          (mul_ne_zero (pow_ne_zero _ hC) G)
      have q' : 4*A*k.omG - 4*k.omF + 17 = 0 := by
        apply (mul_eq_zero.mp (show B^3*k.omG * _ = 0 by linear_combination f6)).resolve_left
          (mul_ne_zero (pow_ne_zero _ hB) G)
      linear_combination (q-q')/2
  have hA : A = 0 := by linear_combination 2*h1 + 2*h3 - A*F
  subst A
  have nonzero : 2*B*C*k.hF ≠ 0 := by simp [hF, hB, hC]
  exact nonzero (by linear_combination w2)

end
end QS.QZeroPencil
