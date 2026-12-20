module

public import QS.Defs.FamilyTranslation

@[expose] public section

namespace QS

/-- B4.4, M280 split §3 and proofs/B4.4, M181 Theorems 1–2 [f78b2eda, cb833b77].
The rotation match continues at an isodynamic surface of finite transverse order. -/
def FiniteOrderFrontier : Prop :=
  ∀ (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (X : ℝ → ℝ × ℝ → E3) (M N : ℤ) (Φ : ℝ → E3 → E3) (Z : E3 → E3) (o e : E3) (t₀ : ℝ),
    FrontierSetting V B p s I X M N Φ Z o e t₀ →
    HasFluxStrengthJet B X t₀ 0 ∧ (∃ n, ¬ HasFluxStrengthJet B X t₀ n) →
      FrontierSetting.Continues V s I Z o e t₀

end QS
