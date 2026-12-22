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

The package proves `QS.PressureInput.c43_input` with `c43_identified_keys` in
`QS/Lib/PressureQuarticKeyChecks.lean`. This replay checks all entries in the four tables
with `decide +kernel`. It combines these results with the eleven checks shared with the
package via `c43_of_checksS` in `QS/Lib/PressureQuarticSplit.lean`. Run from `lean-pressure/`
(after `lake build QS.Lib.PressureQuarticFinal QS.Lib.PressureQuarticStagePvD` and the other seven piece modules):

    /usr/bin/time -v lake env lean cert/M220/RouteM213.lean

Exit 0 and no `error:`: M213's route holds; the last line lists the axioms of `M213Replay.c43_identified`. -/

namespace QS.PressureQuartic.M213Replay

open QS QS.Cert QS.PressureRowModel QS.PressureInput QS.PressureQuartic

-- The evaluation recurses deeper than the default `maxRecDepth` (512): "(kernel) deep recursion detected".
set_option maxRecDepth 1000000 in
/-- Check the longitudinal correction. -/
theorem a4_check : eqvO aStage a4L = true := by decide +kernel

-- The evaluation recurses deeper than the default `maxRecDepth` (512): "(kernel) deep recursion detected".
set_option maxRecDepth 1000000 in
-- The kernel evaluation of `b4` takes about 232 s and 29 GB on the cluster (job 33062416); the default
-- `maxHeartbeats` (200000) stops it with "(kernel) deterministic timeout" (ORCH 09:12, 09:21).
set_option maxHeartbeats 4000000 in
/-- Check the Jacobian correction using the longitudinal table. -/
theorem b4_check : eqvO (bStage a4L) b4L = true := by decide +kernel

-- The evaluation recurses deeper than the default `maxRecDepth` (512): "(kernel) deep recursion detected".
set_option maxRecDepth 1000000 in
/-- Check the normal component of `wPv`. -/
theorem pvWN_check : eqvO (comp (wPv a4L b4L) 0) wvNL = true := by decide +kernel

-- The evaluation recurses deeper than the default `maxRecDepth` (512): "(kernel) deep recursion detected".
set_option maxRecDepth 1000000 in
/-- Check the binormal component of `wPv`. -/
theorem pvWL_check : eqvO (comp (wPv a4L b4L) 1) wvLL = true := by decide +kernel

/-- Identify the input jet with 360 times the physical row C₄₃ in the pilot regime. -/
theorem c43_identified : ∀ (d : PressureData) (J : Set ℝ), d.RegularOn J → d.RatesOn J → PilotRegime d →
    ∀ l ∈ J, inputValue d QS.RowLift.jet_C43_0 l = 360 * Pressure.C d 4 3 l := fun _ _ h hR hP =>
  c43_of_checksS h hR hP a4_check b4_check puN_check puL_check puT_check puD_check puSum_check pvWN_check
    pvN_check pvWL_check pvL_check pvT_check pvD_check pvSum_check c43_final

end QS.PressureQuartic.M213Replay

#print axioms QS.PressureQuartic.M213Replay.c43_identified
