module

public import QS.Defs.AngularAction

/-! Physical curvature and axial values. See statements/AxialStrength.md,
X162/geometry §2, Q5 §2a and [5a3f3149]. -/

@[expose] public section

namespace QS

/-- The arclength tangent field T on the nonvanishing region. -/
noncomputable def fieldTangent (B : E3 → E3) (x : E3) : E3 := ‖B x‖⁻¹ • B x

/-- The curvature vector of a field line, including at straight points. -/
noncomputable def fieldCurvature (B : E3 → E3) (x : E3) : E3 :=
  fderiv ℝ (fieldTangent B) x (fieldTangent B x)

/-- The axial part of 04. No angular generator is evaluated here. -/
structure HasAxialStrength (Γ : Set E3) (B : E3 → E3) (p : E3 → ℝ) (F₀ : ℝ) : Prop where
  positive : 0 < F₀
  strength_eq : ∀ x ∈ Γ, strengthSq B x = F₀
  pressure_eq : ∃ p₀ : ℝ, ∀ x ∈ Γ, p x = p₀
  pressure_critical : ∀ x ∈ Γ, fderiv ℝ p x = 0
  gradient_eq : ∀ x ∈ Γ, gradient (strengthSq B) x = (2 * F₀) • fieldCurvature B x
  curved : ∃ x ∈ Γ, 0 < ‖fieldCurvature B x‖

end QS
