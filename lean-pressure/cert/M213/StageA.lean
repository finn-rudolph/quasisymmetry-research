import QS.Lib.PressureQuarticTables

/-! Replay the whole-table check for the longitudinal correction alone.
See `M213Replay.a4_check` in `cert/M220/RouteM213.lean` for its use in the C₄₃ proof.
This cluster measurement is outside the package build. From `lean-pressure/`, after
`lake build QS.Lib.PressureQuarticTables`, run

    /usr/bin/time -v lake env lean cert/M213/StageA.lean

Compare with `cert/M213/Baseline.lean` for the cost of the import alone. -/

open QS.Cert QS.PressureInput QS.PressureQuartic

-- The evaluation recurses deeper than the default `maxRecDepth` (512): "(kernel) deep recursion detected".
set_option maxRecDepth 1000000 in
example : eqvO aStage a4L = true := by decide +kernel
