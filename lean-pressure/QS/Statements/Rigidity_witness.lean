module

public import QS.Defs.FillingExamples
public import QS.Defs.QuasisymmetricFilling

@[expose] public section

namespace QS

open FillingExample

/-- Tests for `QS.Rigidity` in `statements/Rigidity.md`, Witnesses: the two fillings of
`statements/AngularRigidity.md` and the force-free test of `statements/ForceFreeProfile.md`.
Quasisymmetric fillings exist at constant pressure with zero curl, with pressure gradient
nonzero off the axis, and with a nowhere-zero nonconstant force-free multiplier. The resonant
filling has the stated circle, rotation and preferred phase. In the two explicit fillings no
torus has constant strength. -/
def Rigidity_witness : Prop :=
  (∀ p₀ : ℝ,
    IsQuasisymmetricFilling U Γ resonant (fun _ => p₀) s I ∧
    ∀ x ∈ U, curl resonant x = 0) ∧
  IsAxisCircle Γ 0 north 1 ∧ IsRotationSymmetry U Γ resonant s I 0 north ∧
  (∀ t ∈ I, ¬ HasConstantStrength (leaf (U \ Γ) s t) resonant ∧
    HasPreferredPhase (leaf (U \ Γ) s t) resonant s 0 north 1) ∧
  (∀ p₀ : ℝ,
    IsQuasisymmetricFilling U Γ varying (pressure p₀) s I ∧
    ∀ x ∈ U \ Γ, gradient (pressure p₀) x ≠ 0) ∧
  (∀ t ∈ I, ¬ HasConstantStrength (leaf (U \ Γ) s t) varying) ∧
  ∃ (V Δ : Set E3) (B : E3 → E3) (σ : E3 → ℝ) (J : Set ℝ) (μ : E3 → ℝ),
    IsQuasisymmetricFilling V Δ B (fun _ => 0) σ J ∧
    (∀ x ∈ V, curl B x = μ x • B x ∧ μ x ≠ 0) ∧
    ∃ x ∈ V \ Δ, ∃ y ∈ V \ Δ, μ x ≠ μ y

end QS
