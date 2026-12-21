module

import QS.Proofs.FullSpeedTestChain
import QS.Proofs.HalfSpeedTestChain
import QS.Proofs.ThirdSpeedExclusionChain
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.LinearCombination

/-! M330: the uses of this harvest's interfaces by lanes X328, X329, X330, replayed against the
current tree (not a module of the library). -/

open QS.Cert QS.Products

/-- Another point that agrees with `pt1` on the first six coordinates (X328's `Conic.base` puts one at
6 and beyond). -/
noncomputable def other (A w I V : ℝ) : ℕ → ℝ
  | 0 => A
  | 1 => A⁻¹
  | 2 => w
  | 3 => w⁻¹
  | 4 => I
  | 5 => V
  | _ => 1

-- X329/X330 `Lib/ConicFifth`: `mono_eq_prod_lt` under `open QS.Products`.
example (x : ℕ → ℝ) {m : ℕ} (hm : m < 256 ^ 22) :
    mono x m = ∏ i ∈ Finset.range 22, x i ^ digit m i := mono_eq_prod_lt _ hm

-- X329 `Proofs/FullSpeedTest`: `pt1` against another point, by `rfl` on the first six coordinates,
-- and `simp [pt1]` on `relV1`.
example (A w I V : ℝ) (p : CPoly) (hb : below 6 p = true) :
    eval (QS.FullSpeed.pt1 A w I V) p = eval (other A w I V) p := by
  exact eval_below _ _ _ _ hb (by intro i hi; interval_cases i <;> rfl)

example (A w I V : ℝ) (hv : eval (QS.FullSpeed.pt1 A w I V) QS.FullSpeed.relV1 = 0) :
    4 * V = w * (1 - 2 * A * I ^ 2) := by
  simp [QS.FullSpeed.relV1, mono_eq_prod8, Finset.prod_range_succ, digit, QS.FullSpeed.pt1] at hv
  linear_combination hv

-- X330 `Proofs/HalfSpeedTest` and X328 `Proofs/ThirdSpeedExclusion`.
example (A w I V U : ℝ) (p : CPoly) (hb : below 5 p = true) :
    eval (QS.HalfSpeed.pt1 A w I V) p = eval (other A w I U) p := by
  exact eval_below _ _ _ _ hb (by intro i hi; interval_cases i <;> rfl)

example (A w I U : ℝ) (p : CPoly) (hb : below 5 p = true) :
    eval (QS.ThirdSpeed.pt1 A w I) p = eval (other A w I U) p := by
  exact eval_below _ _ _ _ hb (by intro i hi; interval_cases i <;> rfl)

-- The names and statements the lanes apply.
#check @QS.FullSpeed.regular_tests_excluded
#check @QS.FullSpeed.rawF_I0
#check @QS.HalfSpeed.half_B_excluded
#check @QS.ThirdSpeed.third_excluded
#check @QS.HalfSpeed.rawQ_below
#check @QS.ThirdSpeed.rawS_below
