# X273 · Two degree projections for pressure 25

**Accepted run.** Job 33403879 used [symbolic advance](#symbolic-advance)
at `abcd6dc` with the eight commands and 29 queries under [stages](#stages).
All passed. The earlier attempts below are historical. The last
[parameter comparison](#parameter-terms) is optional and belongs to
ORCH at `d94bb28`. See [the final report](../result.md) and
[measurements](../memory.md). No lane request remains open.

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

## stages

Pin X273 at `a49849e040c885da7b90c800b0d0c4403dea04af`. Use the
private cache from 33358756 for ClockProfileReuse and ClockProfileCached,
plus the matching X274 tests and application from 33358497 if available.
Their sources match 47f5d04 and afd6075 respectively. Let Lake check
freshness. Within `lean-pressure/`

```sh
export LEAN_NUM_THREADS=1
lake build QS.Lib.ClockProfileStages &&
lake build QS.Data.ClockProfileSteps &&
lake build QS.Proofs.ClockProfileSteps &&
lake build QS.Proofs.ClockProfileIdentity &&
lake build QS.Proofs.ClockProfileCached &&
lake build QS.Proofs.ClockProfileDirect &&
lake build QS.Lib.ClockSylvesterApplication &&
lake build QS.Lib.ClockMixedPoleProjection &&
lake env lean --stdin < ../swarm/X273/stages.in
```

Request two cores, 768 GiB and six hours preemptible as in the
failed direct comparison. Record wall time, CPU time, peak RSS,
status and diagnostic for each command. Preserve matching artifacts.
The first two targets check the state argument and input. Please
relay early failures as neither could be built locally during the
audit. The third checks individual orders and the fourth the eight
residuals and both pivots against the original seven polynomials.
The remaining targets include the unchanged bounds and both modular
tests, their application and the two original mixed-pole exclusions.
The last command checks the axioms of these and the eight callers.

No local Lean process is running. The arithmetic comparison needed
by both applications exhausted 768 GiB in 33358756 at 47f5d04.
That run spent 4947.38 s wall, 4702.61 s user and 132.13 s system
in the Identity build, with peak process RSS 804923832 KiB. In the
new comparison include Stages, Steps and the generated data. The
new input is registered at e9cbdc6. No extra modular or degree
witnesses are needed.

## stages retry

Use **`8aa214f24011023ac5c0a98217eb8a8ec48d9d40`** for the [same
eight builds and 29 axiom queries](#stages). Reuse the stages
branches for `X273:a49849e` in both `pressure_merged.sh` and
`pressure_targets.sh` at 104207be1, adding `X273:8aa214f`. Same
caches 33358756 and 33358497, resources, timing and checks. The only
source delta from 33396370 is the scoped heartbeat setting and its
reason on Steps.advance. No arithmetic check ran in that attempt.

## symbolic advance

Pin X273 at **`abcd6dce0841e585876e689885d0251d58354c8c`**. Repeat
[stages](#stages) as in 33398609. Add `X273:abcd6dc` to the same cases
as `X273:8aa214f` in pressure_merged.sh and pressure_targets.sh. Use
33358756 and 33358497 for the caches. Keep two cores, one Lean thread,
768 GiB, six hours preemptible, per-target timings, all eight targets
and [all 29 queries](../stages.in). Preserve successful artifacts.

ClockProfileStages now builds at the default heartbeat limit (7.4 s
locally). Only the proof of Steps.advance and its comment changed.
The staged arithmetic still needs its first completed run.

## parameter terms

Pin **`d513403794f3783616405996199c1f7da696ef7f`**. Keep the original
33403879 running on abcd6dc. Seed a private cache with its completed
ClockProfileSteps, ClockProfileCached and X274 artifacts, letting Lake
check freshness. As in the previous job, 33358756 and 33358497 can
supply the bounds and grid cache. From `lean-pressure/`

```sh
export LEAN_NUM_THREADS=1
lake build QS.Proofs.ClockProfileSteps &&
lake build QS.Lib.ClockProfileTail QS.Data.ClockProfileTail &&
lake build QS.Proofs.ClockProfileTail &&
lake build QS.Proofs.ClockProfileIdentity &&
lake build QS.Proofs.ClockProfileCached &&
lake build QS.Proofs.ClockProfileDirect &&
lake build QS.Lib.ClockSylvesterApplication &&
lake build QS.Lib.ClockMixedPoleProjection &&
lake env lean --stdin < ../swarm/X273/stages.in
```

Use a single sequential run with two cores and the same six-hour
window. Record wall time, CPU time and peak RSS separately for
Tail and Identity including any failed target. The unchanged 29
queries include the two agreements that depend on the new checks.
Compare the larger of the two measured peaks to the original, and
include the extra module in elapsed cost. See [memory](../memory.md).
No change to the original cache or global register in this lane.
