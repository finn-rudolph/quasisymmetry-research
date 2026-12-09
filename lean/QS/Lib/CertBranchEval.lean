module

public import QS.Defs.CertBranch
public import QS.Lib.CertDeriv
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-! Evaluation rules for the checked branch operations. A value at a partial assignment
is required to hold under every completion of its first `n` coordinates. -/

public section

namespace QS.Cert.Branch

theorem requireB_some {b : Bool} {u : Unit} : requireB b = some u ↔ b = true := by
  cases b <;> cases u <;> simp [requireB]

theorem collect_mem {α β : Type} {f : α → Option β} {as : List α} {bs : List β}
    (hc : collect f as = some bs) {b : β} (hb : b ∈ bs) : ∃ a ∈ as, f a = some b := by
  induction as generalizing bs with
  | nil => simp [collect] at hc; subst bs; simp at hb
  | cons a as ih =>
    simp only [collect, Option.bind_eq_bind, Option.bind_eq_some_iff, Option.pure_def,
      Option.some.injEq] at hc
    obtain ⟨v, hv, vs, hvs, rfl⟩ := hc
    rcases List.mem_cons.mp hb with rfl | hb
    · exact ⟨a, List.mem_cons_self, hv⟩
    · obtain ⟨a', ha', he⟩ := ih hvs hb
      exact ⟨a', List.mem_cons_of_mem _ ha', he⟩

variable {K : Type*} [Field K]

@[expose] def Agree (n : ℕ) (y x : ℕ → K) : Prop := ∀ i < n, y i = x i

@[expose] def Value (n : ℕ) (x : ℕ → K) (p : CPoly) (v : K) : Prop :=
  ∀ y, Agree n y x → eval y p = v

theorem Value.atPoint {n x p v} (h : Value (K := K) n x p v) : eval x p = v :=
  h x fun _ _ => rfl

theorem Value.extend {n m x y p v} (h : Value (K := K) n x p v) (hn : n ≤ m)
    (ha : Agree n y x) : Value m y p v :=
  fun z hz => h z fun i hi => (hz i (lt_of_lt_of_le hi hn)).trans (ha i hi)

theorem eval_intTerm (x : ℕ → K) (c : ℤ) : eval x [(c, 0)] = c := by simp [mono_zero]

@[simp] theorem eval_one (x : ℕ → K) : eval x one = 1 := by simp [one, mono_zero]

@[simp] theorem eval_coord (x : ℕ → K) (j : ℕ) : eval x (coord j) = x j := by
  simp [coord, mono_unit]

private theorem termsFit_bound {limit lo : ℕ} {p : CPoly} (hp : termsFit limit lo p = true) :
    ∀ t ∈ p, t.2 < limit := by
  induction p generalizing lo with
  | nil => simp
  | cons t p ih =>
    simp only [termsFit, Bool.and_eq_true, Nat.blt_eq] at hp
    intro a ha
    rcases List.mem_cons.mp ha with rfl | ha
    · exact hp.1.2
    · exact ih hp.2 _ ha

theorem inScope_value {n : ℕ} {p : CPoly} (hp : inScope n p = true) (x : ℕ → K) :
    Value n x p (eval x p) := by
  intro y ha
  unfold eval
  congr 1
  apply List.map_congr_left
  intro t ht
  congr 1
  unfold mono
  apply Finset.prod_congr rfl
  intro i _
  by_cases hi : i < n
  · rw [ha i hi]
  · have hb := lt_of_lt_of_le (termsFit_bound hp t ht)
        (Nat.pow_le_pow_right (by decide : 0 < 256) (Nat.le_of_not_gt hi))
    simp [digit, Nat.div_eq_of_lt hb]

theorem checkedMul_eval {p q r : CPoly} (hr : checkedMul p q = some r) (x : ℕ → K) :
    eval x r = eval x p * eval x q := by
  unfold checkedMul at hr
  cases hc : noCarry (orAll p) (orAll q) <;> simp [hc] at hr
  subst r
  exact eval_mulP x p q hc

theorem timesPower_eval {p a r : CPoly} {e : ℕ} (hr : timesPower p e a = some r) (x : ℕ → K) :
    eval x r = eval x a * eval x p ^ e := by
  induction e generalizing a with
  | zero => simp [timesPower] at hr; subst r; simp
  | succ e ih =>
    simp only [timesPower, Option.bind_eq_bind, Option.bind_eq_some_iff] at hr
    obtain ⟨a', hm, ht⟩ := hr
    rw [ih ht, checkedMul_eval hm, pow_succ]
    ring

theorem powerProduct_eval {fs : List (CPoly × ℕ)} {a r : CPoly}
    (hr : powerProduct fs a = some r) (x : ℕ → K) :
    eval x r = eval x a * (fs.map (fun t => eval x t.1 ^ t.2)).prod := by
  induction fs generalizing a with
  | nil => simp [powerProduct] at hr; subst r; simp
  | cons t fs ih =>
    simp only [powerProduct, Option.bind_eq_bind, Option.bind_eq_some_iff] at hr
    obtain ⟨_, _, a', ha, ht⟩ := hr
    rw [ih ht, timesPower_eval ha]
    simp [mul_assoc]

theorem combination_eval {s : ℕ} {p : CPoly} {ps : List (CPoly × CPoly)}
    (hc : checkCombination s p ps = true) (x : ℕ → K) :
    0 < s ∧ (s : K) * eval x p = (ps.map fun t => eval x t.1 * eval x t.2).sum := by
  unfold checkCombination at hc
  rw [Bool.and_eq_true] at hc
  obtain ⟨hs, h⟩ := hc
  refine ⟨(Nat.blt_eq ..).mp hs, ?_⟩
  have e := checkSum_sound x _ h
  simp only [List.map_cons, List.sum_cons, eval_intTerm] at e
  change ((-(s : ℤ) : ℤ) : K) * eval x p + _ = 0 at e
  push_cast at e
  linear_combination -e

theorem cofactors_zero [CharZero K] {α : Type} {get : α → Option CPoly} {s n p}
    {terms : List (α × CPoly)} (hc : checkCofactors n get s p terms = true)
    (x : ℕ → K) (hg : ∀ i g, get i = some g → eval x g = 0) : eval x p = 0 := by
  unfold checkCofactors at hc
  generalize he : collect _ terms = o at hc
  cases o with
  | none => contradiction
  | some ps =>
    obtain ⟨hs, h⟩ := combination_eval hc x
    have hz : (ps.map fun t => eval x t.1 * eval x t.2).sum = 0 := by
      apply List.sum_eq_zero
      intro v hv
      obtain ⟨t, ht, rfl⟩ := List.mem_map.mp hv
      obtain ⟨⟨i, a⟩, _, hp⟩ := collect_mem he ht
      simp only [Option.bind_eq_bind, Option.bind_eq_some_iff, Option.pure_def,
        Option.some.injEq] at hp
      obtain ⟨g, heq, _, _, rfl⟩ := hp
      simp [hg i g heq]
    exact (mul_eq_zero.mp (h.trans hz)).resolve_left (Nat.cast_ne_zero.mpr hs.ne')

end QS.Cert.Branch
