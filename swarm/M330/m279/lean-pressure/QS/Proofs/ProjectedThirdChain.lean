module

public import QS.Data.ProjectedThirdConvert
public import QS.Proofs.ProjectedHalfCert
public import Mathlib.Basic.Real.Basic
import QS.Lib.CertSum
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! M279 prototype. The arithmetic end of X313's 26C ending (X158 C: shear off, the cubic wave before order
four), in A, ω, I:

if X313's `Third` inputs Q₂[-1] (`rawQ2`), Q₃[-1], Q₄[-1], Q₄[0] vanish at a point with A > 1, ω ≠ 0, there is
a contradiction (`third_excluded`). Q₂[-1] = 0 is ω²(9Ar² + A - 18r) = 27/4 with r = I/ω - A/3. Chain: one
conversion `Step` per input (`QS.Data.ProjectedThirdConvert`), then X313's 26C certificate
(`HalfCert.no_zeroT`).

Open: that 25's cubic data and 19's recursion give these inputs (X313's 26C bridge). -/

public section

namespace QS.Projected.ThirdChain

open QS.Cert QS.Projected QS.Projected.HalfCert QS.Projected.ThirdConvert

/-- The point of the raw inputs: A, A⁻¹, ω, ω⁻¹, I. -/
@[expose] noncomputable def pt1 (A ω I : ℝ) : ℕ → ℝ
  | 0 => A
  | 1 => A⁻¹
  | 2 => ω
  | 3 => ω⁻¹
  | 4 => I
  | _ => 0

/-- The point of the conversion: A, A⁻¹, ω, ω⁻¹, I, A, r = I/ω - A/3. -/
@[expose] noncomputable def pt2 (A ω I : ℝ) : ℕ → ℝ
  | 0 => A
  | 1 => A⁻¹
  | 2 => ω
  | 3 => ω⁻¹
  | 4 => I
  | 5 => A
  | 6 => I / ω - A / 3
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

/-- Q₂[-1] = 0 gives relB = 0: at r = I/ω - A/3, rawQ2 = 4ω²·relB. -/
private theorem eB (A ω I : ℝ) (hω : ω ≠ 0) (hQ2 : eval (pt1 A ω I) rawQ2 = 0) :
    eval (pt2 A ω I) relB = 0 := by
  have h : eval (pt2 A ω I) relB * (4 * ω ^ 2) = eval (pt1 A ω I) rawQ2 := by
    simp [relB, rawQ2, mono8, Finset.prod_range_succ, digit, pt1, pt2]
    field_simp
    ring
  rw [hQ2] at h
  rcases mul_eq_zero.1 h with h | h
  · exact h
  · exact absurd h (by positivity)

private theorem agree (A ω I : ℝ) : ∀ i < 5, pt1 A ω I i = pt2 A ω I i := by
  intro i hi
  interval_cases i <;> rfl

private theorem conv (s : Step) (hc : checkProducts s.ts [] = true) (hb : below 5 s.raw = true)
    (A ω I : ℝ) (hA : A ≠ 0) (hω : ω ≠ 0) (hraw : eval (pt1 A ω I) s.raw = 0)
    (hrest : ∀ p ∈ s.rest, eval (pt2 A ω I) p.2 = 0) (hc0 : eval (pt2 A ω I) s.c ≠ 0)
    (hfs : s.fs = []) : eval (pt2 A ω I) s.out = 0 :=
  Step.sound s _ hc (mul_inv_cancel₀ hA) (mul_inv_cancel₀ hω)
    (by rw [← eval_below _ _ 5 _ hb (agree A ω I)]; exact hraw) hrest hc0 (by simp [hfs])

/-- **26C exclusion, arithmetic part.** For A > 1, ω ≠ 0 X313's `Third` inputs Q₂[-1], Q₃[-1], Q₄[-1],
Q₄[0] cannot all vanish. -/
theorem third_excluded (A ω I : ℝ) (hA : 1 < A) (hω : ω ≠ 0) (hQ2 : eval (pt1 A ω I) rawQ2 = 0)
    (hQ : eval (pt1 A ω I) rawQ = 0) (hR : eval (pt1 A ω I) rawR = 0)
    (hS : eval (pt1 A ω I) rawS = 0) : False := by
  have hA0 : A ≠ 0 := by positivity
  have h1 := eA A ω I
  have h2 := er A ω I hω
  have h3 := eB A ω I hω hQ2
  have q' := conv cQ cQ_check rawQ_below A ω I hA0 hω hQ (by simp [cQ, h1, h2, h3])
    (by simp [cQ, mono_zero]) rfl
  have r' := conv cR cR_check rawR_below A ω I hA0 hω hR (by simp [cR, h1, h2, h3])
    (by simp [cR, mono_zero]) rfl
  have s' := conv cS cS_check rawS_below A ω I hA0 hω hS (by simp [cS, h1, h2, h3])
    (by simp [cS, mono_zero]) rfl
  simp only [cQ, cR, cS] at q' r' s'
  rw [eval_shiftP] at q' r' s'
  exact no_zeroT _ (by simpa [pt2] using hA) q' r' s'

end QS.Projected.ThirdChain
