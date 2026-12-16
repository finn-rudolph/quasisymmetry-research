module

public import QS.Lib.ClockDiskInputFive

/-! Direct comparison of C₅₂ and C₅₄ with the same degree-five curl.
The two rows are generated in gen/clock_disk_five.py. -/

public section

namespace QS.PressurePlace.Quintic

-- One joint reduction from the fourth pivot through the entire fifth correction.
set_option maxHeartbeats 1000000000 in
set_option maxRecDepth 2000000 in
theorem checked_five : checkFive = true := by decide +kernel

end QS.PressurePlace.Quintic
