import QS.Lib.PressureQuarticChecks

/-! M213, replay of `QS.PressureQuartic.a4_check` alone (`QS/Lib/PressureQuarticStageA.lean`, proved there by
the same `decide +kernel`; the evaluation exceeds the workstation's 4 GB, so it runs on the cluster).
Outside `QS/`, so `check.sh` does not build it. Run from
`lean-pressure/` (after `lake build QS.Lib.PressureQuarticChecks`):

    /usr/bin/time -v lake env lean cert/M213/StageA.lean

Exit 0 and no error: the statement holds (`decide +kernel`, no axiom beyond Lean's). The `example` has exactly the
type of `a4_check` (`type_of%`), so the replay cannot check a different statement. -/

open QS.PressureInput QS.PressureQuartic

-- The evaluation recurses deeper than the default `maxRecDepth` (512): "(kernel) deep recursion detected".
set_option maxRecDepth 1000000 in
example : type_of% @a4_check := by decide +kernel
