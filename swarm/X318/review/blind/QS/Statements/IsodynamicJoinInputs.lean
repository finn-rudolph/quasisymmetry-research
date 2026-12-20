module

public import QS.Defs.IsodynamicSlabs

@[expose] public section

namespace QS

def IsodynamicJoinInputs : Prop :=
  ∀ d : IsoJoin, d.Valid → ∀ c : ℝ, d.Center c →
    ∃ (α : ℝ → ℝ) (U : Set E3), α c = d.A d.t₀ ∧ d.Adapted α U ∧
      ∃ r₀ > 0, ∀ r ∈ Set.Ioc 0 r₀, ∀ σ : ℝ, (σ = 1 ∨ σ = -1) →
        d.Inputs α U c r σ

end QS
