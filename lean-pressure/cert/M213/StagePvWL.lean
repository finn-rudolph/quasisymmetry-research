import QS.Lib.PressureQuarticTables

/-! M213, replay of `QS.PressureQuartic.pvWL_check` alone (M213's `QS/Lib/PressureQuarticStagePvWL.lean`, proved there
by the same `decide +kernel`; the evaluation exceeds the workstation's 4 GB, so it runs on the cluster).
Outside `QS/`, so `check.sh` does not build it. Run
from `lean-pressure/` (after `lake build QS.Lib.PressureQuarticTables`):

    /usr/bin/time -v lake env lean cert/M213/StagePvWL.lean

Exit 0 and no error: the statement holds. M220: since the keyed route replaced this check in the ordinary build, the
module `QS/Lib/PressureQuarticStagePvWL.lean` is no longer in `QS/`, so the `example` states `pvWL_check`'s type
verbatim (before: `type_of% @pvWL_check`); `cert/M220/RouteM213.lean` replays M213's whole route with the same
statement. -/

open QS.Cert QS.PressureInput QS.PressureQuartic

-- The evaluation recurses deeper than the default `maxRecDepth` (512): "(kernel) deep recursion detected".
set_option maxRecDepth 1000000 in
example : eqvO (comp (wPv a4L b4L) 1) wvLL = true := by decide +kernel
