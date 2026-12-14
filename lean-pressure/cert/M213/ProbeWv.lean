import QS.Lib.PressureQuarticTables

/-! M213, calibration probe (local): the cost of the component `N` of `W d F` modulo `u²` (as in `pvPiece`),
forced by `Option.isSome`. Run from `lean-pressure/`: `/usr/bin/time -v lake env lean cert/M213/ProbeWv.lean`. -/

open QS.PressureInput QS.PressureQuartic

set_option maxRecDepth 1000000 in
example : (comp (wPv a4L b4L) 0).isSome = true := by decide +kernel
