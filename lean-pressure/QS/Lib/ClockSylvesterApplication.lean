module

public import QS.Lib.ClockProfileApplication
public import QS.Lib.ClockProfileShared
import QS.Lib.ClockSylvesterSound
import QS.Data.ClockSylvesterTests

/-! The two mixed-profile projections for statement 25.
The checks in QS.Data.ClockSylvesterTests use gen/clock_sylvester.py
for polynomial witnesses. Kind.tests.projection connects each of the
six checks to the matrix and the asserted exclusion. -/

public section
namespace QS.ClockProfile.Kind

theorem fast_projection (h : fast.row = fast.cachedRow) : fast.Projection :=
  tests.projection Witness.fastTests h

theorem linear_projection (h : linear.row = linear.cachedRow) : linear.Projection :=
  tests.projection Witness.linearTests h

end QS.ClockProfile.Kind
