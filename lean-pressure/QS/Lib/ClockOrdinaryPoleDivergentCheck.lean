module

public import QS.Lib.ClockOrdinaryPoleDivergentPlan

namespace QS.ClockCurve.Curve.OrdinaryPole.Series.Divergent

/-- Direct kernel computation from the existing four rows. -/
public theorem verified : checkAll = true := by decide +kernel

end QS.ClockCurve.Curve.OrdinaryPole.Series.Divergent
