import QS.Lib.PressureQuarticFinal
import QS.Lib.PressureQuarticStagePuN
import QS.Lib.PressureQuarticStagePuL
import QS.Lib.PressureQuarticStagePuT
import QS.Lib.PressureQuarticStagePuD
import QS.Lib.PressureQuarticStagePvN
import QS.Lib.PressureQuarticStagePvL
import QS.Lib.PressureQuarticStagePvT
import QS.Lib.PressureQuarticStagePvD

/-! M220. **M213's whole-table route for `C₄₃`, as a replay outside `QS/`** (so `check.sh` does not build it; cluster
only: about 30 GB for the largest declaration, 21-29 GB each, jobs 33061312, 33062416, 33064148).

Since M220's integration, `QS.PressureInput.c43_input` comes from the keyed route (`c43_identified_keys`,
`QS/Lib/PressureQuarticKeyChecks.lean`), and M213's four modules `QS/Lib/PressureQuarticStage{A,B,PvWN,PvWL}.lean`
and their assembly `QS/Lib/PressureQuarticChecks.lean` left the ordinary build. This file keeps M213's route
available unchanged: the same four statements, proved by the same `decide +kernel` with the same options, and
M213's assembly `c43_identified` (here `M213Replay.c43_identified`) through `c43_of_checksS`, which stays in
`QS/Lib/PressureQuarticSplit.lean`, with M213's eleven other checks, which stay in `QS/`. Run from `lean-pressure/`
(after `lake build QS.Lib.PressureQuarticFinal QS.Lib.PressureQuarticStagePvD` and the other seven piece modules):

    /usr/bin/time -v lake env lean cert/M220/RouteM213.lean

Exit 0 and no `error:`: M213's route holds; the last line lists the axioms of `M213Replay.c43_identified`. -/

namespace QS.PressureQuartic.M213Replay

open QS QS.Cert QS.PressureRowModel QS.PressureInput QS.PressureQuartic

-- The evaluation recurses deeper than the default `maxRecDepth` (512): "(kernel) deep recursion detected".
set_option maxRecDepth 1000000 in
/-- M213's `a4_check` (`QS/Lib/PressureQuarticStageA.lean` before M220's integration). -/
theorem a4_check : eqvO aStage a4L = true := by decide +kernel

-- The evaluation recurses deeper than the default `maxRecDepth` (512): "(kernel) deep recursion detected".
set_option maxRecDepth 1000000 in
-- The kernel evaluation of `b4` takes about 232 s and 29 GB on the cluster (job 33062416); the default
-- `maxHeartbeats` (200000) stops it with "(kernel) deterministic timeout" (ORCH 09:12, 09:21).
set_option maxHeartbeats 4000000 in
/-- M213's `b4_check` (`QS/Lib/PressureQuarticStageB.lean` before M220's integration). -/
theorem b4_check : eqvO (bStage a4L) b4L = true := by decide +kernel

-- The evaluation recurses deeper than the default `maxRecDepth` (512): "(kernel) deep recursion detected".
set_option maxRecDepth 1000000 in
/-- M213's `pvWN_check` (`QS/Lib/PressureQuarticStagePvWN.lean` before M220's integration). -/
theorem pvWN_check : eqvO (comp (wPv a4L b4L) 0) wvNL = true := by decide +kernel

-- The evaluation recurses deeper than the default `maxRecDepth` (512): "(kernel) deep recursion detected".
set_option maxRecDepth 1000000 in
/-- M213's `pvWL_check` (`QS/Lib/PressureQuarticStagePvWL.lean` before M220's integration). -/
theorem pvWL_check : eqvO (comp (wPv a4L b4L) 1) wvLL = true := by decide +kernel

/-- M213's `c43_identified` (`QS/Lib/PressureQuarticChecks.lean` before M220's integration). -/
theorem c43_identified : ∀ (d : PressureData) (J : Set ℝ), d.RegularOn J → d.RatesOn J → PilotRegime d →
    ∀ l ∈ J, inputValue d QS.RowLift.jet_C43_0 l = 360 * Pressure.C d 4 3 l := fun _ _ h hR hP =>
  c43_of_checksS h hR hP a4_check b4_check puN_check puL_check puT_check puD_check puSum_check pvWN_check
    pvN_check pvWL_check pvL_check pvT_check pvD_check pvSum_check c43_final

end QS.PressureQuartic.M213Replay

#print axioms QS.PressureQuartic.M213Replay.c43_identified
