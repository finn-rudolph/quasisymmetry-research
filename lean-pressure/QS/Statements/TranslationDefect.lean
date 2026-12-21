module

public import QS.Defs.ActionAverage
public import QS.Defs.FamilyTranslation

@[expose] public section

namespace QS

open scoped ContDiff

/-- B4.1d, M280 split §3 and proofs/B4.1, X186 §2 (1) [cb833b77].
Two zero-mean scalars govern the bracket, divergence, magnetic form and
strain relative to a rotation, including where the translation speed vanishes. -/
def TranslationDefect : Prop :=
  ∀ (V : Set E3) (B : E3 → E3) (p s : E3 → ℝ) (I : Set ℝ),
    IsRegularBand V B p s I →
    ∀ (X : ℝ → ℝ × ℝ → E3) (M N : ℤ) (Φ : ℝ → E3 → E3) (Z : E3 → E3),
    IsFamilyTranslation V B s I X M N Φ Z →
      let σ := translationSigma B Z
      (∀ x ∈ V, VectorField.lieBracket ℝ Z B x = σ x • B x ∧ divergence Z x = -σ x) ∧
      ∃ l : E3 → ℝ, ContDiffOn ℝ ∞ l V ∧
        (∀ x ∈ V, ∀ ξ : E3, lieMagneticForm B Z x ξ = l x * inner ℝ (gradient s x) ξ) ∧
        (∀ x ∈ V, fderiv ℝ l x (B x) • gradient s x = (-σ x) • gradient p x) ∧
        (∀ x ∈ V, actionMean Φ σ x = 0 ∧ actionMean Φ l x = 0) ∧
        ∀ o e : E3,
          let v := Z - rotationField o e
          ∀ x ∈ V, divergence v x = -σ x ∧
            ∀ ξ : E3, inner ℝ (fderiv ℝ v x (B x)) ξ + inner ℝ (B x) (fderiv ℝ v x ξ) =
              l x * inner ℝ (gradient s x) ξ - σ x * inner ℝ (B x) ξ

end QS
