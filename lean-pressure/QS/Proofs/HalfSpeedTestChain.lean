module

public import QS.Data.HalfSpeedTestConvert
public import Mathlib.Basic.Real.Basic
import QS.Lib.CertSum
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

/-! The arithmetic end of X313's half-speed ending (box 23H), in A, ω, I. From M279
(`QS/Proofs/Projected{HalfCert,HalfChain}.lean` on branch M279 at cabacb1, ACCEPTED in
`swarm/M279/REVIEW.md` item 8), merged into one module by M330.

* `no_zeroH`: X313's certificate half (`QS.Data.HalfSpeedTestCert`): for `A > 1` the three lowered
  inputs in `A, r` have no common zero; the target `A²(A²-1)²(36A²+25)` is positive.
* `half_B_excluded`: if the regular half-speed test `Breg` = 1440·B (B = -(2/3)ω³(ω²S - 2) with
  r = I/ω - A, S = A(r² + 13) - 10r) and X313's three lower inputs Q = Q₃[0],
  M = 3ωC₄₂[0] - 2AQ₄[-1], P = j₂Q₄[-1]|_{V=0} vanish at a point with A > 1, ω ≠ 0, there is a
  contradiction. Chain: one conversion `Step` per input (`QS.Data.HalfSpeedTestConvert`), then the
  certificate.

Not part of this module: that 19's frozen recursion on regular half-speed data gives these `Q, M, P`
and this `B` (19π and the lower jets of 23H). -/

public section

namespace QS.HalfSpeed

open QS.Cert QS.Products

section Cert

private theorem sq_pos' {y : ℝ} (hy : 1 < y) : 0 < (y ^ 2 - 1) ^ 2 := by
  have h1 : 0 < y ^ 2 - 1 := by nlinarith
  positivity

/-- The half-speed target: proportional coefficients of `A²(A²-1)²(36A²+25)`. -/
private theorem half_poly {y c2 c4 c6 c8 : ℝ} (hy : 1 < y) (h8 : c8 ≠ 0) (h2 : 36 * c2 = 25 * c8)
    (h4 : 36 * c4 = -14 * c8) (h6 : 36 * c6 = -47 * c8)
    (h : (c2 * y ^ 2 + (c4 * y ^ 4 + (c6 * y ^ 6 + c8 * y ^ 8))) * 1 = 0) : False := by
  have key : c8 * (y ^ 2 * (y ^ 2 - 1) ^ 2 * (36 * y ^ 2 + 25)) = 0 := by
    linear_combination 36 * h - y ^ 2 * h2 - y ^ 4 * h4 - y ^ 6 * h6
  have hp : 0 < y ^ 2 * (y ^ 2 - 1) ^ 2 * (36 * y ^ 2 + 25) := by
    have := sq_pos' hy
    have h0 : 0 < y := by linarith
    positivity
  rcases mul_eq_zero.mp key with h | h
  · exact h8 h
  · exact hp.ne' h

/-- Certificate half, both wave choices: no common zero for `A > 1`. -/
theorem no_zeroH (x : ℕ → ℝ) (hA : 1 < x 0) (hQ : eval x inHQ = 0) (hM : eval x inHM = 0)
    (hP : eval x inHP = 0) : False := by
  have h := checkSum_sound x sumH checkH
  simp only [sumH, List.map_cons, List.map_nil, List.sum_cons, List.sum_nil, hQ, hM, hP,
    mul_zero, zero_add, add_zero, eval_cons, eval_nil] at h
  rw [mono_lt_256 x (by norm_num : 2 < 256), mono_lt_256 x (by norm_num : 4 < 256),
    mono_lt_256 x (by norm_num : 6 < 256), mono_lt_256 x (by norm_num : 8 < 256)] at h
  simp only [mono_zero, mul_one] at h
  push_cast at h
  exact half_poly hA (by norm_num) (by norm_num) (by norm_num) (by norm_num) h

end Cert

/-- The point of the raw inputs: A, A⁻¹, ω, ω⁻¹, I, V. -/
@[expose] noncomputable def pt1 (A ω I V : ℝ) : ℕ → ℝ
  | 0 => A
  | 1 => A⁻¹
  | 2 => ω
  | 3 => ω⁻¹
  | 4 => I
  | 5 => V
  | _ => 0

