module

public import QS.Lib.ClockDiskInputFiveCurve
import QS.Lib.ClockDiskInputLong
import QS.Lib.ClockDiskInputJac
import QS.Lib.ClockDiskInputSupport
import QS.Lib.ClockDiskInputFiveCompare

/-! The two shared degree-five rows of statement 25.
The checks in ClockDiskInputFiveCompare use the shared corrections from
gen/clock_disk_shape.py and both terminal coefficients
from gen/clock_disk_five.py. Neither spin, sign nor amplitude is fixed. -/

public section

namespace QS.PressurePlace.Quintic

open PressureInput Quartic

theorem five_identity {d : PressureData} {J : Set ℝ}
    (h : d.RegularOn J) (hr : d.RatesOn J) {l : ℝ} (hl : l ∈ J) :
    val (jets d) l row52 = 4320 * Pressure.C d 5 2 l ∧
    val (jets d) l row54 = 8640 * Pressure.C d 5 4 l :=
  five_of_checks checked_long checked_jac checked_support checked_five h hr hl

end QS.PressurePlace.Quintic

namespace QS.ClockCurve.Curve

open PressurePlace.Quartic PressurePlace.Quintic Cert

theorem five_input (u : Curve) (h6 : u.lvl = 4) : eval u.diskVars10 row52 = 0 ∧ eval u.diskVars10 row54 = 0 :=
  u.five_input_of_checks h6 checked_long checked_jac checked_support checked_five

end QS.ClockCurve.Curve
