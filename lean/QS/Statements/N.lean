module

public import QS.Defs.Pairs

@[expose] public section

namespace QS

open scoped ContDiff

/-- M156, `composition.tex` §0, Corollary 2 ([2f15dd88]), smooth-B conclusion.
No pair along a closed curve is elliptic at even one point. -/
def N : Prop :=
  ∀ (Γ : ClosedCurve) (U : Set E3) (B u : E3 → E3), IsPair ∞ Γ U B u →
    ∀ t : ℝ, ¬ EllipticAt Γ B u t

end QS
