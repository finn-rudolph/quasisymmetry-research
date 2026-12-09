module

public import QS.Defs.Pairs

@[expose] public section

namespace QS

open scoped ContDiff

def N : Prop :=
  ∀ (Γ : ClosedCurve) (U : Set E3) (B u : E3 → E3), IsPair ∞ Γ U B u →
    ∀ t : ℝ, ¬ EllipticAt Γ B u t

end QS
