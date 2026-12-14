module

public import QS.Defs.DiskScaling
public import QS.Defs.NormalJets

@[expose] public section

namespace QS

/-- [75fd8d98, b29712d1], X162/geometry §4, disk §1, Q5 §4a, X164/audit §3.
A definite action primitive gives a normalized flux disk on the same small tori. -/
def DefiniteBoozerDisk : Prop :=
  ∀ (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
    IsAngularFilling U Γ B p s I →
      ∀ (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ) (F₀ A₀ Ψ₀ ε : ℝ),
        HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀ →
        HasPrimitiveSignature Γ K Ψ 2 ε →
          ∃ (c : DiskScale) (d : BoozerDisk),
            IsBoozerDisk (c.dilate '' U) (c.field B) (c.pressure p) d ∧
            CoversCore U Γ s I Φ K Ψ F₀ A₀ ε c d

end QS
