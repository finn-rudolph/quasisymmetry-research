module

public import QS.Proofs.DefiniteDiskLocal
import QS.Proofs.DefiniteDiskRotate
import QS.Proofs.DefiniteDiskChart
import QS.Proofs.DefiniteDiskTransverse
import QS.Proofs.DefiniteDiskOrient

/-! Lane M246. The open local construction and the raw disk with its local covering data.

`exists_local_disk` is the only open step of 17. It asks for the clauses of `IsBoozerChart` in the
original units and any longitudinal scale: no `S > 0` (from `B ≠ 0` and the axis:
`isOrientedChart_of`), no `w ≠ 0` (from the definite Hessian of 06 on a smaller
flux interval: `exists_local_chart`), no arclength, strength row or angular factor (a rescaling of
`l`, `b = |B∘X|`, `I = 2hJ`: `isLocalDisk_normalized`), no normalization of `db(0)` (a rotation,
`exists_linear`), no Jacobian, generator, primitive, sign, core, curvature, periodicity of `β` or
smoothness and positivity of `b` (all derived in `DefiniteDiskLocal`), and no complete small
leaves (`DefiniteDiskLeaves`). -/

@[expose] public section

namespace QS.DefiniteDisk

open BoozerDisk

/-- **Open.** The local construction of X162/geometry §4 and X164/audit §3 in the original units:
a product section with `K = ∂_φ` (the slice theorem `QS.CoreAction.exists_orbitProduct'` of
M208 gives one), Morse coordinates with `Ψ - Ψ₀ = ε|z|²/2` on the section, the angular
corrections of density and longitudinal velocity by rotation integrals, the flux radius
`√(2ψ)(cos θ, sin θ)`, the longitude `l = gφ` (any `g > 0`), and the smooth division `β` of the
covariant form. -/
theorem exists_local_disk :
    ∀ (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
      IsAngularFilling U Γ B p s I →
        ∀ (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ) (F₀ A₀ Ψ₀ ε : ℝ),
          HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀ →
          HasPrimitiveSignature Γ K Ψ 2 ε →
            ∃ d : BoozerDisk, IsBoozerChart U Γ B p Φ d := sorry

/-- The raw disk with its local covering data, from the local construction. -/
theorem exists_raw_core :
    ∀ (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
      IsAngularFilling U Γ B p s I →
        ∀ (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ) (F₀ A₀ Ψ₀ ε : ℝ),
          HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀ →
          HasPrimitiveSignature Γ K Ψ 2 ε →
            ∃ (κ : ℝ) (d : BoozerDisk), 0 < κ ∧ IsRawDisk U B p κ d ∧ RawCore Γ Φ K Ψ ε d := by
  intro U Γ B p s I hF Φ K Ψ A a F₀ A₀ Ψ₀ ε hC hsig
  obtain ⟨d₀, h₀⟩ := exists_local_disk U Γ B p s I hF Φ K Ψ A a F₀ A₀ Ψ₀ ε hC hsig
  obtain ⟨d₁, h₁⟩ := exists_local_chart hF hC hsig (isOrientedChart_of hF hC h₀)
  obtain ⟨κ, d, hκ, h, hlin⟩ := exists_linear hF hC (isLocalDisk_normalized hF hC h₁)
  exact ⟨κ, d, hκ, isRawDisk_of_local hF hC h hlin, rawCore_of_local hF hC hsig h hlin⟩

end QS.DefiniteDisk
