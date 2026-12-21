module

public import QS.Lib.CertProducts
import QS.Lib.CertSum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith

/-! One step of a polynomial conversion as a checked sum of products, and two facts about codes
used to move a polynomial between variable layouts. From M279 (`QS/Lib/ProjectedStep.lean` on branch
M279 at cabacb1), harvested by M330: `shiftP` is renamed `liftP` (`QS.Cert.shiftP` is another
function), three unused monomial lemmas are dropped, and `mono_lt_256` (from M279's half-speed
certificate proof) is added.

A `Step` is `N · raw + c · ∏ fs · out + ∑ h · z = 0` modulo the unit pairs. If `raw` and every `z`
vanish at a point and `c` and the factors `fs` do not, then `out` vanishes there (`Step.sound`).
`liftP j p` moves every variable of `p` up by `j` (`eval_liftP`); `below n p` says that `p` uses only
the variables below `n`, so that its value depends only on those (`eval_below`). -/

@[expose] public section

namespace QS.Products

open QS.Cert

/-- `N · raw + c · ∏ fs · out + ∑_{(h, z) ∈ rest} h · z`. -/
structure Step where
  N : CPoly
  raw : CPoly
  c : CPoly
  fs : List CPoly
  out : CPoly
  rest : List (CPoly × CPoly)

/-- The products of a step. -/
def Step.ts (s : Step) : List (List CPoly) :=
  [s.N, s.raw] :: (s.c :: (s.fs ++ [s.out])) :: s.rest.map fun p => [p.1, p.2]

/-- Every variable index raised by `j`. -/
def liftP (j : ℕ) (p : CPoly) : CPoly := p.map fun t => (t.1, 256 ^ j * t.2)

/-- All codes below `256 ^ n`: only the variables `0, …, n - 1` occur. -/
def below (n : ℕ) (p : CPoly) : Bool := p.all fun t => Nat.blt t.2 (256 ^ n)

section Codes

variable {A : Type*} [CommMonoid A]

private theorem digit_lo (a b j i : ℕ) (hi : i < j) : digit (a + 256 ^ j * b) i = digit a i := by
  unfold digit
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_lt hi
  have h : 256 ^ (i + k + 1) * b = 256 ^ i * (256 * (256 ^ k * b)) := by ring
  rw [h, Nat.add_mul_div_left _ _ (by positivity), Nat.add_mul_mod_self_left]

private theorem digit_hi (a b j k : ℕ) (ha : a < 256 ^ j) : digit (a + 256 ^ j * b) (j + k) = digit b k := by
  unfold digit
  rw [pow_add, ← Nat.div_div_eq_div_mul, Nat.add_mul_div_left _ _ (by positivity), Nat.div_eq_of_lt ha,
    zero_add]

/-- The monomial of a code below `256 ^ N` as a product over the first `N` variables. -/
theorem mono_eq_prod_lt (x : ℕ → A) {m N : ℕ} (h : m < 256 ^ N) :
    mono x m = ∏ i ∈ Finset.range N, x i ^ digit m i := by
  rw [mono_eq_prod x (le_max_left m N)]
  symm
  apply Finset.prod_subset (Finset.range_subset_range.mpr (le_max_right m N))
  intro i _ hi
  simp only [Finset.mem_range, not_lt] at hi
  have hm : m < 256 ^ i := h.trans_le (Nat.pow_le_pow_right (by norm_num) hi)
  simp [digit, Nat.div_eq_of_lt hm]

/-- `mono_eq_prod_lt` for codes in eight variables, in a form `simp` can use. -/
theorem mono_eq_prod8 (x : ℕ → A) {m : ℕ} (h : m < 256 ^ 8) :
    mono x m = ∏ i ∈ Finset.range 8, x i ^ digit m i :=
  mono_eq_prod_lt x h

/-- A code below `256` is a power of the first variable. -/
theorem mono_lt_256 (x : ℕ → A) {k : ℕ} (hk : k < 256) : mono x k = x 0 ^ k := by
  rw [mono_eq_prod_lt x (N := 1) (by simpa using hk)]
  simp [digit, Nat.mod_eq_of_lt hk]

