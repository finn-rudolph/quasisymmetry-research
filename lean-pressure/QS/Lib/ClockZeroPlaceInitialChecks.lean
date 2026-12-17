module

public import QS.Lib.ClockZeroPlaceLoss

public section

namespace QS.ClockCurve.Curve.ZeroPlace.Code

theorem initial : Initial := by
  constructor <;> decide +kernel

theorem losses : Loss := by
  constructor <;> decide +kernel

end QS.ClockCurve.Curve.ZeroPlace.Code
