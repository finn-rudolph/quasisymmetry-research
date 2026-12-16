# X263 pressure checks

## quartic

Pin `3aab0e32bf03a90c39c5be8f838e52fa45aef0c1` from X263.
Use a private pressure copy with matching cached dependencies, 4 cores,
64 GiB, 3 hours on mit_preemptable. Run from the repository root.

```sh
set -eu
cd lean-pressure
export LEAN_NUM_THREADS=4
/usr/bin/time -v lake build QS.Data.RankMixedQuartic
printf '%s\n' 'module' 'import QS.Data.RankMixedQuartic' \
    '#print axioms QS.RankMixed.Four.eqR42' \
    '#print axioms QS.RankMixed.Four.eqR43' | lake env lean --stdin
```

The check covers all eleven fourth-degree solves and both full curls
from the actual recurrence in one file. X190 used separate auxiliary
coefficient tables, open-set solves, cofactors and pieces of the high
part of R42. A single whole R42 on the old inputs already took about
16 min and approached the 5 GB workstation assignment. The new whole
calculation has several such proofs concurrently. Local cached checks
passed through `QS.Proofs.RankMixedFourPivot` including the common cubic
solves, R31, R32, R30 and both derivative prescriptions.
A focused check of the first new tangent solve (W4_31) also passed
in 146 s with 2034284 KiB peak RSS.

Expected exit 0 with only propext, Classical.choice and Quot.sound.
Please return diagnostics, times and memory in ../out/X263/quartic/,
retain the cache and install matching artifacts in X263 on success.
The old files are still present for comparison but outside this import
closure. I am testing the independent moving-arc changes locally.
If a formula or a proof fails please return its Lean error and goal.
Timeout, preemption or memory exhaustion would be inconclusive.

## circle

Additional downstream integration test for 16. Pin X263
`60e75b2ca5cfcd5c435d75441525632205153051` in a private cached pressure
copy, using the matching quartic artifact from 33321193. From the
repository root, request 16 cores, 192 GiB, 6 hours on mit_preemptable.

```sh
set -eu
cd lean-pressure
export LEAN_NUM_THREADS=12
/usr/bin/time -v lake build QS.Tests.OneCircleWitness
```

This one test uses the proof of 16, hence the proofs of 13, 14 and 15.
The shared degree-three and degree-four inverse coefficients in
`RankRowsSrc4` now have a common proof, with unchanged names and types.
That import also enters 13 via `TransverseInvSource`. The resulting
rebuild in 13 is large. The local test already reached 16 rebuilt
transverse modules in 23 minutes and there are about 200 in the family.
The separate tests directly against 14 and 15 are being checked locally.

**Batching is fine.** If the X261 migration or combined check is about
to run, please include this target with the new X263 inputs (especially
`RankRowsSrc4`) there, to avoid a separate build of old transverse files.
This is the same downstream target as X261/targets. Success validates
compatibility with consumers through 16. On failure return the first
Lean diagnostic with the failing module. Resource limits or preemption
would leave the test inconclusive. Keep matching artifacts for integration
and return the result and measurements under ../out/X263/circle/.
