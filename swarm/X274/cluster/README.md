# X274 · Direct mixed-profile modular tests

## direct

Use branch X274 at `7346ff2` or later, from the pinned cache of lean-pressure/.
Run these commands within the pressure package, with direct.in staged separately if needed.

```sh
export LEAN_NUM_THREADS=1
lake build QS.Lib.ClockSylvesterChecks &&
lake build QS.Data.ClockSylvesterTests &&
lake env lean --stdin < ../swarm/X274/direct.in
```

Request two cores, 256 GiB and 2 hours preemptible. Return stripped log, any
Lean diagnostics, elapsed and CPU time, exit status, peak memory. Expected
axioms are only the three standard axioms. The generated inputs are committed.
No Python regeneration needed. Each of the two test proofs checks all three
20 by 20 minor grids from the actual recurrence cells, both grids of raw
Sylvester determinants, the first leading term and a final nonzero resultant.
The large order-six recurrence that supplies the cells requires a cluster
already for X273. This is the first direct check, with no subdivisions.
