module

public import QS.Proofs.FlatFrontierDirections

/-! S.1–2 and the uniform estimates in S.4–7. -/

public section

namespace QS

namespace FlatFrontierComponents

open Set Complex FlatCollar
open scoped ContDiff

/-- **S.1 and S.2** (M280 proofs/B4.5 §2 "S"; B4.5_expansions §5). After shrinking the collar:
`𝒪` is open; on each component there is one `r ∈ ℚ` with `K_r F = K_r σ_a = K_r h_a = 0`; at
levels outside `𝒪`, `h_a` vanishes with all derivatives on the level (`σ_a` does by definition).
Uses B4.1d, 01 and J2. -/
theorem components (_hJ2 : IsodynamicJoinShear) (d : FlatCollar) (_hv : d.Valid)
    (_hjet : ∀ n, HasFluxStrengthJet d.B d.X d.t₀ n) (k' : ℤ × ℤ) (_hk' : d.IsComplement k') :
    ∃ ε₀ ∈ Ioc 0 d.ε,
      IsOpen (d.active ∩ Ioo 0 ε₀) ∧
      (∀ J ⊆ d.active ∩ Ioo 0 ε₀, IsPreconnected J → ∃ r : ℚ,
        d.SlopeInvariant J k' r (strengthSq d.B) ∧ d.SlopeInvariant J k' r d.sigmaA ∧
          d.SlopeInvariant J k' r d.source) ∧
      (∀ c ∈ Ioc 0 ε₀, c ∉ d.active → ∀ x ∈ d.V, d.Ψ x = c →
        ∀ j : ℕ, iteratedFDeriv ℝ j d.source x = 0) := sorry

/-- **S.4, second part**: on components of slope `r`, `Ĉ_r i n h_n = -(p'/b) σ_n + 𝔈²`,
uniformly in the component and in `r`. From the row (3) `B_* h = p' σ + 𝔔` and the exact phase. -/
theorem phase_source (_hC : FlatFrontierEstimates) (_hJ2 : IsodynamicJoinShear) (d : FlatCollar)
    (_hv : d.Valid) (_hjet : ∀ n, HasFluxStrengthJet d.B d.X d.t₀ n) (k' : ℤ × ℤ)
    (_hk' : d.IsComplement k') :
    ∀ ε₀ : ℝ, ∀ G : E3 → E3, d.IsLevelMap ε₀ G → ∀ θ γ : ℝ × ℝ → ℝ,
      d.IsAngleLift ε₀ G k' θ γ →
      d.ModeBoundOn 2 {p | ∃ J r, d.IsSlopeComponent ε₀ k' J r ∧
        p = (J, fun n y => (d.phaseCoeff θ γ r y : ℂ) * (Complex.I * n) * d.sourceMode G n y +
          ((d.pPrime G y / d.bRef y : ℝ) : ℂ) * d.sigmaMode G n y)} := sorry

/-- **S.5** (uniformity in the slope). The normalized `Ĉ_r/b_r`, `Ĵ_r/b_r`, `ĝ_r/b_r²` are bounded
in every `C^j` on the collar uniformly in `r ∈ ℝ`; they are affine (quadratic for `ĝ`) in the
direction `(1, r)/b_r` with fixed smooth coefficients, hence continuous in it up to `r = ±∞`; on
the join and in its `ψ`-jets, `Ĉ_r = (|B_*|²/b) τ₀ (r - q_B)` (sources (13)). -/
theorem uniform (_hJ2 : IsodynamicJoinShear) (d : FlatCollar) (_hv : d.Valid)
    (_hjet : ∀ n, HasFluxStrengthJet d.B d.X d.t₀ n) (k' : ℤ × ℤ) (_hk' : d.IsComplement k')
    {ε₀ : ℝ} {G : E3 → E3} (_hG : d.IsLevelMap ε₀ G) {θ γ : ℝ × ℝ → ℝ}
    (_hθ : d.IsAngleLift ε₀ G k' θ γ) :
    (∀ j : ℕ, ∃ C : ℝ, ∀ r : ℝ, ∀ y : ℝ × ℝ, y.1 ∈ Icc 0 ε₀ → ∀ i ≤ j,
      ‖iteratedFDeriv ℝ i (fun y => d.phaseCoeff θ γ r y / slopeNorm r) y‖ ≤ C ∧
      ‖iteratedFDeriv ℝ i (fun y => d.phaseJ θ γ r y / slopeNorm r) y‖ ≤ C ∧
      ‖iteratedFDeriv ℝ i (fun y => d.phaseG θ γ r y / slopeNorm r ^ 2) y‖ ≤ C) ∧
    (∀ r : ℝ, ∀ y : ℝ × ℝ, y.1 ∈ Icc 0 ε₀ →
      d.phaseCoeff θ γ r y / slopeNorm r =
        r / slopeNorm r * d.chartT θ y - (d.chartT γ y + d.omega y) / slopeNorm r) ∧
    ∃ τ₀ q : ℝ → ℝ, d.IsShearProfile k' τ₀ q ∧ ∀ r m : ℝ, ∀ i : ℕ,
      iteratedDeriv i (fun z => d.phaseCoeff θ γ r (z, m)) 0 =
        iteratedDeriv i (fun z => ‖d.frame.star (d.base (z, m))‖ ^ 2 / d.bRef (z, m) *
          τ₀ (d.s (G (d.base (z, m)))) * (r - q (d.s (G (d.base (z, m)))))) 0 := sorry

/-- **S.6** (sources with slope weights). For every `j`, `b_r^j σ` on the components of slope `r`
is in `𝔏`, with constants independent of `r` and of the component. -/
theorem weighted_sigma (_hC : FlatFrontierEstimates) (_hJ2 : IsodynamicJoinShear)
    (d : FlatCollar) (_hv : d.Valid) (_hjet : ∀ n, HasFluxStrengthJet d.B d.X d.t₀ n)
    (k' : ℤ × ℤ) (_hk' : d.IsComplement k') {ε₀ : ℝ} {G : E3 → E3} (_hG : d.IsLevelMap ε₀ G)
    (j : ℕ) :
    d.BoundOn 1 {p | ∃ J r, d.IsSlopeComponent ε₀ k' J r ∧
      p = (J, fun y => ((slopeNorm r ^ j : ℝ) : ℂ) * d.sigma G y)} := sorry

/-- **S.7** (`H` on components). `H = ρ T|B_*|²/(2b²)` restricted to `𝒪` is in `𝔏`. -/
theorem H_on_active (_hC : FlatFrontierEstimates) (_hJ2 : IsodynamicJoinShear) (d : FlatCollar)
    (_hv : d.Valid) (_hjet : ∀ n, HasFluxStrengthJet d.B d.X d.t₀ n) {ε₀ : ℝ} :
    d.BoundOn 1 {(d.active ∩ Ioo 0 ε₀, fun y => (d.Hcoef (d.χ y) : ℂ))} := sorry

end FlatFrontierComponents

end QS
