module

public import QS.Lib.ClockZeroPlaceCombination

public section

namespace QS.ClockCurve.Curve.ZeroPlace.Code.Fast

theorem checks : Checks := by
  constructor <;> decide +kernel

theorem second : Second.verified = true := by decide +kernel

end QS.ClockCurve.Curve.ZeroPlace.Code.Fast