/-- Splitting a code at variable `j`. -/
theorem mono_split (x : ℕ → A) (a b j : ℕ) (ha : a < 256 ^ j) :
    mono x (a + 256 ^ j * b) = mono x a * mono (fun k => x (j + k)) b := by
  have hb : b ≤ a + 256 ^ j * b := le_add_left (Nat.le_mul_of_pos_left b (by positivity))
  rw [mono_eq_prod x (Nat.le_add_left (a + 256 ^ j * b) j), Finset.prod_range_add, mono_eq_prod_lt x ha,
    mono_eq_prod (fun k => x (j + k)) hb]
  congr 1
  · exact Finset.prod_congr rfl fun i hi => by rw [digit_lo a b j i (Finset.mem_range.1 hi)]
  · exact Finset.prod_congr rfl fun k _ => by rw [digit_hi a b j k ha]

end Codes

section Eval

variable {R : Type*} [CommRing R]

theorem eval_liftP (x : ℕ → R) (j : ℕ) (p : CPoly) :
    eval x (liftP j p) = eval (fun k => x (j + k)) p := by
  induction p with
  | nil => simp [liftP]
  | cons t p ih =>
    simp only [liftP, List.map_cons, eval_cons] at ih ⊢
    rw [ih]
    have h := mono_split x 0 t.2 j (by positivity)
    rw [zero_add, mono_zero, one_mul] at h
    rw [h]

theorem eval_below (x x' : ℕ → R) (n : ℕ) (p : CPoly) (h : below n p = true)
    (hx : ∀ i < n, x i = x' i) : eval x p = eval x' p := by
  induction p with
  | nil => simp
  | cons t p ih =>
    simp only [below, List.all_cons, Bool.and_eq_true, Nat.blt_eq] at h
    rw [eval_cons, eval_cons, ih h.2, mono_eq_prod_lt x h.1, mono_eq_prod_lt x' h.1]
    congr 2
    exact Finset.prod_congr rfl fun i hi => by rw [hx i (Finset.mem_range.1 hi)]

end Eval

/-- **A step.** At values with `y 0 · y 1 = 1` and `y 2 · y 3 = 1`: if `raw` and every second
entry of `rest` vanish, and `c` and every factor in `fs` do not, then `out` vanishes. -/
theorem Step.sound (s : Step) (y : ℕ → ℝ) (hc : checkProducts s.ts [] = true)
    (h01 : y 0 * y 1 = 1) (h23 : y 2 * y 3 = 1) (hraw : eval y s.raw = 0)
    (hrest : ∀ p ∈ s.rest, eval y p.2 = 0) (hc0 : eval y s.c ≠ 0) (hfs : ∀ f ∈ s.fs, eval y f ≠ 0) :
    eval y s.out = 0 := by
  have h := checkProducts_sound y _ _ hc h01 h23
  have hr : ((s.rest.map fun p => [p.1, p.2]).map fun t => (t.map (eval y)).prod).sum = 0 := by
    apply List.sum_eq_zero
    intro z hz
    obtain ⟨t, ht, rfl⟩ := List.mem_map.1 hz
    obtain ⟨p, hp, rfl⟩ := List.mem_map.1 ht
    simp [hrest p hp]
  unfold Step.ts at h
  simp only [List.map_cons, List.sum_cons, List.prod_cons, List.map_nil, List.prod_nil, List.map_append,
    List.prod_append] at h
  rw [hr, eval_nil] at h
  simp only [hraw, mul_one, mul_zero, zero_add, add_zero] at h
  have hp : (s.fs.map (eval y)).prod ≠ 0 := by
    rw [Ne, List.prod_eq_zero_iff]
    intro h0
    obtain ⟨f, hf, hf0⟩ := List.mem_map.1 h0
    exact hfs f hf hf0
  rcases mul_eq_zero.1 h with h1 | h1
  · exact absurd h1 hc0
  · rcases mul_eq_zero.1 h1 with h2 | h2
    · exact absurd h2 hp
    · exact h2

/-- `Step.sound` with `raw` read at a point `x` that agrees with `y` on the `n` variables of `raw`: the
conversion from the layout of the raw input to that of the certificate. -/
theorem Step.sound_below (s : Step) (x y : ℕ → ℝ) (n : ℕ) (hc : checkProducts s.ts [] = true)
    (hb : below n s.raw = true) (hxy : ∀ i < n, x i = y i) (h01 : y 0 * y 1 = 1) (h23 : y 2 * y 3 = 1)
    (hraw : eval x s.raw = 0) (hrest : ∀ p ∈ s.rest, eval y p.2 = 0) (hc0 : eval y s.c ≠ 0)
    (hfs : ∀ f ∈ s.fs, eval y f ≠ 0) : eval y s.out = 0 :=
  s.sound y hc h01 h23 (by rw [← eval_below x y n _ hb hxy]; exact hraw) hrest hc0 hfs

end QS.Products
