module

public import QS.X90.Defs.Pairs

@[expose] public section

open scoped ContDiff

namespace QS.X90

/-- M156, `swarm/M156/composition.tex` §0, Corollary 2 (graph 2f15dd88), with smooth `B`.
No pair along a closed embedded C¹ curve is elliptic at even one point of the curve. -/
def N : Prop :=
  ∀ (Γ : ClosedCurve) (U : Set E3) (B u : E3 → E3),
    PairAlong ∞ Γ U B u → ∀ t : ℝ, ¬ EllipticAt Γ B u t

end QS.X90
