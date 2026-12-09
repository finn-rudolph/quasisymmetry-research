module

public import QS.Defs.Levels
public import Mathlib.Analysis.Calculus.Gradient.Basic

@[expose] public section

namespace QS

open scoped ContDiff

/-- The frozen quadrupole is the multipole `c₂` of a potential: `swarm/M156/composition.tex` §1, Axis data
(`Q := c₂`) = `swarm/M126/lane/result.md` §4.1, Lemma 4.1 = `swarm/M145/hierarchy.md` §2, Dictionary;
`rounds/R19/formalization_plan/plan.md`, H2.
If `B = ∇χ` on an open set `N` on which `B` is `C^∞`, then at every point `σ(s)` of `N` and for all vectors
`e₁(s)`, `e₂(s)`, the quadrupole `Q(s)` of `B` is twice the coefficient of `ζ̄²` of `χ(σ(s) + y₁ e₁ + y₂ e₂)`. -/
def QuadrupoleIsC2 : Prop :=
  ∀ (N : Set E3) (B : E3 → E3) (χ : E3 → ℝ), IsOpen N → ContDiffOn ℝ ∞ B N →
    (∀ x ∈ N, HasGradientAt χ (B x) x) →
      ∀ (σ e₁ e₂ : ℝ → E3) (s : ℝ), σ s ∈ N →
        multipole χ σ e₁ e₂ 2 s = quadrupole B σ e₁ e₂ s

end QS
