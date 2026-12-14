module

public import QS.Statements.DefiniteBoozerDisk

/-! Lane M246. The Boozer disk of 17 in the **original units** (statements/DefiniteBoozerDisk.md).

`IsRawDisk U B p κ d` is `IsBoozerDisk U B p d` for the given equilibrium, with the four normalizations
`b(0) = 1`, `db(0) = du`, `G(0) = 1`, `I(0) = 0` replaced by the single condition `db(0) = κ du`. The
axial strength `b(0) = |B|` on the axis, the value `G(0) = b(0)` and `I(0) = 0` are consequences
(`DefiniteDisk.axial_G`, `angular_factor` at zero). The position `X(l, z)` uses arclength `l` of
the original axis and the original flux `ψ = |z|²/2` of `B` divided by `2π`.

`RawCovers` is `CoversCore` with the trivial change of units: the disk follows the given action,
generator, primitive and leaves themselves. The speed `g = A₀/b(0)` and `b(0)² = F₀` are consequences
(`DefiniteDiskScale`).

The local geometric construction of X162/geometry §4 and X164/audit §3 (product section, Morse
normal form of the signed primitive, the two angular corrections, the flux radius, smooth division
of the covariant form) is the open lemma `exists_raw_core`. The leaves are added in
`DefiniteDiskLeaves` after shrinking the disk. -/

@[expose] public section

namespace QS.DefiniteDisk

open scoped ContDiff
open BoozerDisk

/-- The Boozer disk of the equilibrium in its own units. Only the direction and the positive
length `κ` of the strength gradient at the center are prescribed. -/
structure IsRawDisk (U : Set E3) (B : E3 → E3) (p : E3 → ℝ) (κ : ℝ) (d : BoozerDisk) : Prop where
  flux_pos : 0 < d.δ
  g_pos : 0 < d.g
  smooth : ContDiffOn ℝ ∞ d.X d.domain
  image : d.X '' d.domain ⊆ U
  fibers : ∀ y ∈ d.domain, ∀ y' ∈ d.domain,
    d.X y = d.X y' ↔ y.2 = y'.2 ∧ ∃ a : ℤ, y.1 - y'.1 = (a : ℝ) * d.period
  positive : ∀ y ∈ d.domain, 0 < d.S y
  closed_axis : IsClosedCurve d.axis d.period
  smooth_axis : ContDiff ℝ ∞ d.axis
  unit_speed : ∀ l : ℝ, ‖deriv d.axis l‖ = 1
  curvature_pos : ∀ l : ℝ, 0 < Frenet.curvature d.axis l
  smooth_strength : ContDiffOn ℝ ∞ d.b d.disk
  strength_pos : ∀ z ∈ d.disk, 0 < d.b z
  linear_strength : ∀ z : ℝ × ℝ, fderiv ℝ d.b 0 z = κ * z.1
  smooth_radial : ContDiffOn ℝ ∞ d.β d.domain
  periodic : ∀ z ∈ d.disk, Function.Periodic (fun l => d.β (l, z)) d.period
  smooth_G : ContDiffOn ℝ ∞ d.G d.fluxes
  smooth_I : ContDiffOn ℝ ∞ d.I d.fluxes
  smooth_J : ContDiffOn ℝ ∞ d.J d.fluxes
  smooth_speed : ContDiffOn ℝ ∞ d.omega d.fluxes
  smooth_pressure : ContDiffOn ℝ ∞ d.pPhys d.fluxes
  angular_factor : ∀ h ∈ d.fluxes, d.I h = 2 * h * d.J h
  transverse : ∀ h ∈ d.fluxes, d.w h ≠ 0
  strength : ∀ y ∈ d.domain, ‖B (d.X y)‖ = d.b y.2
  pressure : ∀ y ∈ d.domain, p (d.X y) = d.pPhys (ψ y.2)
  contravariant : ∀ y ∈ d.domain, B (d.X y) = (d.S y)⁻¹ • d.W y
  jacobian : ∀ y ∈ d.domain,
    let h := ψ y.2
    d.S y = (d.G h + d.omega h * d.I h) / d.b y.2 ^ 2
  longitudinal : ∀ y ∈ d.domain, inner ℝ (B (d.X y)) (d.Xl y) = d.G (ψ y.2)
  covariant_u : ∀ y ∈ d.domain,
    inner ℝ (B (d.X y)) (d.Xu y) = y.2.1 * d.β y - y.2.2 * d.J (ψ y.2)
  covariant_v : ∀ y ∈ d.domain,
    inner ℝ (B (d.X y)) (d.Xv y) = y.2.2 * d.β y + y.2.1 * d.J (ψ y.2)

