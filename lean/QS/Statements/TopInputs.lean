module

public import QS.Defs.AxisData
public import QS.Defs.Pairs
public import QS.Defs.Profile

@[expose] public section

namespace QS

open scoped ContDiff

/-- M156, `swarm/M156/composition.tex` §§2–3 (field step and flow box; graph [f27f23fa], M156 Theorem 1), in the form of
`hTop` in M171's `QS.N_of_inputs_of_flowBox` (`swarm/M171/REVIEW.md`, A3).
A pair elliptic at one point of a closed curve yields a pair along the same curve, a unit-speed
field line with a Bishop frame on all of ℝ, local profiles through every parameter, and one
profile with negative F-derivative at (1, 0) along a nonempty arc. -/
def TopInputs : Prop :=
  ∀ (γ : ℝ → E3) (L : ℝ), IsClosedCurve γ L →
    ∀ (N : Set E3) (B u : E3 → E3), IsPair ∞ γ N B u → ∀ t₀ : ℝ, IsEllipticAt γ B u t₀ →
      ∃ (N' : Set E3) (B' u' : E3 → E3) (σ e₁ e₂ : ℝ → E3),
        IsPair ∞ γ N' B' u' ∧ IsAxisArc γ B' σ Set.univ ∧ IsBishopFrameOn σ e₁ e₂ Set.univ ∧
        (∀ s₀ : ℝ, ∃ (a b : ℝ) (U : Set E3) (h w : ℝ × ℝ → ℝ),
          s₀ ∈ Set.Ioo a b ∧ IsProfile B' U h w ∧ σ '' Set.Ioo a b ⊆ U) ∧
        ∃ (a b : ℝ) (U : Set E3) (h w : ℝ × ℝ → ℝ),
          (Set.Ioo a b).Nonempty ∧ IsProfile B' U h w ∧ σ '' Set.Ioo a b ⊆ U ∧ partialFG h 1 0 (1, 0) < 0

end QS
