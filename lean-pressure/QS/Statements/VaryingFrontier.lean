module

public import QS.Defs.FamilyTranslation

@[expose] public section

namespace QS

/-- B4.3, M280 split §3 and proofs/B4.3, X186 §1 [22ddbfcd, cb833b77].
The rotation match continues at a surface where the strength varies. -/
def VaryingFrontier : Prop :=
  ∀ (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ)
    (X : ℝ → ℝ × ℝ → E3) (M N : ℤ) (Φ : ℝ → E3 → E3) (Z : E3 → E3) (o e : E3) (t₀ : ℝ),
    FrontierSetting V B p s I X M N Φ Z o e t₀ →
    ¬ HasFluxStrengthJet B X t₀ 0 →
      FrontierSetting.Continues V s I Z o e t₀

end QS
