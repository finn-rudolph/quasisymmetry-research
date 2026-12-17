module

public import QS.Lib.ClockDiskInputFiveShape

/-! Check the corrections from the quartic to the quintic pre-solve
shape, then compare the two unrestricted rows on that same shape.
Each row cancels the two derivatives before the common guard reduction. -/

public section

namespace QS.PressurePlace.Quintic

-- Each kernel check expands both scalar products and compares the full 84364- or 33493-term row.
set_option maxHeartbeats 1000000000
set_option maxRecDepth 2000000

theorem checked_52 : steps.checkColumn 2 4320 row52 = true := by decide +kernel

theorem checked_54 : steps.checkColumn 4 8640 row54 = true := by decide +kernel

theorem checked_five : checkFive = true := by
  simp only [checkFive, Bool.and_eq_true]
  exact ⟨⟨⟨⟨⟨checked_pivot4, checked_euler5⟩, checked_long5⟩, checked_jac5⟩, checked_52⟩, checked_54⟩

end QS.PressurePlace.Quintic
