module

public import QS.Defs.TStarPrimes

@[expose] public section

namespace QS

open TStar

/-- Witness for `TCore`, `TCurve` and `TConstCurv` (`lean/statements/TCore.md`, Witnesses).
At some complex constants with `δ h_F ≠ 0` a prime ideal of the chart ring is `D`-stable and
moving, has transcendence degree at least 2, and `t` is not constant modulo it. So every
hypothesis of `TCore` but the rows can be met with its conclusion false, and the conclusions of
`TCurve` and `TConstCurv` are not automatic for a moving `D`-stable prime. -/
def TParts_witness_moving : Prop :=
  ∃ k : Constants ℂ, k.dl * k.hF ≠ 0 ∧ ∃ I : Ideal ChartRing,
    I.IsPrime ∧ IsDStable k I ∧ Moving k I ∧ 2 ≤ trdegMod I ∧ ¬ ConstMod I (coord .t)

end QS
