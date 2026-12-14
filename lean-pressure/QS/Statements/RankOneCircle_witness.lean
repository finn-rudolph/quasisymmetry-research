module

public import QS.Defs.RankOneExamples

@[expose] public section

namespace QS

open FillingExample

/-- S6 controls of 06 and statements/RankOneCircle.md. Both kernel
orientations at positive sign and their doubled, reflected negative cases. -/
def RankOneCircle_witness : Prop :=
  ∀ p₀ : ℝ, (∃ d, VerticalControl p₀ d) ∧ (∃ d, RadialControl p₀ d) ∧
    DoubledControl verticalPrimitive p₀ ∧ DoubledControl radialPrimitive p₀

end QS
