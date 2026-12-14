module

public import QS.Proofs.MomentFieldDependenceChart
import QS.Lib.MomentFieldCoefficientConst
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# X156 §3, the square-root case `D = d √r` (lane M227)

`IsChart.root_false`: with `G² = -4 c ρ`, `c ≠ 0` constant (X156 (11), third shape) the chart is
impossible. X156 (13)–(15) with `U = Y²/r`, `B = U̇/2`, `j = N/(iY)`.
-/

@[expose] public section

namespace QS.PeriodicMoment

open QS.MomentField

variable {L κ : Type*} [Field L] [Algebra ℝ L] [Field κ] [Algebra ℝ κ]

namespace IsChart

variable [hL : CharZero L] [hκ : CharZero κ] {ord : L → ℚ} {coef : ℚ → L → κ} {δ : κ → κ}
  {d : L → L} {E K₀ σ μ a b : ℝ} {n : ℚ} {I r w Y N e Φ W : L}

/-- X156 (13)–(15), the square-root shape of the leading coefficient of `Y`. -/
theorem root_false (hX : IsChart ord coef δ d E K₀ σ μ a b n I r w Y N e Φ W) {c : κ}
    (hc : δ c = 0) (hc0 : c ≠ 0)
    (hsq : coef (ord Y) Y ^ 2 = -4 * c * coef 0 r)
    (hA : coef 0 r * coef (ord Y) Y * δ (δ (coef (ord Y) Y)) = c)
    (h3 : 3 * ord Y < -n) : False := sorry

end IsChart

end QS.PeriodicMoment
