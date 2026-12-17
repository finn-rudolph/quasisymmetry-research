module

public import QS.Lib.ClockOrdinaryPoleDivergentPlan

namespace QS.ClockCurve.Curve.OrdinaryPole.Series.Divergent

/-- Fractional coefficient test in the two indicial equations. -/
public theorem frac_verified : fracTests = true := by decide +kernel

/-- Direct kernel computation from the existing four rows. -/
public theorem verified : checkAll = true := by decide +kernel

end QS.ClockCurve.Curve.OrdinaryPole.Series.Divergent
