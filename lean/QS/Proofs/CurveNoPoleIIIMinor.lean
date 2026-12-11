module

public import QS.Proofs.CurveNoPoleIIIIndicialRows
public import QS.Proofs.CurveNoPoleIIILeading
import QS.Lib.PolynomialSubstitution
import Mathlib.Tactic

/-! The indicial matrix is formed by evaluating the three first variations
on the three coordinate directions. Its determinant is eight times X₀³
times the third equation of the frozen exponent certificate. -/

@[expose] public section
namespace QS.CurveNoPoleIIIProof
open TStar Cert Cert.Data.M155Alt3FirstExponentClosing0 ChartCalc

namespace FirstRow
noncomputable section

private def omegaExpr : ChartCalc.Expr :=
  (ChartCalc.Expr.mul (.rat 10) (.pow (.var 26) 2)).add (.mul (.rat (-40)) (.pow (.var 24) 2))

private def pivotLetters (withOmega : Bool) (i : ℕ) : ChartCalc.Expr :=
  if i = 25 then .mul (.rat (-2)) (.var 24)
  else if withOmega && i == 36 then omegaExpr else .var i

private def direction (a : Fin 3) (i : ℕ) : ChartCalc.Expr :=
  if 27 ≤ i ∧ i < 30 then .rat (if i = 27+a.val then 1 else 0) else .var i

private def variation (r : FirstRow) :=
  r.polynomial.jet.c1.substitute (pivotLetters true)
private def entry (r : FirstRow) (i : Fin 3) := (r.variation).substitute (direction i)
private def applied (r : FirstRow) : ChartCalc.Expr :=
  (((r.entry 0).mul (.var 27)).add ((r.entry 1).mul (.var 28))).add ((r.entry 2).mul (.var 29))
private def difference (a b : ChartCalc.Expr) := a.add b.neg

private def determinant : ChartCalc.Expr :=
  let f (i j l : Fin 3) := ((c3.entry i).mul (w11.entry j)).mul (da.entry l)
  difference (((f 0 1 2).add (f 1 2 0)).add (f 2 0 1))
    (((f 0 2 1).add (f 1 0 2)).add (f 2 1 0))

private def omegaLeading : ChartCalc.Expr :=
  (ChartCalc.Expr.mul (.rat 2) (.pow (.var 24) 2)).mul (difference (.var 36) omegaExpr)
private def minorTarget : ChartCalc.Expr :=
  (ChartCalc.Expr.mul (.rat 8) (.pow (.var 24) 3)).mul (.raw .var 31 eq2 1)

private def same (a b : ChartCalc.Expr) := (difference a b).zeroCheck 0
private theorem same_values {a b : ChartCalc.Expr} (x : ℕ → ℂ) (h : same a b = true) :
    a.value x = b.value x := by
  have hz := ChartCalc.Expr.value_zero_of_check x (by simp [mono_zero] : mono x 0 ≠ 0) (difference a b) h
  change _ + -_ = 0 at hz
  exact eq_of_sub_eq_zero hz

private theorem fixed_subst (x : ℕ → ℂ) (z : ℕ → ChartCalc.Expr)
    (hz : ∀ i, (z i).value x = x i) (e : ChartCalc.Expr) :
    (e.substitute z).value x = e.value x := by
  induction e <;> simp_all [ChartCalc.Expr.substitute,ChartCalc.Expr.value]

private theorem pivot_fixed (x : ℕ → ℂ) (hM : x 25 = -2*x 24) (useOmega : Bool)
    (hω : useOmega = true → x 36 = omegaExpr.value x) (i : ℕ) :
    (pivotLetters useOmega i).value x = x i := by
  by_cases hm : i = 25
  · subst i; simp [pivotLetters,ChartCalc.Expr.value,hM]
  by_cases ho : i = 36
  · subst i; cases useOmega <;> simp [pivotLetters,ChartCalc.Expr.value,hω]
  · simp [pivotLetters,hm,ho,ChartCalc.Expr.value]

-- The kernel computes the constant coefficient from the full cleared C3 numerator.
set_option maxHeartbeats 16000000 in
private theorem omega_check :
    same (c3.polynomial.jet.c0.substitute (pivotLetters false)) omegaLeading = true := by decide +kernel

-- Each comparison substitutes three coordinate directions into a full cleared variation.
set_option maxHeartbeats 16000000 in
private theorem linear_check (r : FirstRow) : same r.variation r.applied = true := by
  cases r <;> decide +kernel

