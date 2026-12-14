module

public import QS.Defs.NormalJets
public import QS.Defs.CoreAction

/-! The rank and signature clause of companion 06 (lane M211). -/

public section

namespace QS

namespace PrimitiveRank

/-- One rank and one sign of the Hessian of the primitive on the whole core. -/
theorem exists_signature :
    ∀ (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
      IsAngularFilling U Γ B p s I →
        ∀ (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ) (F₀ A₀ Ψ₀ : ℝ),
          HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀ →
            ∃ (d : ℕ) (σ : ℝ), HasPrimitiveSignature Γ K Ψ d σ := sorry

end PrimitiveRank

end QS
