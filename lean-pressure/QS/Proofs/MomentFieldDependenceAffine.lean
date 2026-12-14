module

public import QS.Proofs.MomentFieldDependenceChart
import QS.Lib.MomentFieldCoefficientConst
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
# X156 §3, both affine cases `D = d`, `D = d r` (lane M227)

`IsChart.affine_false`: with `G = s + t ρ`, `s t = 0` (X156 (11), first two shapes) the chart is
impossible. X156 (12): `B = K + (Ẏ + σ)(Y - rẎ) + μ E Ẏ` has `Ḃ = (Y - 2rẎ + μE - σr) Ÿ`,
`J = A + B - μ(E - r) Ẏ` and `((A + B)/w)˙ = (J/w)˙ + μ Ÿ/4`; at `s₀ = ord B` the first equation
of (8) gives `(r (B_s)')' = 0`, so `B_s` is constant (M219, no algebraic primitive of `1/r`), and
the second gives `4 B_s ι G = -64 (a + b ρ) ω²`, impossible by degree in `ρ`.
-/

@[expose] public section

namespace QS.PeriodicMoment

open QS.MomentField

variable {L κ : Type*} [Field L] [Algebra ℝ L] [Field κ] [Algebra ℝ κ]

namespace IsChart

variable [hL : CharZero L] [hκ : CharZero κ] {ord : L → ℚ} {coef : ℚ → L → κ} {δ : κ → κ}
  {d : L → L} {E K₀ σ μ a b : ℝ} {n : ℚ} {I r w Y N e Φ W : L}

/-- X156 (12), both affine shapes of the leading coefficient of `Y`. -/
theorem affine_false (hX : IsChart ord coef δ d E K₀ σ μ a b n I r w Y N e Φ W) {s t : κ}
    (hs : δ s = 0) (ht : δ t = 0) (hG : coef (ord Y) Y = s + t * coef 0 r) (hst : s * t = 0) :
    False := sorry

end IsChart

end QS.PeriodicMoment
