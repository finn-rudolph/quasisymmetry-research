module

public import QS.Lib.ActiveClockFieldCorrection

/-! Last first-order identity of X152 rates, with the actual extended row. -/

public section

namespace QS.ActiveClock.Polar

open Packed

theorem correction_V :
    certified (times (const 4) (trim5 (shifted prolonged 3))) vTarget shortRules = true := by
  decide +kernel

end QS.ActiveClock.Polar
