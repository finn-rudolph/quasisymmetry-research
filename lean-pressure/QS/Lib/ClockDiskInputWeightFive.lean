module

public import QS.Lib.ClockDiskInputWeight
public import QS.Data.ClockDiskInputRow52
public import QS.Data.ClockDiskInputRow54

/-! The same two guards on both unrestricted degree-five rows. -/

public section

namespace QS.PressurePlace.DiskWeight

open Quintic

set_option maxHeartbeats 10000000
set_option maxRecDepth 200000

theorem check52 : check 5 row52 = true := by decide +kernel
theorem check54 : check 5 row54 = true := by decide +kernel

end QS.PressurePlace.DiskWeight
