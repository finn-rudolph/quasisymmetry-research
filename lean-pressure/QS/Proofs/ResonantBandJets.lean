module

public import QS.Proofs.ResonantBandScalars

/-! The two jet identities of the moment argument (S6 lines 671–705, Q5 §3b), for companion 32
(lane M252).

Both are pointwise identities for a unit divergence-free field `T` with `∇_T T = κ = ∇f`,
`T ⊥ κ ≠ 0` (`FrenetHyp`), with `V = T × κ = kL` the binormal variation of S6, primes along `T`,
`x = k'/k`, `y = τ - λ/2`, `w = k²`, `E = x² + y² + w/4`, `S = 2(yx' - xy') - (4E - w/2)y`:

* `jet_energy`: `Vλ = 4E'` (S6: Jacobi in the brackets gives `d' = V(2y/w)`, and with the binormal
  derivatives `V log k = -2xτ - τ'`, `Vτ = (x' + x² - τ² + w/2)'` and `λ' = 0`,
  `Vλ = 8xx' + 8yy' + 2xw = 4E'`; Q5 “First moment”: `Δ(Tf) = 4E' - Vλ`, and `Tf ≡ 0`);
* `jet_moment`: where `E' ≡ 0`, `VE = S'` (S6: `DE = S'` with `D = V + λT`; Q5 “Second moment”:
  in general `DE - S' = 4yE' - yVλ`).

Both need second derivatives of `T` and up to fourth derivatives of `f`. They hold at every point,
without the action or closed orbits. The hypothesis `Tλ ≡ 0` follows from `FrenetHyp` itself
(`div curl T = 0` with `curl T = λT + T × κ`), but on the band it is also `Bλ = 0`. -/

public section

namespace QS.ResonantBand

/-- **Open (named) lemma.** S6 700–702 and Q5 §3b “First moment”: `Vλ = 4E'` with `V = T × κ`. -/
theorem jet_energy : ∀ (W : Set E3) (T : E3 → E3) (f : E3 → ℝ), FrenetHyp W T f →
    (∀ z ∈ W, fderiv ℝ (frenetTwist T) z (T z) = 0) →
      ∀ z ∈ W, fderiv ℝ (frenetTwist T) z (cross (T z) (gradient f z)) =
        4 * fderiv ℝ (energyF T f) z (T z) := sorry

/-- **Open (named) lemma.** S6 702–705 and Q5 §3b “Second moment”: where `E' ≡ 0`,
`VE = S'` with `V = T × κ` (S6's `DE = S'`, `D = V + λT`). -/
theorem jet_moment : ∀ (W : Set E3) (T : E3 → E3) (f : E3 → ℝ), FrenetHyp W T f →
    (∀ z ∈ W, fderiv ℝ (frenetTwist T) z (T z) = 0) →
      (∀ z ∈ W, fderiv ℝ (energyF T f) z (T z) = 0) →
        ∀ z ∈ W, fderiv ℝ (energyF T f) z (cross (T z) (gradient f z)) =
          fderiv ℝ (momentF T f) z (T z) := sorry

end QS.ResonantBand
