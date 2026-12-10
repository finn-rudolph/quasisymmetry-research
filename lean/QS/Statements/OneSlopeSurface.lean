module

public import QS.Defs.TStarPrimes

@[expose] public section

namespace QS

open TStar

/-- `swarm/M176/K4_sheet.md` §2.8 [5dc10038], first half of `swarm/X73/one_slope.md`.
If one metric slope is constant on an invariant prime containing J, its dimension is at most one. -/
def OneSlopeSurface : Prop :=
  ∀ k : Constants ℂ, k.dl ≠ 0 →
    ∀ I : Ideal ChartRing, I.IsPrime → J k ≤ I → IsDStable k I →
      (ConstMod I (coord .a) ∨ ConstMod I (coord .a + algebraMap ℂ ChartRing k.dl * coord .t)) →
        trdegMod I ≤ 1

end QS
