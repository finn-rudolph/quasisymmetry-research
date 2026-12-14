module

public import QS.Defs.RankEstimates

/-! Open part of companion 06 (lane M211): the 1D even-profile step of the signed label. It is a
named lemma whose whole proof is `sorry`; see `swarm/M211/result.md` for what it needs and how it
is used. -/

public section

namespace QS

namespace PrimitiveRank

open scoped ContDiff in
/-- The even-function step of X162 §3 at a diameter, in one variable. A smooth `φ` with
`φ(0) = φ'(0) = 0 < φ''(0)` is the square of a smooth coordinate `ρ` with `ρ'(0) > 0`. If `f`
takes equal values wherever `φ` does, then `f ∘ ρ⁻¹` is even, hence (Whitney) a smooth function
`G` of `ρ² = φ`, smooth on `[0, δ)` with one-sided derivatives at `0`. -/
theorem even_profile :
    ∀ (f φ φ' : ℝ → ℝ) (r₀ c : ℝ), 0 < r₀ → 0 < c →
      ContDiffOn ℝ ∞ f (Set.Ioo (-r₀) r₀) → ContDiffOn ℝ ∞ φ (Set.Ioo (-r₀) r₀) → φ 0 = 0 →
      (∀ r ∈ Set.Ioo (-r₀) r₀, HasDerivAt φ (φ' r) r) → φ' 0 = 0 → HasDerivAt φ' c 0 →
      (∀ r ∈ Set.Ioo (-r₀) r₀, ∀ r' ∈ Set.Ioo (-r₀) r₀, φ r = φ r' → f r = f r') →
        ∃ (G : ℝ → ℝ) (δ r₁ : ℝ), 0 < δ ∧ 0 < r₁ ∧ r₁ < r₀ ∧ ContDiffOn ℝ ∞ G (Set.Ico 0 δ) ∧
          ∀ r ∈ Set.Icc 0 r₁, φ r < δ ∧ f r = G (φ r) := sorry

end PrimitiveRank

end QS
