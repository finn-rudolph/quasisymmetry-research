module

public import QS.Defs.Pairs

@[expose] public section

namespace QS

open scoped ContDiff

/-- (N): `swarm/M156/composition.tex` §0, Corollary 2, with `B` C^∞ in place of C⁶ and without the assumption
(T); graph [2f15dd88]; English text `lean/statements/N.md`.
No C^∞ pair `(B, u)` along a closed embedded C¹ curve is elliptic at a point of the curve. -/
def N : Prop :=
  ∀ (γ : ℝ → E3) (L : ℝ), IsClosedCurve γ L →
    ∀ (N : Set E3) (B u : E3 → E3), IsPair ∞ γ N B u →
      ∀ t : ℝ, ¬ IsEllipticAt γ B u t

end QS
