module

public import QS.Statements.FlatFrontierEstimates
public import QS.Proofs.ZeroJoinMeridian

/-! Lanes M320 and X321, B4.5 sub-companion **G** (the level map), M280 proofs/B4.5 §2 "G" and
B4.5_expansions §1. Shared with M321 (E2b).

* `FlatCollar.frame`: the reference frame of X186 proof §3 (`Meridian` of ZeroJoinMeridian) for
  the averaged flux `ψ̄ = d.mean` and the pairing profile `A`.
* `FlatCollar.IsLevelMap d ε₀ G`: G.1–G.4 for a map `G` on the slab `D_{ε₀}`.
* `FlatCollar.sigma`, `FlatCollar.sourceG`: `σ = σ_a ∘ G` and `h = h_a ∘ G` in chart coordinates,
  and their azimuthal modes `sigmaMode`, `sourceMode` (the `σ_n, h_n` of the source, functions of
  `(ψ, m)`).
* `FlatFrontierLevel.exists_levelMap`: G, open (named lemma).
* `FlatCollar.IsLevelMap.mono`: a level map restricts to every shorter slab (proved).

The level map is an object that exists by a theorem; following `lean/README.md` the sub-companions
that use it quantify over it (`∀ ε₀ G, d.IsLevelMap ε₀ G → ...`). -/

@[expose] public section

namespace QS

namespace FlatCollar

open Set
open scoped ContDiff

noncomputable section

/-- The reference frame of the collar (X186 proof §3): the meridian of the averaged flux
`ψ̄ = d.mean` with the pairing profile `A`. Its fields are `R, ρ, b, ℓ, N, T, X, L, ω = pitch, …`. -/
def frame (d : FlatCollar) : Meridian := ⟨d.o, d.e, d.mean, d.A⟩

/-- `σ_a = Z log |B|²` (B4.1d). -/
def sigmaA (d : FlatCollar) : E3 → ℝ := translationSigma d.B d.Z

/-- **G** (M280 proofs/B4.5 §2). A smooth map of the slab `D_{ε₀}` into the band with
1. `Ψ ∘ G = ψ̄` and `G ∘ T_φ = Φ_φ ∘ G`;
2. `G` maps `{ψ̄ = c}` diffeomorphically onto `{Ψ = c} ∩ V` for `0 ≤ c ≤ ε₀`, `G = id` on `S₀`;
3. `G - id ∈ 𝔏`;
4. `σ_a ∘ G - σ_a ∈ 𝔔` and `h_a ∘ G - h_a ∈ 𝔔`.

"Diffeomorphically" is: smooth on an open neighbourhood of the slab, injective on the slab, with
invertible derivative at every point of the slab. -/
structure IsLevelMap (d : FlatCollar) (ε₀ : ℝ) (G : E3 → E3) : Prop where
  width : 0 < ε₀
  le_width : ε₀ ≤ d.ε
  smooth : ∃ U : Set E3, IsOpen U ∧ d.slab ε₀ ⊆ U ∧ ContDiffOn ℝ ∞ G U
  maps : ∀ x ∈ d.slab ε₀, G x ∈ d.V
  level : ∀ x ∈ d.slab ε₀, d.Ψ (G x) = d.mean x
  equivariant : ∀ x ∈ d.slab ε₀, ∀ φ : ℝ, G (rotatePoint d.o d.e φ x) = d.Φ φ (G x)
  injective : InjOn G (d.slab ε₀)
  invertible : ∀ x ∈ d.slab ε₀, Function.Bijective (fderiv ℝ G x)
  onto : ∀ c ∈ Icc 0 ε₀, G '' {x ∈ d.slab ε₀ | d.mean x = c} = {y ∈ d.V | d.Ψ y = c}
  join : ∀ x ∈ d.slab 0, G x = x
  near : ∀ i : Fin 3, d.ScalarBound 1 (fun x => G x i - x i)
  sigma : d.ScalarBound 2 (fun x => d.sigmaA (G x) - d.sigmaA x)
  source : d.ScalarBound 2 (fun x => d.source (G x) - d.source x)

