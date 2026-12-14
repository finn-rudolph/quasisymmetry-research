module

public import QS.Defs.ActionAverage

@[expose] public section

namespace QS

/-- [5a3f3149, a2d18233], X162/geometry §§1–2, X165/fields §§1,6 and X164/audit.
Any given regular angular action has the transported defect and smooth weighted
potential, with the spatial identities on the whole solid given a free extension. -/
def AngularDefect : Prop :=
  (∀ (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
    IsRegularBand V B p s I → HasAngularLeaves V B s I →
      ∀ (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ),
        IsRegularAngularAction V B s I Φ K Ψ A a → HasRegularDefect V B p s Φ K Ψ a) ∧
  (∀ (U Γ : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
    IsAngularFilling U Γ B p s I →
      ∀ (Φ : ℝ → E3 → E3) (K : E3 → E3) (Ψ : E3 → ℝ) (A a : ℝ → ℝ),
        IsExtendedAngularAction U Γ B s I Φ K Ψ A a →
          HasAngularIdentities U B p Φ K Ψ ∧
          ∀ x ∈ Γ, currentDefect B Φ x = 0 ∧ defectPotential B Φ x = 0)

end QS
