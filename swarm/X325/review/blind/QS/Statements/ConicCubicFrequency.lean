module

public import QS.Defs.PressureConic

@[expose] public section

namespace QS

def ConicCubicFrequency : Prop :=
  ∀ (d : PressureData) (J : Set ℝ), J.Nonempty → IsPreconnected J → d.RegularOn J →
    ∀ a A ω l₀ : ℝ, d.HasConicTypeOn J a A ω l₀ →
      d.modes.AbsentOn J 1 1 → (a ≠ 1 → d.modes.AbsentOn J 2 2) →
      (∀ l ∈ J, Pressure.C d 4 3 l = 0) →
        (a ≠ 2 → d.modes.AbsentOn J 3 1) ∧ (a = 1 → d.modes.AbsentOn J 3 3)

end QS
