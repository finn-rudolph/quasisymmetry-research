module

public import QS.Defs.TStarGradings

@[expose] public section

namespace QS

open TStar

/-- Graph 5d4db2d5, M160 §3 adapting M148 §§1–4. At the guarded profile, an invariant
threefold on which the nine charged rows vanish and t varies dominates the position torus. -/
def ThreefoldDominance : Prop :=
  ∀ k : Constants ℂ, k.dl * k.hF ≠ 0 →
    ∀ I : Ideal ChartRing, I.IsPrime → IsDStable k I → nineRowIdeal k ≤ I →
      ¬ ConstMod I (coord .t) → trdegMod I = 3 → DominatesPositions I

end QS
