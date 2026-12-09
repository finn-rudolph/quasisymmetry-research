module

public import QS.Defs.TStarPrimes

@[expose] public section

namespace QS

open TStar

/-- Witness for `TCore`, `TCurve` and `TConstCurv` (`lean/statements/TCore.md`, Witnesses).
At some complex constants with `δ h_F ≠ 0` a prime ideal of the chart ring contains the four
rows and all their iterated derivatives and is `D`-stable; `t` is constant modulo it, it is not
moving, and its transcendence degree is 0. So the hypotheses of `TConstCurv` can be met. -/
def TParts_witness_stationary : Prop :=
  ∃ k : Constants ℂ, k.dl * k.hF ≠ 0 ∧ ∃ I : Ideal ChartRing,
    I.IsPrime ∧ J k ≤ I ∧ IsDStable k I ∧ ConstMod I (coord .t) ∧ ¬ Moving k I ∧ trdegMod I = 0

end QS
