module

public import QS.Defs.PressureArc

@[expose] public section

namespace QS

/-- [3a5e47e5], X151 level5, Theorem P and REVIEW §5.
One of the two conics describes the entire moving smooth particular P5 arc. -/
def ParticularConics : Prop :=
  ∀ (d : PressureData) (J : Set ℝ), IsPreconnected J → d.RegularOn J →
    d.MovesOn J → d.ParticularThrough J 3 → Pressure.P5 d J →
    ∃ a A ω l₀ : ℝ, d.HasConicOn J a A ω l₀

end QS
