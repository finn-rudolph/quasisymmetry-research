import QS.Lib.PressureQuarticChecks

/-! M213, cluster replay of `QS.PressureQuartic.pu_check` (`QS/Lib/PressureQuarticChecks.lean`). Outside `QS/`, so
`check.sh` does not build it. Run from `lean-pressure/` (after `lake build QS.Lib.PressureQuarticChecks`):

    /usr/bin/time -v lake env lean cert/M213/StagePu.lean

Exit 0 and no error: the statement holds. The `example` has exactly the type of `pu_check` (`type_of%`). -/

open QS.PressureInput QS.PressureQuartic

-- The evaluation recurses deeper than the default `maxRecDepth` (512): "(kernel) deep recursion detected".
set_option maxRecDepth 1000000 in
example : type_of% @pu_check := by decide +kernel
