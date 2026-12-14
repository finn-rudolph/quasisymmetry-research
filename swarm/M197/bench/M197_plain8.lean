module

import QS.Lib.AngularEightDirect

/-! M197 bench (copy to `lean-pressure/scratch/` and run with
`swarm/sw lean-pressure <ID> lake lean scratch/M197_plain8.lean -- -Dprofiler=true`): the plain Laplace
evaluator `detI` (no memo, `≈ e · 8! ≈ 110,000` polynomial products) on the full `8 × 8` integer rows. -/

open QS.AngularEight

example : eqI (detI 8 numEntry) detNum = true := by decide +kernel
