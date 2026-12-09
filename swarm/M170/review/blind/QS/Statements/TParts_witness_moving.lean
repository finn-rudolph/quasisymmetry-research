module

public import QS.Defs.TStarPrimes

@[expose] public section

namespace QS

open TStar

def TParts_witness_moving : Prop :=
  ∃ k : Constants ℂ, k.dl * k.hF ≠ 0 ∧ ∃ I : Ideal ChartRing,
    I.IsPrime ∧ IsDStable k I ∧ Moving k I ∧ 2 ≤ trdegMod I ∧ ¬ ConstMod I (coord .t)

end QS
