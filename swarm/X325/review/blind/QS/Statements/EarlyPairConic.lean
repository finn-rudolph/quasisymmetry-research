module

public import QS.Defs.PressureClock

@[expose] public section

namespace QS

open Pressure

def EarlyPairConic : Prop :=
  ∀ (d : PressureData) (J : Set ℝ), d.RegularOn J → d.CompatibleOn J →
    ∀ s ∈ J, TaylorRowsThrough d s 3 → d.ActiveThroughAt s 2 →
      IsAlgebraic (d.clockField s) (taylorAt d.k s) →
        ¬d.modes.ActiveAt s 1 1 ∧ ¬d.modes.ActiveAt s 3 3 ∧
          taylorAt d.pD s = 0 ∧ taylorAt d.Yc s = 0

end QS
