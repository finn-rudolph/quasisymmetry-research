STATUS 15:18 | now: complete, ready for review | since last: checker, real M152/M155 witnesses and controls pass lean/check.sh (9848526) | next: orchestrator review, freeze, separate soundness proof

See result.md for the exact statement, source readings, generator boundaries and proof handoff.
check.txt records the kernel outcomes and the two reproducible data digests. No runs pending.

Source boundary is the algebra after the chart, with one root target or a contradiction goal.
Use fresh tail coordinates for inverses and definitions. A pivot that transforms a nonzero
polynomial may change its value by a nontrivial unit, so give the new polynomial a fresh
inverse. Normalization of an identity requires homogeneity of its target as well as its
constraints. The general field statement allows passage to an algebraic closure for dilation.

Source discrepancy for review: M152/check.py, define in run_steps, tests freshness against
existing constraints but does not test the expression for the new variable. The 'fresh
variable' in FORMAT.md must also be absent from the RHS. The stored define entries in
M152's two curve certificates visibly use old variables. The Lean interface enforces this
by checking the right hand side at the old arity. The circular-definition control is proved.
