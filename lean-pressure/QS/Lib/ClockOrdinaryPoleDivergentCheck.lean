module

public import QS.Lib.ClockOrdinaryPoleDivergentPlan

namespace QS.ClockCurve.Curve.OrdinaryPole.Series.Divergent

/-- Fractional coefficient test in the two indicial equations. -/
public theorem frac_verified : fracTests = true := by decide +kernel

-- The default budget ran out computing the four rows through M₆ and N₃
-- and eliminating the degree-eight and degree-eleven polynomials in one
-- reduction. Use the same budget as ClockDivergentCheck for this proof.
set_option maxHeartbeats 1000000000 in
/-- Direct kernel computation from the existing four rows. -/
public theorem verified : checkAll = true := by decide +kernel

end QS.ClockCurve.Curve.OrdinaryPole.Series.Divergent
