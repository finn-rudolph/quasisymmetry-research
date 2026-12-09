module

public import QS.Defs.Pairs

@[expose] public section

namespace QS

open scoped ContDiff

def N : Prop :=
  ∀ (γ : ℝ → E3) (L : ℝ), IsClosedCurve γ L →
    ∀ (N : Set E3) (B u : E3 → E3), IsPair ∞ γ N B u →
      ∀ t : ℝ, ¬ IsEllipticAt γ B u t

end QS
