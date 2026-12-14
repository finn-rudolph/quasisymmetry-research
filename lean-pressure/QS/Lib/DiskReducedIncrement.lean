module

public import QS.Lib.DiskTerminal
import Mathlib.Algebra.Field.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp

/-! # The second-pair increment of X151's reduced row `M`

Pilot G, companion 19. X151 defines the reduced row
`M = Q₃ + MC₀ C₃₂ + MC₁ D C₃₂ + MQ₀ Q₂ + MQ₁ D Q₂ + MQ₂ D² Q₂` with the multipliers of
`swarm/X151/row_lifts.txt` (lines `MC0`, `MC1`):
`MC₀ = -14 ki⁴ n + 16 ki² Y + 4 ki² I₂ - 4 ni x p + 2 n`, `MC₁ = 2 ni x`, where `ki = 1/k`, `ni = 1/n`,
`x = -nσ`, `p = D log k + x` and `Y = τ - I₂ + n/k²` (`cartesian.py`: `T0 = Y`, `P0 = p`).

With no first pair, a second (quadratic) transported pair changes `Q₂` by nothing, `C₃₂` and `Q₃` by the
increments of `QS.DiskTerminal.increments_three`. Since the multipliers depend only on the lower state, the
change of `M` is `δQ₃ + MC₀ δC₃₂ + MC₁ D δC₃₂`. The theorem below computes it from the curl of the actual
variation (not from the table) and obtains the formula of `swarm/X152/REVIEW.md` ("Equations and pilot"):
`δM = 2cP + 2dxp/n - 8dY/K + 7dn/K² - 2dI₂/K + 2dn`, `P = D log k`, `K = k²`, written here with the pair
`(a, b)` of `increments_three` in place of X152's `(c, d)`. -/

@[expose] public section

namespace QS.DiskTerminal

open DiskRing

variable {F : Type*} [Field F] [CharZero F] (S : DiskRing F)

/-- **The second-pair increment of the reduced row `M`** (X151 multipliers, X152 REVIEW formula). With
`Q₃ = 2 n e₀ / 4` and `C₃₂ = e₂ / 4` read from the curl of `increments_three` after solving its `e₁ = 0`,
`δQ₃ + MC₀ δC₃₂ + MC₁ D δC₃₂ = 2aL + 2b x p / n - 8bY/k² + 7bn/k⁴ - 2bI₂/k² + 2bn`. -/
theorem reducedM_second_pair {n ni k ki τ σ L s1 f f1 a b I2 : F} (hk : k * ki = 1) (hni : n * ni = 1)
    (hn : S.IsAxial n) (hkc : S.IsAxial k) (hkic : S.IsAxial ki) (hτ : S.IsAxial τ)
    (hσ : S.IsAxial σ) (hL : S.IsAxial L) (hs1 : S.IsAxial s1) (hf : S.IsAxial f)
    (hf1 : S.IsAxial f1) (ha : S.IsAxial a) (hb : S.IsAxial b)
    (hDk : S.D k = k * L) (hDσ : S.D σ = s1) (hDf : S.D f = f1) (hDn : S.D n = 0)
    (hDa : S.D a = -(2 * n * b)) (hDb : S.D b = 2 * n * a)
    (hsolve : -(6 * n * k * f) - 4 * a = 0) :
    let e0 := 3 * k * (f1 + (2 * n * σ - L) * f) + 2 * b
    let e2 := -(2 * b)
    let x := -(n * σ)
    let p := L + x
    let Y := τ - I2 + n * ki ^ 2
    let MC0 := -14 * ki ^ 4 * n + 16 * ki ^ 2 * Y + 4 * ki ^ 2 * I2 - 4 * ni * x * p + 2 * n
    let MC1 := 2 * ni * x
    2 * n * e0 / 4 + MC0 * (e2 / 4) + MC1 * S.D (e2 / 4) =
      2 * a * L + 2 * b * x * p * ni - 8 * b * Y * ki ^ 2 + 7 * b * n * ki ^ 4 - 2 * b * I2 * ki ^ 2
        + 2 * b * n := by
  intro e0 e2 x p Y MC0 MC1
  obtain ⟨-, -, hQ⟩ := increments_three S hk hn hkc hkic hτ hσ hL hs1 hf hf1 ha hb hDk hDσ hDf hDn hDa hDb
  have hQ3 := hQ hsolve
  have hquarter : ∀ z : F, S.D (z / 4) = S.D z / 4 := fun z => by
    have h : S.D z = 4 * S.D (z / 4) := by
      conv_lhs => rw [show z = 4 * (z / 4) by ring]
      rw [Derivation.leibniz, deriv_ofNat, smul_eq_mul, smul_eq_mul, mul_zero, add_zero]
    rw [h]
    ring
  have hDe2 : S.D (e2 / 4) = -(n * a) := by
    rw [hquarter]
    simp only [e2, map_neg, Derivation.leibniz, deriv_ofNat, smul_eq_mul, mul_zero, add_zero, hDb]
    ring
  rw [hDe2]
  simp only [e0, e2, x, p, Y, MC0, MC1]
  linear_combination (1 / 4 : F) * hQ3 + (2 * n * σ * a) * hni

end QS.DiskTerminal
