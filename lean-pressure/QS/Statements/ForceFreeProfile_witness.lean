module

public import QS.Defs.Filling

@[expose] public section

namespace QS

/-- Additional test for 43–44 in `statements/ForceFreeProfile.md`, Witnesses.
An angular filling at zero pressure can have a nowhere-zero force-free
multiplier taking distinct values away from the core. -/
def ForceFreeProfile_witness : Prop :=
  ∃ (U Γ : Set E3) (B : E3 → E3) (s : E3 → ℝ) (I : Set ℝ) (μ : E3 → ℝ),
    IsAngularFilling U Γ B (fun _ => 0) s I ∧
    (∀ x ∈ U, curl B x = μ x • B x ∧ μ x ≠ 0) ∧
    ∃ x ∈ U \ Γ, ∃ y ∈ U \ Γ, μ x ≠ μ y

end QS
