import QS.Lib.PressureQuarticTables

/-! M213, calibration probe (local): the cost of the component `N` of `W d F` modulo `u` inside `pu_check`, forced
by `Option.isSome` (the gcd normalization `divO` and the side checks of `DO` force every entry). Run from
`lean-pressure/`: `/usr/bin/time -v lake env lean cert/M213/ProbeW.lean`. -/

open QS.PressureInput QS.PressureQuartic

set_option maxRecDepth 1000000 in
example : (WOf 4 quarticIns (ufT 0 (Ft a4L b4L)) (ufT 1 (Ft a4L b4L))).N.isSome = true := by decide +kernel
