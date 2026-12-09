module

public import QS.Lib.CertBranchEval
import Mathlib.Algebra.BigOperators.Ring.List
import Mathlib.Tactic.Ring

/-! Evaluation of clearing a pivot denominator and specializing a coordinate to one. -/

public section

namespace QS.Cert.Branch

theorem mono_remove {A : Type*} [CommMonoid A] (x : ℕ → A) {m j k : ℕ} (hk : k ≤ digit m j) :
    mono x m = mono x (m - k * 256 ^ j) * x j ^ k := by
  induction k generalizing m with
  | zero => simp
  | succ k ih =>
    have hp : digit m j ≠ 0 := by omega
    have hk' : k ≤ digit (m - 256 ^ j) j := by rw [digit_sub_unit hp]; simp; omega
    calc
      mono x m = mono x (m - 256 ^ j) * x j := mono_sub_unit x hp
      _ = (mono x (m - 256 ^ j - k * 256 ^ j) * x j ^ k) * x j := by rw [← ih hk']
      _ = _ := by rw [Nat.sub_sub, Nat.succ_mul, Nat.add_comm (256 ^ j), pow_succ, mul_assoc]

theorem degreeAt_bound {j : ℕ} {t : ℤ × ℕ} {p : CPoly} (ht : t ∈ p) :
    digit t.2 j ≤ degreeAt j p := by
  induction p with
  | nil => simp at ht
  | cons s p ih =>
    change _ ≤ max (digit s.2 j) (degreeAt j p)
    rcases List.mem_cons.mp ht with rfl | ht
    · exact le_max_left ..
    · exact (ih ht).trans (le_max_right ..)

variable {K : Type*} [Field K]

private theorem sum_collect_eval {α : Type} (x : ℕ → K) {f : α → Option CPoly}
    {as : List α} {ps : List CPoly} (hc : collect f as = some ps)
    (g : α → K) (hv : ∀ a ∈ as, ∀ p, f a = some p → eval x p = g a) :
    sumEval x ps = (as.map g).sum := by
  induction as generalizing ps with
  | nil => simp [collect] at hc; subst ps; simp
  | cons a as ih =>
    simp only [collect, Option.bind_eq_bind, Option.bind_eq_some_iff, Option.pure_def,
      Option.some.injEq] at hc
    obtain ⟨p, hp, ps, ht, rfl⟩ := hc
    rw [sumEval_cons, hv a List.mem_cons_self p hp, ih ht (fun a ha => hv a (.tail _ ha))]
    simp

theorem pivotForm_eval (x : ℕ → K) {j : ℕ} {D b f r : CPoly}
    (hp : pivotForm j D b f = some r) (he : eval x D * x j = eval x b) :
    eval x r = eval x D ^ degreeAt j f * eval x f := by
  unfold pivotForm at hp
  cases hz : Nat.beq (degreeAt j f) 0 <;> simp only [hz, Bool.cond_false, Bool.cond_true,
    Option.bind_eq_bind, Option.bind_eq_some_iff, Option.pure_def, Option.some.injEq] at hp
  · obtain ⟨ps, hc, rfl⟩ := hp
    rw [eval_sumAll, sum_collect_eval x hc (fun t => eval x D ^ degreeAt j f *
      ((t.1 : K) * mono x t.2))]
    · unfold eval
      apply List.sum_map_mul_left
    · intro t ht p hp
      simp only [Option.bind_eq_some_iff] at hp
      obtain ⟨a, ha, hD⟩ := hp
      rw [timesPower_eval hD, timesPower_eval ha, ← he, mul_pow]
      have hd := degreeAt_bound (j := j) ht
      conv_rhs => rw [mono_remove x (le_refl (digit t.2 j))]
      rw [show eval x [(t.1, t.2.sub ((digit t.2 j).mul (Nat.pow 256 j)))] =
        (t.1 : K) * mono x (t.2 - digit t.2 j * 256 ^ j) by simp]
      calc
        _ = eval x D ^ (digit t.2 j + (degreeAt j f - digit t.2 j)) *
            ((t.1 : K) * (mono x (t.2 - digit t.2 j * 256 ^ j) * x j ^ digit t.2 j)) := by
              rw [pow_add]; ring_nf; rfl
        _ = _ := by rw [Nat.add_sub_of_le hd]
  · subst r
    simp [Nat.eq_of_beq_eq_true hz]

theorem atOne_eval (x : ℕ → K) {j : ℕ} (hj : x j = 1) (p : CPoly) :
    eval x (atOne j p) = eval x p := by
  rw [atOne, eval_sumAll]
  induction p with
  | nil => simp
  | cons t p ih =>
    rw [List.map_cons, sumEval_cons, ih, eval_cons x t p]
    have hm := mono_remove x (le_refl (digit t.2 j))
    simpa [hj] using congrArg (fun a => (t.1 : K) * a + eval x p) hm.symm

end QS.Cert.Branch
