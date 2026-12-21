module

public import QS.Defs.PressureFifthSlots

@[expose] public section

namespace QS

open Pressure

/-- [b2332274, dca0c785], X313 23H, X324 NL1a §4.
Every half-speed representation at P5 with the selection rule has nonzero B. -/
def HalfSpeedTest : Prop :=
  ∀ (d : PressureData) (J : Set ℝ), J.Nonempty → IsPreconnected J → d.RegularOn J →
    d.CompatibleOn J → P5 d J → ∀ A ω l₀ U V : ℝ, d.HasConicOn J 2 A ω l₀ →
      d.HasLowerWaveOn J 2 A ω U V → ∀ t : FifthSlots d J ω, t.B A ≠ 0

end QS
