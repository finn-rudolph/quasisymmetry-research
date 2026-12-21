module

public import QS.Data.ProjectedFullPole
public import QS.Proofs.ProjectedFullChain
public import Mathlib.Basic.Real.Basic
import QS.Lib.CertSum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination

/-! M279 prototype. X313's order of deletions at full speed (review REVIEW.md lines 103 and 142). With the
fourth pole restored, 19's fifth-level tests are H = -8ω²I²J/3 and the 83-term L₈₃ (X313 `Project`, all
terms; review/single.py). Since L₈₃ = L + q·J, the regular 82-term L of the certificates is the right test
only after H = 0. `regular_tests_excluded` takes the tests in that form: the r₃ residue F, C₄₂[0] = D, H
and L₈₃, and derives J = 0 (from H = 0, with ω ≠ 0 and I ≠ 0 from F = 0) and then L = 0 before
`FullChain.regular_L_excluded`.

Not part of this module: that 19's frozen recursion on regular data gives these F, D, H, L₈₃. -/

public section

namespace QS.Projected.FullPole

open QS.Cert QS.Projected QS.Projected.FullEval QS.Projected.FullConvert QS.Projected.FullChain

private theorem mono8 (x : ℕ → ℝ) {m : ℕ} (h : m < 256 ^ 8) :
    mono x m = ∏ i ∈ Finset.range 8, x i ^ digit m i :=
  mono_eq_prod_lt x h

private theorem egH (A ω I V : ℝ) : eval (pt1 A ω I V) gH = 2 * ω ^ 2 * I ^ 2 := by
  simp [gH, mono8, Finset.prod_range_succ, digit, pt1]
  ring

/-- Hreg + 2ω²I²·rawJ = 0 at every regular point (Hreg = 9H, rawJ = 12J, H = -8ω²I²J/3). -/
theorem H_rel (A ω I V : ℝ) (hA : A ≠ 0) (hω : ω ≠ 0) :
    eval (pt1 A ω I V) Hreg + 2 * ω ^ 2 * I ^ 2 * eval (pt1 A ω I V) rawJ = 0 := by
  have e := checkProducts_sound (pt1 A ω I V) _ [] hcheck (mul_inv_cancel₀ hA) (mul_inv_cancel₀ hω)
  simp [mono_zero, egH] at e
  linear_combination e

/-- -Lreg + 480·L83 + qJ·rawJ = 0 at every regular point (L₈₃ = L + q·J). -/
theorem L_rel (A ω I V : ℝ) (hA : A ≠ 0) (hω : ω ≠ 0) :
    -eval (pt1 A ω I V) Lreg + 480 * eval (pt1 A ω I V) L83 +
      eval (pt1 A ω I V) qJ * eval (pt1 A ω I V) rawJ = 0 := by
  have e := checkProducts_sound (pt1 A ω I V) _ [] lcheck (mul_inv_cancel₀ hA) (mul_inv_cancel₀ hω)
  simp [mono_zero] at e
  linear_combination e

/-- **Regular full-speed exclusion from 19's tests with the fourth pole restored.** For A > 1, ω ≠ 0 on
either branch of V, the r₃ residue F, D = C₄₂[0] and the fifth-level tests H and L₈₃ cannot all vanish. -/
theorem regular_tests_excluded (A ω I V : ℝ) (hA : 1 < A) (hω : ω ≠ 0)
    (hV : V = 0 ∨ 4 * V = ω * (1 - 2 * A * I ^ 2))
    (hF : eval (pt1 A ω I V) rawF = 0) (hD : eval (pt1 A ω I V) rawD = 0)
    (hH : eval (pt1 A ω I V) Hreg = 0) (hL : eval (pt1 A ω I V) L83 = 0) : False := by
  have hA0 : A ≠ 0 := by positivity
  have hI : I ≠ 0 := by
    rintro rfl
    exact rawF_I0 A ω V hA hF
  have hJ : eval (pt1 A ω I V) rawJ = 0 := by
    have h := H_rel A ω I V hA0 hω
    rw [hH, zero_add] at h
    have hc : 2 * ω ^ 2 * I ^ 2 ≠ 0 := by positivity
    exact (mul_eq_zero.mp h).resolve_left hc
  have hLreg : eval (pt1 A ω I V) Lreg = 0 := by
    have h := L_rel A ω I V hA0 hω
    rw [hL, hJ] at h
    linear_combination -h
  exact regular_L_excluded A ω I V hA hω hV hF hD hJ hLreg

end QS.Projected.FullPole
