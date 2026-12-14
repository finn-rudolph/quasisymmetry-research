module

public import QS.Defs.OrbitDisk

/-! The quotient area clause of companion 06 (lane M211). -/

public section

namespace QS

namespace PrimitiveRank

/-- In every orbit product at a core point, `B/F` projects to the Hamiltonian field of the
quotient area form, with longitudinal speed `1/A₀` at the center. -/
theorem hamiltonianProjection :
    ∀ (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
      IsAngularFilling U Γ B p s I →
        ∀ (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ) (F₀ A₀ Ψ₀ : ℝ),
          HasCoreData U Γ B p s I Φ K Ψ A a F₀ A₀ Ψ₀ →
            ∀ x ∈ Γ, ∀ X : ℝ × ℝ × ℝ → E3, IsOrbitProduct U Φ x X →
              ∃ (q j : ℝ × ℝ → ℝ) (Z : ℝ × ℝ → ℝ × ℝ),
                HasHamiltonianProjection B K Ψ X q j Z ∧ q (0, 0) = A₀⁻¹ := sorry

end PrimitiveRank

end QS
