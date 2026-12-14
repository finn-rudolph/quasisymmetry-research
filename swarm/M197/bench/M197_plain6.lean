module

import QS.Lib.AngularEightDirect

/-! M197 bench (copy to `lean-pressure/scratch/` and run with
`swarm/sw lean-pressure <ID> lake lean scratch/M197_plain6.lean -- -Dprofiler=true`): one block of the
two-row Laplace expansion with the plain evaluator, the `6 × 6` minor of rows `2..7` on columns `2..7`
(`≈ e · 6! ≈ 1,960` products), compared with the generated level-6 minor. -/

open QS.AngularEight

example : eqI (detI 6 fun a b => numEntry a.succ.succ b.succ.succ)
    ((findMinor minorLevel6 [2, 3, 4, 5, 6, 7]).getD []) = true := by decide +kernel