/-- The point of the conversion: A, A⁻¹, ω, ω⁻¹, I, A, r = I/ω - A. -/
private noncomputable def pt2 (A ω I : ℝ) : ℕ → ℝ
  | 0 => A
  | 1 => A⁻¹
  | 2 => ω
  | 3 => ω⁻¹
  | 4 => I
  | 5 => A
  | 6 => I / ω - A
  | _ => 0

private theorem mono8 (x : ℕ → ℝ) {m : ℕ} (h : m < 256 ^ 8) :
    mono x m = ∏ i ∈ Finset.range 8, x i ^ digit m i :=
  mono_eq_prod_lt x h

private theorem eA (A ω I : ℝ) : eval (pt2 A ω I) relA = 0 := by
  simp [relA, mono8, Finset.prod_range_succ, digit, pt2]

private theorem er (A ω I : ℝ) (hω : ω ≠ 0) : eval (pt2 A ω I) relr = 0 := by
  simp [relr, mono8, Finset.prod_range_succ, digit, pt2]
  field_simp
  ring

private theorem eB (A ω I V : ℝ) (hω : ω ≠ 0) (hB : eval (pt1 A ω I V) Breg = 0) :
    eval (pt2 A ω I) relB = 0 := by
  have h : eval (pt2 A ω I) relB * (-960 * ω ^ 3) = eval (pt1 A ω I V) Breg := by
    simp [relB, Breg, mono8, Finset.prod_range_succ, digit, pt1, pt2]
    field_simp
    ring
  rw [hB] at h
  rcases mul_eq_zero.1 h with h | h
  · exact h
  · exact absurd h (by positivity)

private theorem agree (A ω I V : ℝ) : ∀ i < 5, pt1 A ω I V i = pt2 A ω I i := by
  intro i hi
  interval_cases i <;> rfl

private theorem conv (s : Step) (hc : checkProducts s.ts [] = true) (hb : below 5 s.raw = true)
    (A ω I V : ℝ) (hA : A ≠ 0) (hω : ω ≠ 0) (hraw : eval (pt1 A ω I V) s.raw = 0)
    (hrest : ∀ p ∈ s.rest, eval (pt2 A ω I) p.2 = 0) (hc0 : eval (pt2 A ω I) s.c ≠ 0)
    (hfs : s.fs = []) : eval (pt2 A ω I) s.out = 0 :=
  Step.sound s _ hc (mul_inv_cancel₀ hA) (mul_inv_cancel₀ hω)
    (by rw [← eval_below _ _ 5 _ hb (agree A ω I V)]; exact hraw) hrest hc0 (by simp [hfs])

/-- **Regular half-speed exclusion, arithmetic part.** For A > 1, ω ≠ 0 the regular test `B`
and X313's lower inputs `Q, M, P` cannot all vanish. -/
theorem half_B_excluded (A ω I V : ℝ) (hA : 1 < A) (hω : ω ≠ 0) (hB : eval (pt1 A ω I V) Breg = 0)
    (hQ : eval (pt1 A ω I V) rawQ = 0) (hM : eval (pt1 A ω I V) rawM = 0)
    (hP : eval (pt1 A ω I V) rawP = 0) : False := by
  have hA0 : A ≠ 0 := by positivity
  have h1 := eA A ω I
  have h2 := er A ω I hω
  have h3 := eB A ω I V hω hB
  have q' := conv cQ cQ_check rawQ_below A ω I V hA0 hω hQ (by simp [cQ, h1, h2, h3])
    (by simp [cQ, mono_zero]) rfl
  have m' := conv cM cM_check rawM_below A ω I V hA0 hω hM (by simp [cM, h1, h2, h3])
    (by simp [cM, mono_zero]) rfl
  have p' := conv cP cP_check rawP_below A ω I V hA0 hω hP (by simp [cP, h1, h2, h3])
    (by simp [cP, mono_zero]) rfl
  simp only [cQ, cM, cP] at q' m' p'
  rw [eval_liftP] at q' m' p'
  exact no_zeroH _ (by simpa [pt2] using hA) q' m' p'

end QS.HalfSpeed
