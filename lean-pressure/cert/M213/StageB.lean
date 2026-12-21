import QS.Lib.PressureQuarticTables

/-! Replay the whole-table check for the Jacobian correction alone.
See `M213Replay.b4_check` in `cert/M220/RouteM213.lean` for its use in the C₄₃ proof.
This cluster measurement is outside the package build. From `lean-pressure/`, after
`lake build QS.Lib.PressureQuarticTables`, run

    /usr/bin/time -v lake env lean cert/M213/StageB.lean

Compare with `cert/M213/Baseline.lean` for the cost of the import alone. -/

open QS.Cert QS.PressureInput QS.PressureQuartic

-- The evaluation recurses deeper than the default `maxRecDepth` (512): "(kernel) deep recursion detected".
set_option maxRecDepth 1000000 in
-- The kernel evaluation of `b4` takes about 232 s and 29 GB on the cluster (job 33062416); the default
-- `maxHeartbeats` (200000) stops it with "(kernel) deterministic timeout" (ORCH 09:12, 09:21).
set_option maxHeartbeats 4000000 in
example : eqvO (bStage a4L) b4L = true := by decide +kernel
