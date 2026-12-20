module

public import QS.Defs.IsodynamicTests

@[expose] public section

namespace QS

/-- Proposition A, M181 §3 in M287 §§1–2 and 34's four-test form [f78b2eda].
At each point of a finite-order isodynamic join with nonzero pairing
all four high-mode coefficients have some nonvanishing mixed derivative. -/
def IsodynamicJoinTests : Prop :=
  ∀ d : IsoJoin, d.Core → d.Orbit → d.a d.t₀ ≠ 0 →
    ∀ c : ℝ, d.Center c → ∀ (α : ℝ → ℝ) (U : Set E3),
      α c ≠ 0 → d.Adapted α U → d.Jets α →
      ∀ j : ℕ, d.ExactOrder α j → ∀ x ∈ d.S, d.Tests α x

end QS
