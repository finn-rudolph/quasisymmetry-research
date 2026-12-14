module

public import QS.Proofs.ResonantBandScalars
public import QS.Proofs.ResonantBandFrenet
import QS.Proofs.ResonantBandOrbit
import QS.Proofs.ResonantBandPairing
import QS.Proofs.AngularDefectFlow

/-! The zero integral `∮ y/w dl = 0` (S6 lines 692–698, Q5 §3b), for companion 32 (lane M252). -/

public section

namespace QS.ResonantBand

open scoped ContDiff

noncomputable section

variable {V : Set E3} {B : E3 → E3} {p s : E3 → ℝ} {I : Set ℝ} {Φ : ℝ → E3 → E3}
  {K : E3 → E3} {Ψ : E3 → ℝ} {A a : ℝ → ℝ}

/-- S6 692–698: on the closed field line `γ(u) = Φ(μu)x₀`, `μ = |B(x₀)|/c`, of period
`P = 2π/|μ|`, the integral of `y/w = (τ - λ/2)/k²` over a period vanishes. -/
theorem zero_integral (hband : IsRegularBand V B p s I)
    (hleaves : HasAngularLeaves V B s I) (hact : IsRegularAngularAction V B s I Φ K Ψ A a)
    {D : Set ℝ} (hD : IsBandInterval I D) (hzero : ∀ t ∈ D, a t = 0)
    {c : ℝ} (hc : c ≠ 0) (hAc : ∀ t ∈ D, A t = c) {x0 : E3} (hx0 : x0 ∈ V) (hx0D : s x0 ∈ D) :
    ∫ u in (0 : ℝ)..(2 * Real.pi / |‖B x0‖ / c|),
      driftY (unitField B) (logStrength B) (Φ (‖B x0‖ / c * u) x0) /
        curvSq (logStrength B) (Φ (‖B x0‖ / c * u) x0) = 0 := sorry

end

end QS.ResonantBand
