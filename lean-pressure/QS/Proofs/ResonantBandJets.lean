module

public import QS.Proofs.ResonantBandScalars
import QS.Proofs.ResonantJetScalars

/-! The two jet identities of the moment argument (S6 lines 671–705, Q5 §3b), for companion 32
(lanes M252 and X187).

Both are pointwise identities for a unit divergence-free field `T` with `∇_T T = κ = ∇f`,
`T ⊥ κ ≠ 0` (`FrenetHyp`), with `V = T × κ = kL` the binormal variation of S6, primes along `T`,
`x = k'/k`, `y = τ - λ/2`, `w = k²`, `E = x² + y² + w/4`, `S = 2(yx' - xy') - (4E - w/2)y`:

* `jet_energy`: `Vλ = 4E'` (S6: Jacobi in the brackets gives `d' = V(2y/w)`, and with the binormal
  derivatives `V log k = -2xτ - τ'`, `Vτ = (x' + x² - τ² + w/2)'` and `λ' = 0`,
  `Vλ = 8xx' + 8yy' + 2xw = 4E'`; Q5 “First moment”: `Δ(Tf) = 4E' - Vλ`, and `Tf ≡ 0`);
* `jet_moment`: where `E' ≡ 0`, `VE = S'` (S6: `DE = S'` with `D = V + λT`; Q5 “Second moment”:
  in general `DE - S' = 4yE' - yVλ`).

The proof uses Jacobi with the unscaled `κ` and commutes derivatives of `κ` along `V` and `T`.
The identities hold at every point, without the action or closed orbits. The hypothesis
`Tλ ≡ 0` also follows from Hessian symmetry (`FrenetHyp.twist_along_zero`). -/

public section

namespace QS.ResonantBand

/-- S6 700–702 and Q5 §3b “First moment”: `Vλ = 4E'` with `V = T × κ`. -/
theorem jet_energy : ∀ (W : Set E3) (T : E3 → E3) (f : E3 → ℝ), FrenetHyp W T f →
    (∀ z ∈ W, fderiv ℝ (frenetTwist T) z (T z) = 0) →
      ∀ z ∈ W, fderiv ℝ (frenetTwist T) z (cross (T z) (gradient f z)) =
        4 * fderiv ℝ (energyF T f) z (T z) := by
  intro W T f h hl z hz
  change D (fun u => cross (T u) (gradient f u)) (frenetTwist T) z = 4 * D T (energyF T f) z
  rw [h.jetFrame.vl hl hz, h.energy_deriv hz T, h.drift_prime hl hz, driftY_apply, h.jetFrame.tw hz]
  ring

/-- Q5 §3b before using the first moment. -/
private theorem moment_residual {W : Set E3} {T : E3 → E3} {f : E3 → ℝ}
    (h : FrenetHyp W T f) (hl : ∀ u ∈ W, D T (frenetTwist T) u = 0) {z : E3} (hz : z ∈ W) :
    let V := fun u => cross (T u) (gradient f u)
    D V (energyF T f) z + frenetTwist T z * D T (energyF T f) z - D T (momentF T f) z =
      driftY T f z * (4 * D T (energyF T f) z - D V (frenetTwist T) z) := by
  dsimp only
  have j := h.jetFrame
  rw [h.moment_deriv hz, h.energy_deriv hz (fun u => cross (T u) (gradient f u)),
    h.energy_deriv hz T, h.drift_second hl hz, h.drift_prime hl hz, h.drift_deriv hz,
    j.vx hz, j.vτ hz, j.tw hz, j.vw hz, energyF_apply, driftY_apply]
  unfold JetFrame.coefB
  ring

/-- The current-corrected identity `(V + λT)E = S'` even before proving `E' = 0`. -/
theorem jet_moment_drift {W : Set E3} {T : E3 → E3} {f : E3 → ℝ} (h : FrenetHyp W T f)
    (hl : ∀ z ∈ W, fderiv ℝ (frenetTwist T) z (T z) = 0) {z : E3} (hz : z ∈ W) :
    fderiv ℝ (energyF T f) z (cross (T z) (gradient f z)) +
      frenetTwist T z * fderiv ℝ (energyF T f) z (T z) = fderiv ℝ (momentF T f) z (T z) := by
  have e := moment_residual h hl hz
  simp only [D, jet_energy W T f h hl z hz, sub_self, mul_zero] at e
  exact sub_eq_zero.mp e

/-- S6 702–705 and Q5 §3b “Second moment”: where `E' ≡ 0`,
`VE = S'` with `V = T × κ` (S6's `DE = S'`, `D = V + λT`). -/
theorem jet_moment : ∀ (W : Set E3) (T : E3 → E3) (f : E3 → ℝ), FrenetHyp W T f →
    (∀ z ∈ W, fderiv ℝ (frenetTwist T) z (T z) = 0) →
      (∀ z ∈ W, fderiv ℝ (energyF T f) z (T z) = 0) →
        ∀ z ∈ W, fderiv ℝ (energyF T f) z (cross (T z) (gradient f z)) =
          fderiv ℝ (momentF T f) z (T z) := by
  intro W T f h hl he z hz
  simpa only [he z hz, mul_zero, add_zero] using jet_moment_drift h hl hz

end QS.ResonantBand
