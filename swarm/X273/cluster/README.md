# X273 · Two degree projections for pressure 25

## direct

Use branch X273, commit `1ab9c7a`, in the pinned pressure cache.
The first target compiles new symbolic proofs and the generated column
hints. The second runs the full direct proofs in the kernel. Run in
`lean-pressure/`, with one Lean thread so that the two checks are serial.

```sh
export LEAN_NUM_THREADS=1
lake build QS.Lib.ClockProfileApplication &&
lake build QS.Proofs.ClockProfileDirect &&
lake env lean --stdin < ../swarm/X273/direct.in
```

Request two cores, 256 GiB and 2 hours preemptible. If the checkout
contains only the pressure package, stage direct.in separately.
Return stripped logs, elapsed and CPU time, exit status, peak memory,
and any Lean diagnostics. The generated inputs are already committed.
No Python regeneration is needed.

This is the original arithmetic on the two packed recurrences, with
no intermediate jet or matrix tables. Each profile is one proposition
`Kind.Checked`. The two closed proofs check the pivot, degree lowering,
all 22 row expansions and 12 short column certificates per profile.
The latter prove degree bounds and top factors for all three minors.
No Sylvester test is part of this job. Expected successful roots
`Kind.fast_checked` and `Kind.linear_checked` have no sorryAx.

## retry

Use branch X273, commit `ab47aa8d6ddc4448f7dc17642009351cb48ebc81`.
Seed from the successful application build in 33331043. All sources
up to and including `ClockProfileApplication` are unchanged. Only the
scoped reduction limits on the two proofs in Direct have changed.
From `lean-pressure/`, reusing the cached inputs with Lake freshness
checks, run

```sh
export LEAN_NUM_THREADS=1
lake build QS.Lib.ClockProfileApplication &&
lake build QS.Proofs.ClockProfileDirect &&
lake env lean --stdin < ../swarm/X273/direct.in
```

As for direct, use two cores, 256 GiB and two hours preemptible.
Please preserve the log with timing and peak memory even on failure.
If both proofs pass, the four reported roots should have only the
standard axioms. Keep the application and proof artifacts for the
joint build with X274.

## shared

Pin X273 at `47f5d04f00c82e63f7d9a5b77f70fcc666364c36`. Use the
application cache from 33331043 or its descendants and let Lake
check freshness. X274's modular checks may proceed independently
with the same seven polynomials from 884026f. Within lean-pressure/

```sh
export LEAN_NUM_THREADS=1
lake build QS.Lib.ClockProfileReuse &&
lake build QS.Proofs.ClockProfileCached &&
lake build QS.Proofs.ClockProfileIdentity &&
lake env lean --stdin < ../swarm/X273/shared.in
```

Request two cores, 768 GiB and six hours preemptible, same as the
second direct test. Record wall time, CPU time, peak RSS, exit status
and diagnostics per target, even on failure. Preserve the artifacts
of all passing targets for the joint build. The first target has
already passed locally. The second runs the existing 22 recombinations
and 12 degree plans on the cached inputs per profile. The third is
the shared identity and pivots, one kernel check per profile. Only
this third target evaluates the eight residuals. The final queries
verify both applications conditional on X274's modular theorems.

This fresh run is necessary even if 33346602 passes. Its target
ClockProfileDirect has no equality to the common rows. If running
two high-memory jobs is a concern, the first two targets can run
on their own pending a decision on the third. The old direct test
remains in place while verification is pending.