/-- `σ = σ_a ∘ G` in chart coordinates `(ψ, m, φ)`. -/
def sigma (d : FlatCollar) (G : E3 → E3) : Signal := fun y => (d.sigmaA (G (d.χ y)) : ℂ)

/-- `h = h_a ∘ G` in chart coordinates `(ψ, m, φ)`. -/
def sourceG (d : FlatCollar) (G : E3 → E3) : Signal := fun y => (d.source (G (d.χ y)) : ℂ)

/-- The modes `σ_n(ψ, m)` (B4.5 §1 "Modes": the `n`-th Fourier coefficient in `φ` over one turn). -/
def sigmaMode (d : FlatCollar) (G : E3 → E3) : Modes := modesOf (d.sigma G)

/-- The modes `h_n(ψ, m)`. -/
def sourceMode (d : FlatCollar) (G : E3 → E3) : Modes := modesOf (d.sourceG G)

end

/-- A level map restricts to every shorter slab. -/
theorem IsLevelMap.mono {d : FlatCollar} (hv : d.Valid) {ε₀ ε₁ : ℝ} {G : E3 → E3}
    (hG : d.IsLevelMap ε₀ G) (h₀ : 0 < ε₁) (h₁ : ε₁ ≤ ε₀) : d.IsLevelMap ε₁ G := by
  have hsub : d.slab ε₁ ⊆ d.slab ε₀ := by
    rintro _ ⟨u, ⟨hu, -⟩, rfl⟩
    exact ⟨u, ⟨⟨hu.1, hu.2.trans h₁⟩, Set.mem_univ _⟩, rfl⟩
  obtain ⟨U, hU, hsU, hGU⟩ := hG.smooth
  refine ⟨h₀, h₁.trans hG.le_width, ⟨U, hU, hsub.trans hsU, hGU⟩, fun x hx => hG.maps x (hsub hx),
    fun x hx => hG.level x (hsub hx), fun x hx => hG.equivariant x (hsub hx),
    hG.injective.mono hsub, fun x hx => hG.invertible x (hsub hx), ?_, hG.join, hG.near, hG.sigma,
    hG.source⟩
  intro c hc
  rw [← hG.onto c ⟨hc.1, hc.2.trans h₁⟩]
  congr 1
  ext x
  constructor
  · rintro ⟨hx, hxc⟩
    exact ⟨hsub hx, hxc⟩
  · rintro ⟨⟨u, ⟨hu, -⟩, rfl⟩, hxc⟩
    have hbox : u ∈ d.box :=
      ⟨⟨by linarith [hu.1, hv.width], hu.2.trans hG.le_width⟩, Set.mem_univ _⟩
    have hm : d.mean (d.χ u) = u.1 := (hv.chart u hbox).2.2.2.1
    refine ⟨⟨u, ⟨⟨hu.1, ?_⟩, Set.mem_univ _⟩, rfl⟩, hxc⟩
    rw [← hm, hxc]; exact hc.2

end FlatCollar

/-- **G** (M280 proofs/B4.5 §2, B4.5_expansions §1): a level map exists. Construction: the radial
correction `ς` by the implicit function theorem (`Ψ(Fl^X_ς y) = ψ̄(y)`), then `G(χ(ψ,m,φ)) =
Φ_φ(Fl^X_ς χ(ψ,m,0))`; G.3 by Gronwall with forcing `v`, G.2 from `|DG - I| → 0`, G.4 by rule 6. -/
theorem FlatFrontierLevel.exists_levelMap (_hC : FlatFrontierEstimates) (d : FlatCollar)
    (_hv : d.Valid) (_hjet : ∀ n, HasFluxStrengthJet d.B d.X d.t₀ n) :
    ∃ ε₀ : ℝ, ∃ G : E3 → E3, d.IsLevelMap ε₀ G := sorry

end QS
