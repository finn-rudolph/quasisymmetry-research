module

public import QS.Proofs.ChartRowSpecialization
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! Transport the checked row identities to a physical jet with arbitrary nonzero frame
scale K. The arclength derivatives may be complexified independently of their barred partners. -/

public section

namespace QS.ChartRows

open TStar Cert Cert.ChartRowCert

private theorem physical_alphabet {K Kb g gb : ℂ} {Q Qb : ℕ → ℂ}
    (k : Constants ℂ) {p : Coord → ℂ} {φ : ChartRing →ₐ[ℂ] ℂ} (hφ : IsChartPoint φ p)
    (hp : p = chartPoint K Kb g (Q 0) (Qb 0) (Q 1) (Qb 1) (Q 2) (Qb 2))
    (hδ : K * gb - Kb * g = k.dl) (hK : K ≠ 0) (hKb : Kb ≠ 0)
    (hj : ∀ b n, (if b then Qb n else Q n) = (if b then Qb 0 else Q 0) *
      φ (ringJet k b n)) (j : ℕ) :
    rawAt (fun i => φ (chartVal k i)) K Complex.I (fun b n => φ (ringJet k b n)) j =
      jetVal K Kb g gb Q Qb k j := by
  let v := fun i => φ (chartVal k i)
  have ht : v 0 = (K * Kb)⁻¹ := (hφ .t).trans (by simp [hp,chartPoint,one_div])
  have hc : v 1 = Q 0 * Kb / K := hφ .c |>.trans (by rw [hp]; rfl)
  have hd : v 2 = Qb 0 * K / Kb := hφ .d |>.trans (by rw [hp]; rfl)
  have ha : v 3 = g / K := hφ .a |>.trans (by rw [hp]; rfl)
  have hdl : v 7 = k.dl := φ.commutes _
  have hq : v 0 * v 1 * K ^ 2 = Q 0 := by rw [ht,hc]; field_simp
  have hqb : v 2 / (v 0 * K ^ 2) = Qb 0 := by rw [ht,hd]; field_simp
  change rawAt v _ _ _ j = _
  match j with
  | 0 | 1 | 3 => rfl
  | 2 | 4 | 5 | 6 =>
    simp only [rawAt,jetVal,ht,ha,hdl,← hδ]
    <;> field_simp <;> ring
  | n + 7 =>
    by_cases hn : n < 13
    · interval_cases n <;> exact φ.commutes _
    · obtain ⟨m,rfl⟩ := Nat.exists_eq_add_of_le (by omega : 13 ≤ n)
      have hm : 13+m-13=m := by omega
      conv_rhs => rw [show 13+m+7 = m+20 by omega]
      change _ = (if m%2 = 0 then Q (m/2) else Qb (m/2))
      simp only [rawAt,hn,if_false,hm,hq,hqb]
      split
      · exact (hj false _).symm
      · exact (hj true _).symm

theorem four_rows_of_normalized_jets {K Kb g gb : ℂ} {Q Qb : ℕ → ℂ} {k : Constants ℂ}
    {p : Coord → ℂ} (hp : p = chartPoint K Kb g (Q 0) (Qb 0) (Q 1) (Qb 1) (Q 2) (Qb 2))
    (hδ : K * gb - Kb * g = k.dl) (hK : K ≠ 0) (hKb : Kb ≠ 0)
    {φ : ChartRing →ₐ[ℂ] ℂ} (hφ : IsChartPoint φ p)
    (hj : ∀ b n, (if b then Qb n else Q n) = (if b then Qb 0 else Q 0) * φ (ringJet k b n))
    (H : ∀ j : Fin 4, jetValue (![JetRows.H03, JetRows.W12, JetRows.W21, JetRows.H04] j)
      (![JetRows.H03_den, JetRows.W12_den, JetRows.W21_den, JetRows.H04_den] j)
      (jetVal K Kb g gb Q Qb k) = 0) (j : Fin 4) : φ (row k j) = 0 := by
  apply chart_vanish hφ k hK
  rw [funext (physical_alphabet k hφ hp hδ hK hKb hj)]
  let den := ![JetRows.H03_den,JetRows.W12_den,JetRows.W21_den,JetRows.H04_den]
  have hz : eval (jetVal K Kb g gb Q Qb k) (rawTarget j) / den j = 0 := H j
  have hden : den j ≠ 0 := by fin_cases j <;> decide +kernel
  exact (div_eq_zero_iff.mp hz).resolve_right (Nat.cast_ne_zero.mpr hden)

end QS.ChartRows
