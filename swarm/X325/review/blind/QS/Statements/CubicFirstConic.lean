module

public import QS.Defs.PressureConic

@[expose] public section

namespace QS

def CubicFirstConic : Prop :=
  ∀ (d : PressureData) (J : Set ℝ), J.Nonempty → IsPreconnected J → d.RegularOn J →
    d.CompatibleOn J → d.ParticularThrough J 2 → Pressure.P5 d J → ¬d.ParticularThrough J 3 →
      d.modes.AbsentOn J 3 3 ∧
        ∃ S ⊆ J, S.Nonempty ∧ IsOpen S ∧ IsPreconnected S ∧ (∀ l ∈ S, deriv d.k l ≠ 0) ∧
          ∃ A ω l₀ U V : ℝ, d.HasConicTypeOn S 2 A ω l₀ ∧ d.HasLowerWaveOn S 2 A ω U V ∧
            0 < U ^ 2 + V ^ 2

end QS
