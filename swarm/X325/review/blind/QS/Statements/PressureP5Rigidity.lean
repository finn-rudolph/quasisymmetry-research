module

public import QS.Defs.PressureFifthSlots

@[expose] public section

namespace QS

def PressureP5Rigidity : Prop :=
  ∀ (d : PressureData) (J : Set ℝ), J.Nonempty → IsPreconnected J →
    d.RegularOn J → d.CompatibleOn J → (Pressure.P5 d J ∧ Pressure.Pi d J) → d.ConstantOn J

end QS
