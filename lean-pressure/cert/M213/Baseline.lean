import QS.Lib.PressureQuarticTables

/-! M213, measurement baseline for the replays `Stage*.lean`: the same import and no check. Run from
`lean-pressure/`: `/usr/bin/time -v lake env lean cert/M213/Baseline.lean` (time and memory of the import alone).
M220: the import was `QS.Lib.PressureQuarticChecks` (which imported the four heavy modules); since the keyed route
replaced them in `QS/`, the replays and this baseline import `QS.Lib.PressureQuarticTables`. -/
