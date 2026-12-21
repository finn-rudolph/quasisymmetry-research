module

public import QS.Data.ProjectedHalfConvert
public import QS.Proofs.ProjectedHalfCert
public import Mathlib.Basic.Real.Basic
import QS.Lib.CertSum
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! M279 prototype. The arithmetic end of X313's half-speed ending (box 23H), in A, ω, I:

if the regular half-speed test `B` (`HalfEval.Breg` = 1440 B, B = -(2/3)ω³(ω²S - 2) with
r = I/ω - A, S = A(r² + 13) - 10r) and X313's three lower inputs `Q, M, P` vanish at a point with
A > 1, ω ≠ 0, there is a contradiction (`half_B_excluded`). `Breg` is the 19π contraction of the
lower slot values (`Breg_eq_contraction`). Chain: one conversion `Step` per input
(`QS.Data.ProjectedHalfConvert`), then X313's half certificate (`HalfCert.no_zeroH`).

Open as for full speed: that 19's frozen recursion on regular half-speed data gives these `Q, M, P` and
this `B`. -/

public section

namespace QS.Projected.HalfChain

open QS.Cert QS.Projected QS.Projected.HalfCert QS.Projected.HalfEval QS.Projected.HalfConvert

/-- The point of `HalfEval` and the raw inputs: A, A⁻¹, ω, ω⁻¹, I, V. -/
noncomputable def pt1 (A ω I V : ℝ) : ℕ → ℝ
  | 0 => A
  | 1 => A⁻¹
  | 2 => ω
  | 3 => ω⁻¹
  | 4 => I
  | 5 => V
  | _ => 0

/-- The point of the conversion: A, A⁻¹, ω, ω⁻¹, I, A, r = I/ω - A. -/
noncomputable def pt2 (A ω I : ℝ) : ℕ → ℝ
  | 0 => A
  | 1 => A⁻¹
  | 2 => ω
  | 3 => ω⁻¹
  | 4 => I
  | 5 => A
  | 6 => I / ω - A
  | _ => 0

/-- **19π for regular B** (`HalfEval.contract`). -/
theorem Breg_eq_contraction (y : ℕ → ℝ) (h01 : y 0 * y 1 = 1) (h23 : y 2 * y 3 = 1) :
    eval y Breg = (contraction.map fun t => (t.map (eval y)).prod).sum :=
  (checkProducts_sound y contraction Breg contract h01 h23).symm

private theorem mono8 (x : ℕ → ℝ) {m : ℕ} (h : m < 256 ^ 8) :
    mono x m = ∏ i ∈ Finset.range 8, x i ^ digit m i :=
  mono_eq_prod_lt x h

private theorem eA (A ω I : ℝ) : eval (pt2 A ω I) relA = 0 := by
  simp [relA, mono8, Finset.prod_range_succ, digit, pt2]

private theorem er (A ω I : ℝ) (hω : ω ≠ 0) : eval (pt2 A ω I) relr = 0 := by
  simp [relr, mono8, Finset.prod_range_succ, digit, pt2]
  field_simp
  ring

private theorem relB_fS (A ω I : ℝ) : eval (pt2 A ω I) relB = ω ^ 2 * eval (pt2 A ω I) fS - 2 := by
  simp [relB, fS, mono8, Finset.prod_range_succ, digit, pt2]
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
  rw [eval_shiftP] at q' m' p'
  exact no_zeroH _ (by simpa [pt2] using hA) q' m' p'

/-- The same with `B` given as the 19π contraction of the lower slot values. -/
theorem half_contraction_excluded (A ω I V : ℝ) (hA : 1 < A) (hω : ω ≠ 0)
    (hB : (contraction.map fun t => (t.map (eval (pt1 A ω I V))).prod).sum = 0)
    (hQ : eval (pt1 A ω I V) rawQ = 0) (hM : eval (pt1 A ω I V) rawM = 0)
    (hP : eval (pt1 A ω I V) rawP = 0) : False := by
  have hA0 : A ≠ 0 := by positivity
  exact half_B_excluded A ω I V hA hω
    (by rw [Breg_eq_contraction _ (mul_inv_cancel₀ hA0) (mul_inv_cancel₀ hω)]; exact hB) hQ hM hP

end QS.Projected.HalfChain