-- Expand all six determinant products and compare to the 48-term certified minor.
set_option maxHeartbeats 24000000 in
private theorem determinant_check : same determinant minorTarget = true := by decide +kernel

theorem minor_eq_zero {k : Constants ℂ} (g : RamifiedChart k) (hk : k.dl*k.hF ≠ 0) {d : ℕ}
    (hd : ¬g.n ∣ d) (hA : ∀ i, PowerSeries.SparseBelow g.n d (g.A i))
    (hnz : ∃ i, PowerSeries.coeff d (g.A i) ≠ 0) : Cert.eval (RegularExpr.env g d) eq2 = 0 := by
  let x := RegularExpr.env g d
  have hx : x 24 ≠ 0 := (show x 24 = (g.A 0).constantCoeff from
    (RegularExpr.env_head g d 0).trans (PowerSeries.coeff_zero_eq_constantCoeff_apply _)) ▸ g.unitX
  obtain ⟨hM,-,-⟩ := leading g hk d
  have vanish (r : FirstRow) :
      r.polynomial.jet.c0.value x = 0 ∧ r.polynomial.jet.c1.value x = 0 := by
    have hm := RegularExpr.model g hd hA r.polynomial
    exact ⟨hm.const_eq.trans (by rw [r.vanishing g,map_zero]),hm.coeff_eq.trans (by rw [r.vanishing g,map_zero])⟩
  have hω : x 36 = omegaExpr.value x := by
    have he := same_values x omega_check
    rw [fixed_subst x _ (pivot_fixed x hM false (by simp)),(vanish c3).1] at he
    change 0 = ((2 : ℚ) : ℂ)*x 24^2*(x 36 + -omegaExpr.value x) at he
    exact eq_of_sub_eq_zero ((mul_eq_zero.mp he.symm).resolve_left (mul_ne_zero (by norm_num) (pow_ne_zero _ hx)))
  have lin (r : FirstRow) :
      (r.entry 0).value x*x 27 + (r.entry 1).value x*x 28 + (r.entry 2).value x*x 29 = 0 := by
    have he := same_values x (linear_check r)
    unfold variation at he
    rw [fixed_subst x _ (pivot_fixed x hM true (fun _ => hω)),(vanish r).2] at he
    exact he.symm
  let A := fun i => (c3.entry i).value x
  let B := fun i => (w11.entry i).value x
  let C := fun i => (da.entry i).value x
  let det := A 0*B 1*C 2 + A 1*B 2*C 0 + A 2*B 0*C 1 -
    (A 0*B 2*C 1 + A 1*B 0*C 2 + A 2*B 1*C 0)
  have eA : A 0*x 27 + A 1*x 28 + A 2*x 29 = 0 := lin c3
  have eB : B 0*x 27 + B 1*x 28 + B 2*x 29 = 0 := lin w11
  have eC : C 0*x 27 + C 1*x 28 + C 2*x 29 = 0 := lin da
  obtain ⟨i,hi⟩ := hnz
  have hi' : x (27+i) ≠ 0 := by change RegularExpr.env g d (27+i) ≠ 0; rw [RegularExpr.env_first]; exact hi
  have hdet : det = 0 := by
    apply (mul_eq_zero.mp _).resolve_right hi'
    fin_cases i <;> dsimp only [det]
    · change _*x 27 = 0
      linear_combination (B 1*C 2-B 2*C 1)*eA + (A 2*C 1-A 1*C 2)*eB + (A 1*B 2-A 2*B 1)*eC
    · change _*x 28 = 0
      linear_combination (B 2*C 0-B 0*C 2)*eA + (A 0*C 2-A 2*C 0)*eB + (A 2*B 0-A 0*B 2)*eC
    · change _*x 29 = 0
      linear_combination (B 0*C 1-B 1*C 0)*eA + (A 1*C 0-A 0*C 1)*eB + (A 0*B 1-A 1*B 0)*eC
  have he := same_values x determinant_check
  change det = ((8 : ℚ) : ℂ)*x 24^3*(ChartCalc.Expr.raw .var 31 eq2 1).value x at he
  rw [ChartCalc.Expr.raw_value x .var 31 eq2 1 (by decide +kernel),hdet] at he
  simpa only [ChartCalc.Expr.value,Nat.cast_one,div_one] using
    (mul_eq_zero.mp he.symm).resolve_left (mul_ne_zero (by norm_num) (pow_ne_zero _ hx))

end
end FirstRow
end QS.CurveNoPoleIIIProof
