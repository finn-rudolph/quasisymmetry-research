import QS.Lib.PressureQuarticTables

/-! M213, replay of `QS.PressureQuartic.b4_check` alone (M213's `QS/Lib/PressureQuarticStageB.lean`, proved there by
the same `decide +kernel`; the evaluation exceeds the workstation's 4 GB, so it runs on the cluster).
Outside `QS/`, so `check.sh` does not build it. Run from
`lean-pressure/` (after `lake build QS.Lib.PressureQuarticTables`):

    /usr/bin/time -v lake env lean cert/M213/StageB.lean

Exit 0 and no error: the statement holds. M220: since the keyed route replaced this check in the ordinary build, the
module `QS/Lib/PressureQuarticStageB.lean` is no longer in `QS/`, so the `example` states `b4_check`'s type verbatim
(before: `type_of% @b4_check`); `cert/M220/RouteM213.lean` replays M213's whole route with the same statement. -/

open QS.Cert QS.PressureInput QS.PressureQuartic

-- The evaluation recurses deeper than the default `maxRecDepth` (512): "(kernel) deep recursion detected".
set_option maxRecDepth 1000000 in
-- The kernel evaluation of `b4` takes about 232 s and 29 GB on the cluster (job 33062416); the default
-- `maxHeartbeats` (200000) stops it with "(kernel) deterministic timeout" (ORCH 09:12, 09:21).
set_option maxHeartbeats 4000000 in
example : eqvO (bStage a4L) b4L = true := by decide +kernel
