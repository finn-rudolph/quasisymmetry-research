module

public import QS.Defs.QuasisymmetricFilling

@[expose] public section

namespace QS

/-- [fc0f10e6], X186/result (suggested paper wording), X186/proof §1 and X186/REVIEW
(filling scope, last row of the verdicts, force-free paragraph). See `statements/Rigidity.md`.
In a smooth filling whose tori have constant strength or a primitive phase, the axis is a
circle, one rotation group preserves the field and every torus, strength varies on an inner
interval, the varying tori have helicity ±(1,0) in the preferred marking, the tori of
constant strength admit that phase, and a force-free multiplier is a smooth profile. -/
def Rigidity : Prop :=
  ∀ (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
    IsQuasisymmetricFilling U Γ B p s I →
      ∃ (o e : E3) (r : ℝ),
        IsAxisCircle Γ o e r ∧
        IsRotationSymmetry U Γ B s I o e ∧
        (∃ t₀ ∈ I, ∀ t ∈ I, t ≤ t₀ → ¬ HasConstantStrength (leaf (U \ Γ) s t) B) ∧
        (∀ t ∈ I, ¬ HasConstantStrength (leaf (U \ Γ) s t) B →
          HasPreferredHelicity (leaf (U \ Γ) s t) B s o e r) ∧
        (∀ t ∈ I, HasConstantStrength (leaf (U \ Γ) s t) B →
          HasPreferredPhase (leaf (U \ Γ) s t) B s o e r) ∧
        ForceFreeProfileOn U Γ B s I

end QS
