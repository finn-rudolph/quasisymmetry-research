module

public import QS.Lib.ClockDiskInputQ4Curve
import QS.Lib.ClockDiskInputLong
import QS.Lib.ClockDiskInputJac
import QS.Lib.ClockDiskInputSupport
import QS.Lib.ClockDiskInputQ4Compare

/-! The unrestricted Q₄ identity on regular intervals, and the formal
identity at the clock center for the two bounded-spin tests. -/

public section

namespace QS.PressurePlace.Quartic

open PressureInput

/-- 60 times the post-solve quartic row in the variables of ClockDiskInputWide. -/
theorem q4_identity {d : PressureData} {J : Set ℝ}
    (h : d.RegularOn J) (hr : d.RatesOn J) {l : ℝ} (hl : l ∈ J) :
    val (wide d) l rowQ4 = 60 * Pressure.Q d 4 l :=
  q4_of_checks checked_long checked_jac checked_support checked_q4 h hr hl

end QS.PressurePlace.Quartic

namespace QS.ClockCurve.Curve

open PressurePlace.Quartic Cert

theorem q4_input (u : Curve) : eval u.diskVars8 rowQ4 = 0 :=
  u.q4_input_of_checks checked_long checked_jac checked_support checked_q4

end QS.ClockCurve.Curve