/-- `CoversCore` without a change of units. -/
structure RawCovers (U Γ : Set E3) (s : E3 → ℝ) (I : Set ℝ)
    (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (ε : ℝ) (d : BoozerDisk) : Prop where
  core : Set.range d.axis = Γ
  action : ∀ z ∈ d.disk, ∀ l t : ℝ, d.X (l + d.g * t, z) = Φ t (d.X (l, z))
  generator : ∀ y ∈ d.domain, d.g • d.Xl y = K (d.X y)
  primitive : ∀ y ∈ d.domain, ∀ v : ℝ × ℝ × ℝ,
    fderiv ℝ (Ψ ∘ d.X) y v = d.w (ψ y.2) * (y.2.1 * v.2.1 + y.2.2 * v.2.2)
  sign : ∀ h ∈ d.fluxes, 0 < ε * d.w h
  leaves : ∃ t₀ ∈ I, ∃ t : ℝ → ℝ, StrictMonoOn t (Set.Ioo 0 d.δ) ∧
    Set.BijOn t (Set.Ioo 0 d.δ) (I ∩ Set.Iio t₀) ∧
    ∀ h ∈ Set.Ioo 0 d.δ, d.X '' {y ∈ d.domain | ψ y.2 = h} = leaf (U \ Γ) s (t h)

/-- `RawCovers` without the leaves: the local part of the covering data. -/
structure RawCore (Γ : Set E3) (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (ε : ℝ)
    (d : BoozerDisk) : Prop where
  core : Set.range d.axis = Γ
  action : ∀ z ∈ d.disk, ∀ l t : ℝ, d.X (l + d.g * t, z) = Φ t (d.X (l, z))
  generator : ∀ y ∈ d.domain, d.g • d.Xl y = K (d.X y)
  primitive : ∀ y ∈ d.domain, ∀ v : ℝ × ℝ × ℝ,
    fderiv ℝ (Ψ ∘ d.X) y v = d.w (ψ y.2) * (y.2.1 * v.2.1 + y.2.2 * v.2.2)
  sign : ∀ h ∈ d.fluxes, 0 < ε * d.w h

/-- **Open.** The direct definite Boozer disk of X162/geometry §4 and X164/audit §3 in the original
units, without the leaves: a product section with `K = ∂_φ`, Morse coordinates with
`Ψ - Ψ₀ = ε|z|²/2`, the angular corrections of density and longitudinal velocity by rotation
integrals, the flux radius `√(2ψ)(cos θ, sin θ)`, the arclength `l = gφ`, the smooth division `β`
of the covariant form, and a constant rotation of `z` making `db(0)` a positive multiple of `du`.
The coverage of the complete small leaves is proved from this (`DefiniteDiskLeaves`). -/
theorem exists_raw_core :
    ∀ (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
      IsAngularFilling U Γ B p s I →
        ∀ (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ) (F₀ A₀ Ψ₀ ε : ℝ),
          HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀ →
          HasPrimitiveSignature Γ K Ψ 2 ε →
            ∃ (κ : ℝ) (d : BoozerDisk), 0 < κ ∧ IsRawDisk U B p κ d ∧ RawCore Γ Φ K Ψ ε d := sorry

end QS.DefiniteDisk
