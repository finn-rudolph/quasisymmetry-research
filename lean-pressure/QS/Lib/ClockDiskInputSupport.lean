module

public import QS.Lib.ClockDiskInputQ4

/-! No slot added for the free solve occurs in the unsolved shape. -/

public section

namespace QS.PressurePlace.Quartic

-- The complete shape has long sparse coefficient lists.
set_option maxRecDepth 1000000 in
theorem checked_support : supportF = true := by decide +kernel

end QS.PressurePlace.Quartic
