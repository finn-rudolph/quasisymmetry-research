module

public import QS.Proofs.ChartRowTransport
import QS.Proofs.AxisData_lemmas
import QS.Lib.CertChart
import QS.Proofs.Bridge_example
import Mathlib.Analysis.Calculus.ContDiff.Deriv
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! Transfer the four universal Laurent polynomial identities to genuine jets on the interval. -/

public section

namespace QS.ChartRows

open ChartCalc TStar
open scoped ContDiff

/-- The four finite polynomial identities use arbitrary independent complex coordinates.
The only possible denominators are the three chart units and the frame scale. -/
theorem row_polynomial_H03 (x : ℕ → ℂ) (h : Cert.mono x bias ≠ 0) : (identity 0).value x = 0 := sorry
theorem row_polynomial_W12 (x : ℕ → ℂ) (h : Cert.mono x bias ≠ 0) : (identity 1).value x = 0 := sorry
theorem row_polynomial_W21 (x : ℕ → ℂ) (h : Cert.mono x bias ≠ 0) : (identity 2).value x = 0 := sorry
theorem row_polynomial_H04 (x : ℕ → ℂ) (h : Cert.mono x bias ≠ 0) : (identity 3).value x = 0 := sorry

private noncomputable def pointVal (p : Coord → ℂ) (k : Constants ℂ) (K : ℂ) (j : ℕ) : ℂ :=
  if j = 24 then K else if j = 25 then Complex.I else alphabet p k j

private theorem letter_value (p : Coord → ℂ) (k : Constants ℂ) (K : ℂ) (j : ℕ) :
    (chartLetter j).value (pointVal p k K) = alphabet p k j := by
  unfold chartLetter
  split <;> simp_all [Expr.value, pointVal, alphabet]

private theorem q0_value (K Kb g : ℂ) (Q Qb Q₁ Qb₁ Q₂ Qb₂ : ℂ) (k : Constants ℂ)
    (h1 : K ≠ 0) (h2 : Kb ≠ 0) (b : Bool) :
    (q0 b).value (pointVal (chartPoint K Kb g Q Qb Q₁ Qb₁ Q₂ Qb₂) k K) = if b then Qb else Q := by
  cases b <;> simp [q0, Expr.value, pointVal, alphabet, chartPoint] <;> field_simp

private theorem raw_bound (j : Fin 4) :
    (![JetRows.H03, JetRows.W12, JetRows.W21, JetRows.H04] j).all (fun t => t.2 < 256 ^ 34) = true := by
  fin_cases j <;> decide +kernel

private theorem rawLetter_value {K Kb g gb : ℂ} {Q Qb : ℕ → ℂ}
    (k : Constants ℂ) (p : Coord → ℂ)
    (hp : p = chartPoint K Kb g (Q 0) (Qb 0) (Q 1) (Qb 1) (Q 2) (Qb 2))
    (hδ : K * gb - Kb * g = k.dl) (hK : K ≠ 0) (hKb : Kb ≠ 0)
    (hj : ∀ b n, (if b then Qb n else Q n) = (if b then Qb 0 else Q 0) *
      (jetExpr b n).evalWith (alphabet p k) (fun _ => 0))
    (j : ℕ) :
    (rawLetter j).value (pointVal p k K) = jetVal K Kb g gb Q Qb k j := by
  have hjet (b : Bool) (n : ℕ) :
      ((q0 b).mul (normalizedJet b n)).value (pointVal p k K) = if b then Qb n else Q n := by
    rw [normalizedJet, Expr.value, Expr.value_subst]
    simp only [letter_value, Expr.value, Rat.cast_zero]
    rw [hj b n]
    congr 1
    subst p
    exact q0_value _ _ _ _ _ _ _ _ _ k hK hKb b
  match j with
  | 0 | 1 | 2 | 3 | 4 | 5 | 6 =>
    subst p
    simp [rawLetter, jetVal, Expr.value, pointVal, alphabet, chartPoint, ← hδ]
    <;> field_simp <;> ring
  | n + 7 =>
    by_cases hn : n < 13
    · interval_cases n <;> rfl
    · obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_le (by omega : 13 ≤ n)
      have hm : 13 + m - 13 = m := by omega
      conv_rhs => rw [show 13 + m + 7 = m + 20 by omega]
      change _ = (if m % 2 = 0 then Q (m / 2) else Qb (m / 2))
      simp only [rawLetter, hn, if_false, hm, hjet]
      rcases (show m % 2 = 0 ∨ m % 2 = 1 by omega) with hm | hm <;> simp [hm]

