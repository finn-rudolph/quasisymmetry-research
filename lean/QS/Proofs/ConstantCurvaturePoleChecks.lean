module
public import QS.Lib.ConstantCurvaturePoleTests

/-! Exact support and coefficient checks of the ten tests in each orientation. -/
public section
namespace QS.TStar.FixedCurvature.Pole

set_option maxRecDepth 10000
set_option Elab.async false

private theorem middle_false : Test.middle.check false = true := by decide +kernel
private theorem middle_true : Test.middle.check true = true := by decide +kernel
private theorem upper_false : Test.upper.check false = true := by decide +kernel
private theorem upper_true : Test.upper.check true = true := by decide +kernel
private theorem huge_false : Test.huge.check false = true := by decide +kernel
private theorem huge_true : Test.huge.check true = true := by decide +kernel
private theorem doubleC_false : Test.doubleC.check false = true := by decide +kernel
private theorem doubleC_true : Test.doubleC.check true = true := by decide +kernel
private theorem doubleW_false : Test.doubleW.check false = true := by decide +kernel
private theorem doubleW_true : Test.doubleW.check true = true := by decide +kernel
private theorem diagW_false : Test.diagW.check false = true := by decide +kernel
private theorem diagW_true : Test.diagW.check true = true := by decide +kernel
private theorem diagHalf_false : Test.diagHalf.check false = true := by decide +kernel
private theorem diagHalf_true : Test.diagHalf.check true = true := by decide +kernel
private theorem lowW_false : Test.lowW.check false = true := by decide +kernel
private theorem lowW_true : Test.lowW.check true = true := by decide +kernel
private theorem lowShort_false : Test.lowShort.check false = true := by decide +kernel
private theorem lowShort_true : Test.lowShort.check true = true := by decide +kernel
private theorem lowLong_false : Test.lowLong.check false = true := by decide +kernel
private theorem lowLong_true : Test.lowLong.check true = true := by decide +kernel

theorem Test.checked (s : Test) (left : Bool) : s.check left = true := by
  cases s <;> cases left
  · exact middle_false
  · exact middle_true
  · exact upper_false
  · exact upper_true
  · exact huge_false
  · exact huge_true
  · exact doubleC_false
  · exact doubleC_true
  · exact doubleW_false
  · exact doubleW_true
  · exact diagW_false
  · exact diagW_true
  · exact diagHalf_false
  · exact diagHalf_true
  · exact lowW_false
  · exact lowW_true
  · exact lowShort_false
  · exact lowShort_true
  · exact lowLong_false
  · exact lowLong_true

end QS.TStar.FixedCurvature.Pole
