module

public import QS.Proofs.FlatFrontierLevel
public import QS.Statements.IsodynamicJoinShear

/-! Lanes M320 and X321, B4.5 sub-companion **S** (components and exact phase), M280 proofs/B4.5 §2 "S"
and B4.5_expansions §5. Shared with M321 (E2b).

Conventions.
* The family `d.X t u` has lifted angles `u ∈ ℝ²`; `Z` is the direction `k = (N, M)`
  (`HasAngularOrbit … 1`). An integer vector `k'` with `det(k', k) = 1` (`IsComplement`) fixes the
  angles `(θ, β)` dual to `(k', k)`: `u = θ k' + β k`, so `∂_θ` is the direction `k'`, `Z = ∂_β`.
* `K_r = ∂_θ + r Z` is the direction `k' + r k` (`slopeDir`). "`K_r f = 0` on the levels of `J`"
  is stated as invariance along that direction (`SlopeInvariant`), equivalent for smooth `f`.
* Levels are values `c` of the flux `Ψ`. `𝒪` (`active`) is the set of levels `c > 0` at which some
  derivative of `σ_a` (of order `≥ 0`) is nonzero at a point of `{Ψ = c}`; since all derivatives of
  `σ_a` along the surface of a function with zero transverse jet vanish, this is the source's
  "some transverse derivative is not identically zero on `{Ψ = c}`".
* Functions of `(ψ, m)` are functions on the chart; `X = ∂_ψ` at fixed `m` (the field `flow` of
  `Valid`), and the meridional derivative `T` of a `φ`-independent function is
  `∂_m / ⟨∂_m χ, T⟩` (`chartT`), since `T ⊥ R = ∂_φ χ`.
* `𝔏`, `𝔈^k` on components (`BoundOn`, `ModeBoundOn`): the classes of `QS.Defs.FrontierErrors`
  with the points restricted to levels in a set, uniformly over a family of (set, function) pairs.
  This is "constants independent of the component and of `r`". -/

@[expose] public section

namespace QS

namespace FlatCollar

open Set Complex
open scoped ContDiff

noncomputable section

/-- The direction `k = (N, M)` of `Z` in the lifted angles of the family. -/
def zDir (d : FlatCollar) : ℝ × ℝ := ((d.N : ℝ), (d.M : ℝ))

/-- The real vector of an integer vector. -/
def intVec (k : ℤ × ℤ) : ℝ × ℝ := ((k.1 : ℝ), (k.2 : ℝ))

