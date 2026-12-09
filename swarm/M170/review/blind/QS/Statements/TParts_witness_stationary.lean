module

public import QS.Defs.TStarPrimes

@[expose] public section

namespace QS

open TStar

def TParts_witness_stationary : Prop :=
  ∃ k : Constants ℂ, k.dl * k.hF ≠ 0 ∧ ∃ I : Ideal ChartRing,
    I.IsPrime ∧ J k ≤ I ∧ IsDStable k I ∧ ConstMod I (coord .t) ∧ ¬ Moving k I ∧ trdegMod I = 0

end QS
