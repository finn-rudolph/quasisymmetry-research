module

public import QS.Defs.PressureArc

@[expose] public section

namespace QS

/-- [dca0c785], X152 cubic §5 and X162 REVIEW item 7.
On a smooth compatible P6 interval, particular degrees one and two
force both cubic harmonics to vanish, with all allowed quartics retained. -/
def CubicFirstExclusion : Prop :=
  ∀ (d : PressureData) (J : Set ℝ), J.Nonempty → IsPreconnected J → d.RegularOn J →
    d.CompatibleOn J → d.ParticularThrough J 2 → Pressure.P6 d J → d.ParticularThrough J 3

end QS
