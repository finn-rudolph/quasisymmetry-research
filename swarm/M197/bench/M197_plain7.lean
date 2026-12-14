module

import QS.Lib.AngularEightDirect

/-! M197 bench (copy to `lean-pressure/scratch/` and run with
`swarm/sw lean-pressure <ID> lake lean scratch/M197_plain7.lean -- -Dprofiler=true`): one block of the
first-row Laplace expansion with the plain evaluator, the `7 × 7` minor of rows `1..7` on columns `1..7`
(`≈ e · 7! ≈ 13,700` products), compared with the generated level-7 minor. -/

open QS.AngularEight

example : eqI (detI 7 fun a b => numEntry a.succ b.succ)
    ((findMinor minorLevel7 [1, 2, 3, 4, 5, 6, 7]).getD []) = true := by decide +kernel
