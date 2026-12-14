import QS.Lib.PressureQuarticTables

/-! M213, calibration probe (local): the cost of the `N` term of the dot product in `pu_check` (`W.N · ∂u F.N`
filtered at `u`-degree 0, with `W.N` computed as in `ProbeW.lean`), forced by `Option.isSome`. Run from
`lean-pressure/`: `/usr/bin/time -v lake env lean cert/M213/ProbeDotN.lean`. -/

open QS.PressureInput QS.PressureQuartic

set_option maxRecDepth 1000000 in
example : (mulRU 0 4 (WOf 4 quarticIns (ufT 0 (Ft a4L b4L)) (ufT 1 (Ft a4L b4L))).N
    (XuO (ufT 1 (Ft a4L b4L))).N).isSome = true := by decide +kernel
