module

import QS.Defs.PressureConic
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

open QS QS.PressureData

/-- D2 at a = 4/3: only the third branch is live, and `4 / 3` is real division. -/
example (d : PressureData) (J : Set ℝ) (A ω U V : ℝ) :
    d.HasLowerWaveOn J (4 / 3) A ω U V ↔
      d.modes.AbsentOn J 1 1 ∧ d.modes.AbsentOn J 2 2 ∧ d.modes.AbsentOn J 3 1 ∧
        ∀ l ∈ J,
          d.modes.a 3 3 l =
            U * ((d.kSq l - A) ^ 2 - (-(d.k l * deriv d.k l) / ω) ^ 2) -
              V * (2 * (d.kSq l - A) * (-(d.k l * deriv d.k l) / ω)) ∧
          d.modes.b 3 3 l =
            V * ((d.kSq l - A) ^ 2 - (-(d.k l * deriv d.k l) / ω) ^ 2) +
              U * (2 * (d.kSq l - A) * (-(d.k l * deriv d.k l) / ω)) := by
  have h1 : ¬ ((4 : ℝ) / 3 = 1) := by norm_num
  have h2 : ¬ ((4 : ℝ) / 3 = 2) := by norm_num
  simp only [HasLowerWaveOn, h1, h2, false_and, false_or, true_and]

/-- D1 at a = 4/3. -/
example (d : PressureData) (J : Set ℝ) (A ω l₀ : ℝ) :
    d.HasConicTypeOn J (4 / 3) A ω l₀ ↔
      1 < A ∧ ω ≠ 0 ∧ d.profiles.n = 4 / 3 * ω ∧
        ∀ l ∈ J,
          d.kSq l = A + Real.sqrt (A ^ 2 - 1) * Real.cos (2 * ω * (l - l₀)) ∧
          d.σ l = (deriv d.k l / d.k l) / ω ∧
          d.τ l = d.profiles.I₂ + (1 - 4 / 3) * A * ω - ω / d.kSq l := by
  simp only [HasConicTypeOn, or_true, true_and]

/-- D2 with a outside the three types is false. -/
example (d : PressureData) (J : Set ℝ) (A ω U V : ℝ) : ¬ d.HasLowerWaveOn J 3 A ω U V := by
  have h1 : ¬ ((3 : ℝ) = 1) := by norm_num
  have h2 : ¬ ((3 : ℝ) = 2) := by norm_num
  have h3 : ¬ ((3 : ℝ) = 4 / 3) := by norm_num
  simp only [HasLowerWaveOn, h1, h2, h3, false_and, false_or, and_false, not_false_eq_true]

/-- The statement is vacuous-proof against J = ∅ only through `J.Nonempty`: on the empty set P5 holds. -/
example (d : PressureData) : Pressure.P5 d ∅ := by
  refine ⟨⟨?_, ?_⟩, ?_⟩ <;> intro l hl <;> exact absurd hl (Set.notMem_empty l)