private theorem frame_row_values (p : Coord → ℂ) (φ : ChartRing →ₐ[ℂ] ℂ) (hφ : IsChartPoint φ p)
    (k : Constants ℂ) (K : ℂ) (j : Fin 4) :
    (chartRow j).value (pointVal p k K) = φ (row k j) := by
  rw [chartRow, Expr.chart_value, row, hφ.map_specialize]
  simp only [letter_value, alphabet_symbols, TermTable.eval]

theorem four_rows_of_normalized_jets {K Kb g gb : ℂ} {Q Qb : ℕ → ℂ} {k : Constants ℂ}
    {p : Coord → ℂ} (hp : p = chartPoint K Kb g (Q 0) (Qb 0) (Q 1) (Qb 1) (Q 2) (Qb 2))
    (hδ : K * gb - Kb * g = k.dl) (hK : K ≠ 0) (hKb : Kb ≠ 0)
    (hj : ∀ b n, (if b then Qb n else Q n) = (if b then Qb 0 else Q 0) *
      (jetExpr b n).evalWith (alphabet p k) (fun _ => 0))
    {φ : ChartRing →ₐ[ℂ] ℂ} (hφ : IsChartPoint φ p)
    (H : ∀ j : Fin 4, jetValue (![JetRows.H03, JetRows.W12, JetRows.W21, JetRows.H04] j)
      (![JetRows.H03_den, JetRows.W12_den, JetRows.W21_den, JetRows.H04_den] j)
      (jetVal K Kb g gb Q Qb k) = 0) (j : Fin 4) : φ (row k j) = 0 := by
  let x := pointVal p k K
  have hraw (i : Fin 4) : (rawRow (![JetRows.H03, JetRows.W12, JetRows.W21, JetRows.H04] i)
      (![JetRows.H03_den, JetRows.W12_den, JetRows.W21_den, JetRows.H04_den] i)).value x = 0 := by
    rw [rawRow, Expr.raw_value _ _ _ _ _ (raw_bound i)]
    simpa only [jetValue, x, rawLetter_value k p hp hδ hK hKb hj] using H i
  have hB : Cert.mono x bias ≠ 0 := by
    have hB' : bias < 256 ^ 25 := by decide +kernel
    rw [Cert.mono_eq_prod_of_lt x hB']
    norm_num [Finset.prod_range_succ, Cert.digit, bias, x, pointVal, alphabet]
    exact ⟨⟨⟨hφ.ne_zero 0, hφ.ne_zero 1⟩, hφ.ne_zero 2⟩, hK⟩
  have e : (identity j).value x = 0 := by
    fin_cases j
    · exact row_polynomial_H03 x hB
    · exact row_polynomial_W12 x hB
    · exact row_polynomial_W21 x hB
    · exact row_polynomial_H04 x hB
  have hc (i : Fin 4) := frame_row_values p φ hφ k K i
  fin_cases j
  · change x 24 ^ 3 * (chartRow 0).value x + -(6 * (rawRow JetRows.H03 JetRows.H03_den).value x) = 0 at e
    rw [show (rawRow JetRows.H03 JetRows.H03_den).value x = 0 from hraw 0, hc] at e
    simpa [x, pointVal, hK] using e
  · change x 25 * x 24 * (chartRow 1).value x + -(rawRow JetRows.W12 JetRows.W12_den).value x = 0 at e
    rw [show (rawRow JetRows.W12 JetRows.W12_den).value x = 0 from hraw 1, hc] at e
    simpa [x, pointVal, hK] using e
  · change x 25 * (x 24)⁻¹ * (chartRow 2).value x + -(rawRow JetRows.W21 JetRows.W21_den).value x = 0 at e
    rw [show (rawRow JetRows.W21 JetRows.W21_den).value x = 0 from hraw 2, hc] at e
    simpa [x, pointVal, hK] using e
  · change x 24 ^ 4 * (chartRow 3).value x + -(rawRow JetRows.H04 JetRows.H04_den).value x = 0 at e
    rw [show (rawRow JetRows.H04 JetRows.H04_den).value x = 0 from hraw 3, hc] at e
    simpa [x, pointVal, hK] using e

end QS.ChartRows
