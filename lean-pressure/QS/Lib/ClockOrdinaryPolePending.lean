module

public import QS.Lib.ClockOrdinaryPoleComparison
public import QS.Lib.ClockOrdinaryPoleLinearCheck

/-! The steep direct kernel test is pending on the cluster. -/

namespace QS.ClockCurve.Curve.OrdinaryPole

/-- See ClockOrdinaryPoleComboCheck at c5a4959. -/
public theorem steep_check : Signed.Combo.checks = true := sorry

end QS.ClockCurve.Curve.OrdinaryPole
