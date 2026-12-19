module

public import QS.Defs.QuasisymmetricFilling

/-! Rigidity of quasisymmetric equilibria with nested flux surfaces.
See `statements/Rigidity.md`; proved under stronger hypotheses in graph [fc0f10e6]. -/

@[expose] public section

namespace QS

/-- The axis is a circle and the rotations about its axis preserve the domain, the field and
every flux surface. The strength varies on the surfaces near the axis; where it varies the
helicity is the preferred one; where it is constant the preferred angles exist; and a
force-free multiplier is a smooth function of the label. -/
def Rigidity : Prop :=
  ∀ (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ),
    IsQuasisymmetricFilling U Γ B p s →
      ∃ (o e : E3) (r : ℝ),
        IsAxisCircle Γ o e r ∧
        IsRotationSymmetry U Γ B s (s '' (U \ Γ)) o e ∧
        (∃ t₀ ∈ s '' (U \ Γ), ∀ t ∈ s '' (U \ Γ), t ≤ t₀ →
          ¬ HasConstantStrength (leaf (U \ Γ) s t) B) ∧
        (∀ t ∈ s '' (U \ Γ), ¬ HasConstantStrength (leaf (U \ Γ) s t) B →
          HasPreferredHelicity (leaf (U \ Γ) s t) B s o e r) ∧
        (∀ t ∈ s '' (U \ Γ), HasConstantStrength (leaf (U \ Γ) s t) B →
          HasPreferredPhase (leaf (U \ Γ) s t) B s o e r) ∧
        ForceFreeProfileOn U Γ B s (s '' (U \ Γ))

end QS
