module

public import QS.Defs.PressureClock

@[expose] public section

namespace QS

open Pressure

/-- [cba99382], X313 25E as split in M329 NL2a §2.
At a dependent P5 center with early activity the linear and high cubic
pairs vanish and both shifted variables have zero Taylor series. -/
def EarlyPairConic : Prop :=
  ∀ (d : PressureData) (J : Set ℝ), d.RegularOn J → d.CompatibleOn J →
    ∀ s ∈ J, TaylorRowsThrough d s 3 → d.ActiveThroughAt s 2 →
      IsAlgebraic (d.clockField s) (taylorAt d.k s) →
        ¬d.modes.ActiveAt s 1 1 ∧ ¬d.modes.ActiveAt s 3 3 ∧
          taylorAt d.pD s = 0 ∧ taylorAt d.Yc s = 0

end QS
