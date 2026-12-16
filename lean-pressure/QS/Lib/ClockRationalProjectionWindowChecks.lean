module

public import QS.Lib.ClockRationalProjectionCode

/-! Exact checks of the common denominator bounds and digit carries
for the two highest complex coefficients and three real ones. -/

public section
namespace QS.ClockCurve.Rational.Projection

theorem okQ : (Q 5).ok = true := by decide +kernel
theorem okC : C.ok = true := by decide +kernel
theorem okM : M.ok = true := by decide +kernel

end QS.ClockCurve.Rational.Projection