/-- `det(k', k) = 1` for `k = (N, M)`. -/
def IsComplement (d : FlatCollar) (k' : ℤ × ℤ) : Prop := k'.1 * d.M - k'.2 * d.N = 1

/-- The direction of `K_r = ∂_θ + r Z`: `k' + r k`. -/
def slopeDir (d : FlatCollar) (k' : ℤ × ℤ) (r : ℝ) : ℝ × ℝ := intVec k' + r • d.zDir

/-- `𝒪`: the levels `c > 0` at which some derivative of `σ_a`, of order `≥ 0`, is nonzero at some
point of `{Ψ = c}`. -/
def active (d : FlatCollar) : Set ℝ :=
  {c | 0 < c ∧ ∃ x ∈ d.V, d.Ψ x = c ∧ ∃ j : ℕ, iteratedFDeriv ℝ j d.sigmaA x ≠ 0}

/-- `K_r f = 0` on the levels in `J`: `f` is invariant along `k' + r k` in the family angles. -/
def SlopeInvariant (d : FlatCollar) (J : Set ℝ) (k' : ℤ × ℤ) (r : ℝ) (f : E3 → ℝ) : Prop :=
  ∀ t ∈ d.I, ∀ u : ℝ × ℝ, d.Ψ (d.X t u) ∈ J → ∀ a : ℝ,
    f (d.X t (u + a • d.slopeDir k' r)) = f (d.X t u)

/-- A component of slope `r` inside the collar `(0, ε₀)`: a preconnected set of active levels on
which `K_r` kills `σ_a` and `h_a`. (S.1 provides one `r ∈ ℚ` for each component.) -/
structure IsSlopeComponent (d : FlatCollar) (ε₀ : ℝ) (k' : ℤ × ℤ) (J : Set ℝ) (r : ℝ) :
    Prop where
  sub : J ⊆ d.active ∩ Ioo 0 ε₀
  open' : IsOpen J
  preconnected : IsPreconnected J
  sigma : d.SlopeInvariant J k' r d.sigmaA
  source : d.SlopeInvariant J k' r d.source

/-- Lifts `θ_*, γ_*` of check §5: `θ ∘ G ∘ χ = θ_*(ψ, m)` and `β ∘ G ∘ χ = φ + γ_*(ψ, m)`, written
at `φ = 0` as `G(χ(ψ, m, 0)) = X_t(θ_* k' + γ_* k)` on the level `t = s(G(χ(ψ, m, 0)))`. -/
structure IsAngleLift (d : FlatCollar) (ε₀ : ℝ) (G : E3 → E3) (k' : ℤ × ℤ) (θ γ : ℝ × ℝ → ℝ) :
    Prop where
  smooth_θ : ∀ y : ℝ × ℝ, y.1 ∈ Icc 0 ε₀ → ContDiffAt ℝ ∞ θ y
  smooth_γ : ∀ y : ℝ × ℝ, y.1 ∈ Icc 0 ε₀ → ContDiffAt ℝ ∞ γ y
  lift : ∀ y : ℝ × ℝ, y.1 ∈ Icc 0 ε₀ →
    G (d.χ (y.1, y.2, 0)) = d.X (d.s (G (d.χ (y.1, y.2, 0)))) (θ y • intVec k' + γ y • d.zDir)

/-- The exact phase `S_r = r θ_* - γ_*`. -/
def phase (θ γ : ℝ × ℝ → ℝ) (r : ℝ) (y : ℝ × ℝ) : ℝ := r * θ y - γ y

/-- `b_r = √(1 + r²)`. -/
def slopeNorm (r : ℝ) : ℝ := Real.sqrt (1 + r ^ 2)

/-- The meridian point `χ(ψ, m, 0)`. -/
def base (d : FlatCollar) (y : ℝ × ℝ) : E3 := d.χ (y.1, y.2, 0)

/-- `X = ∂_ψ` at fixed `m`, on functions of `(ψ, m)`. -/
def chartX {F : Type} [NormedAddCommGroup F] [NormedSpace ℝ F] (g : ℝ × ℝ → F)
    (y : ℝ × ℝ) : F :=
  deriv (fun z => g (z, y.2)) y.1

/-- The meridional derivative `T` on `φ`-independent functions of `(ψ, m)`:
`T g = ∂_m g / ⟨∂_m χ, T⟩`. -/
def chartT {F : Type} [NormedAddCommGroup F] [NormedSpace ℝ F] (d : FlatCollar)
    (g : ℝ × ℝ → F) (y : ℝ × ℝ) : F :=
  (inner ℝ (deriv (fun z => d.χ (y.1, z, 0)) y.2) (d.frame.T (d.base y)))⁻¹ •
    deriv (fun z => g (y.1, z)) y.2

/-- `ω` of the reference frame (`P = T + ω D`), on the meridian. -/
def omega (d : FlatCollar) (y : ℝ × ℝ) : ℝ := d.frame.pitch (d.base y)

/-- `Ĉ_r = T S_r - ω`. -/
def phaseCoeff (d : FlatCollar) (θ γ : ℝ × ℝ → ℝ) (r : ℝ) (y : ℝ × ℝ) : ℝ :=
  d.chartT (phase θ γ r) y - d.omega y

/-- `Ĵ_r = T(X S_r)`. -/
def phaseJ (d : FlatCollar) (θ γ : ℝ × ℝ → ℝ) (r : ℝ) (y : ℝ × ℝ) : ℝ :=
  d.chartT (chartX (phase θ γ r)) y

/-- `ĝ_r = c² (ρ⁻² + (T S_r)²)`, with `c² = ℓ²` (`c = -ℓ` in M288's layer K). -/
def phaseG (d : FlatCollar) (θ γ : ℝ × ℝ → ℝ) (r : ℝ) (y : ℝ × ℝ) : ℝ :=
  d.frame.ℓ (d.base y) ^ 2 * ((d.frame.ρ (d.base y)) ^ 2)⁻¹ +
    d.frame.ℓ (d.base y) ^ 2 * d.chartT (phase θ γ r) y ^ 2

/-- `p'` as a function of the level: `∂_ψ (p ∘ G ∘ χ)(ψ, m, 0)` (`p` is constant on `{Ψ = ψ}`). -/
def pPrime (d : FlatCollar) (G : E3 → E3) (y : ℝ × ℝ) : ℝ :=
  deriv (fun z => d.p (G (d.base (z, y.2)))) y.1

/-- `b = |∇ψ̄|/ρ` of the reference frame, on the meridian. -/
def bRef (d : FlatCollar) (y : ℝ × ℝ) : ℝ := d.frame.b (d.base y)

/-- `H = ρ T|B_*|² / (2 b²)`, as a function on space. -/
def Hcoef (d : FlatCollar) (x : E3) : ℝ :=
  d.frame.ρ x * fderiv ℝ (fun z => ‖d.frame.star z‖ ^ 2) x (d.frame.T x) / (2 * d.frame.b x ^ 2)

/-- `τ₀, q_B` of J2: `Y = B/|B|² = τ₀ (∂_θ + q_B Z)` on every leaf of the collar. -/
def IsShearProfile (d : FlatCollar) (k' : ℤ × ℤ) (τ₀ q : ℝ → ℝ) : Prop :=
  ∀ t ∈ d.I, ∀ u : ℝ × ℝ, (strengthSq d.B (d.X t u))⁻¹ • d.B (d.X t u) =
    fderiv ℝ (d.X t) u (τ₀ t • (intVec k' + q t • d.zDir))

/-- `𝔏` (`k = 1`) or `𝔔` (`k = 2`) on the levels of a set, uniformly over a family. -/
def BoundOn (d : FlatCollar) (k : ℝ) (S : Set (Set ℝ × Signal)) : Prop :=
  (∃ η ∈ Ioc 0 d.ε, ∀ p ∈ S, ∀ y ∈ strip η, y.1 ∈ p.1 → ContDiffAt ℝ ∞ p.2 y) ∧
  ∀ (j : ℕ) (γ : ℝ), 0 < γ → γ < 1 → γ < k →
    ∃ C : ℝ, 0 < C ∧ ∃ η ∈ Ioc 0 d.ε,
      ∀ τ ∈ Ioc 0 η, ∀ p ∈ S, ∀ y ∈ strip τ, y.1 ∈ p.1 → ∀ i ≤ j,
        ‖iteratedFDeriv ℝ i p.2 y‖ ≤ C * d.F τ ^ (k - γ)

/-- `𝔈^k` on the levels of a set, uniformly over a family, with arbitrary polynomial weights. -/
def ModeBoundOn (d : FlatCollar) (k : ℝ) (S : Set (Set ℝ × Modes)) : Prop :=
  (∃ η ∈ Ioc 0 d.ε, ∀ p ∈ S, ∀ n : ℤ, n ≠ 0 →
    ∀ y : ℝ × ℝ, y.1 ∈ p.1 ∩ Icc 0 η → ContDiffAt ℝ ∞ (p.2 n) y) ∧
  ∀ (a j : ℕ) (γ : ℝ), 0 < γ → γ < 1 → γ < k →
    ∃ C : ℝ, 0 < C ∧ ∃ η ∈ Ioc 0 d.ε,
      ∀ τ ∈ Ioc 0 η, ∀ p ∈ S, ∀ n : ℤ, n ≠ 0 →
      ∀ y : ℝ × ℝ, y.1 ∈ p.1 ∩ Icc 0 τ → ∀ i ≤ j,
        |(n : ℝ)| ^ a * ‖iteratedFDeriv ℝ i (p.2 n) y‖ ≤ C * d.F τ ^ (k - γ)

end

end FlatCollar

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

/-- **S.3** (support). If `f` is `K_r`-invariant on the levels of `J` and `n r ∉ ℤ`, the `n`-th
mode of `f ∘ G` vanishes at those levels. Applied to `σ_a` and `h_a` it gives `σ_n = h_n = 0`. -/
theorem support {d : FlatCollar} (_hv : d.Valid) {ε₀ : ℝ} {G : E3 → E3} (_hG : d.IsLevelMap ε₀ G)
    {k' : ℤ × ℤ} (_hk' : d.IsComplement k') {J : Set ℝ} {r : ℝ} {f : E3 → ℝ}
    (_hc : ContinuousOn f d.V) (_hf : d.SlopeInvariant J k' r f) {n : ℤ} (_hn : ∀ z : ℤ, (n : ℝ) * r ≠ z) {y : ℝ × ℝ}
    (_hy : y.1 ∈ J ∩ Icc 0 ε₀) :
    modesOf (fun y => (f (G (d.χ y)) : ℂ)) n y = 0 := sorry

/-- The lifts of check §5 exist (`G_* D = Z`, and the family angles are a covering). -/
theorem exists_angleLift {d : FlatCollar} (_hv : d.Valid) {ε₀ : ℝ} {G : E3 → E3}
    (_hG : d.IsLevelMap ε₀ G) {k' : ℤ × ℤ} (_hk' : d.IsComplement k') :
    ∃ θ γ : ℝ × ℝ → ℝ, d.IsAngleLift ε₀ G k' θ γ := sorry

/-- **S.4, first part** (exact phase). If `f` is `K_r`-invariant on the levels of `J`, then on
those levels `(f∘G)_n(ψ, m) = e^{-in(S_r(ψ,m) - S_r(ψ,m₀))} (f∘G)_n(ψ, m₀)`. Applied to `σ_a`
and `h_a`. No condition on `n r` is needed with lifted `m`. -/
theorem phase_mode {d : FlatCollar} (_hv : d.Valid) {ε₀ : ℝ} {G : E3 → E3}
    (_hG : d.IsLevelMap ε₀ G) {k' : ℤ × ℤ} (_hk' : d.IsComplement k') {θ γ : ℝ × ℝ → ℝ}
    (_hθ : d.IsAngleLift ε₀ G k' θ γ) {J : Set ℝ} {r : ℝ} {f : E3 → ℝ}
    (_hc : ContinuousOn f d.V) (_hf : d.SlopeInvariant J k' r f) (n : ℤ) {ψ : ℝ} (_hψ : ψ ∈ J ∩ Icc 0 ε₀) (m m₀ : ℝ) :
    modesOf (fun y => (f (G (d.χ y)) : ℂ)) n (ψ, m) =
      exp (-(Complex.I * n * (phase θ γ r (ψ, m) - phase θ γ r (ψ, m₀)))) *
        modesOf (fun y => (f (G (d.χ y)) : ℂ)) n (ψ, m₀) := sorry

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
