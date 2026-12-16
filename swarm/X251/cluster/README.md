# X251 · Lean pressure weighted section

## section

Use branch X251, commit `cddfb51`, with the cached pinned pressure setup.
Request 2 cores, one Lean thread, 192 GiB and 90 minutes preemptible.
Run in `lean-pressure` with the repository tree (including swarm/X251).

```sh
export LEAN_NUM_THREADS=1
lake build QS.Lib.ShellDirectionCut &&
lake lean ../swarm/X251/Axioms.lean
```

If the isolated target cache copies only `lean-pressure`, put
[the axiom file](../Axioms.lean) into `lean-pressure/scratch/X251.lean`
and change the final path to `scratch/X251.lean`. Return stripped log,
exit status and peak memory. No new data or generator, no vacuum dependency.
The only large module is `QS.Lib.ShellCutCheck`. It computes the ten jets
and performs Gaussian elimination modulo 31 on 2579 rows and 2160 columns.
We need a successful kernel check and no `sorryAx` in `Direction.cut_span`.
The symbolic implication builds locally and the weight-6 and first 100
weight-15 tests have passed. This first request sizes the full test.
