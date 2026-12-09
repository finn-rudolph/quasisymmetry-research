module

public import QS.Defs.TStarPrimes

@[expose] public section

namespace QS

open TStar

def TConstCurv : Prop :=
  ∀ k : Constants ℂ, k.dl ≠ 0 →
    ∀ I : Ideal ChartRing, I.IsPrime → J k ≤ I → IsDStable k I →
      ConstMod I (coord .t) → ¬ Moving k I

end QS
