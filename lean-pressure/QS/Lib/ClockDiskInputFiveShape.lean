module

public import QS.Lib.ClockDiskInputFive

/-! Equations defining the common change of shape in ClockDiskInputShape.
Each correction is checked once and shared by the two terminal columns. -/

public section

namespace QS.PressurePlace.Quintic

-- Kernel reduction checks the quartic pivot and all 425796 terms of the three quintic corrections.
set_option maxHeartbeats 1000000000
set_option maxRecDepth 2000000

theorem checked_pivot4 : steps.checkPivot = true := by decide +kernel

theorem checked_euler5 : steps.checkEuler = true := by decide +kernel

theorem checked_long5 : steps.checkNormal = true := by decide +kernel

theorem checked_jac5 : steps.checkBinormal = true := by decide +kernel

end QS.PressurePlace.Quintic
