# X308 · Memory review of 21 and 23

**PAUSED for ORCH to check 21 at `399130455373cb2666e8015cf44eeb96f60c6a75`.**
The checked version at `fbab67f` remains available. For 23 use consecutive
builds. No change to 23, frozen files, registration, generated inputs or
the vacuum project. No mathematical gap, new admission or proposed
statement change.

## 21 · Pole classes

[X229](../X229/result.md) proved 21, including the two determinants and
their applications. [Job 33342476](../../rounds/R24/cluster_out/X229_det/det_33342476.txt)
recorded 325150048 K batch MaxRSS. The [cached build](timings.txt) took
12430.65 s wall and 12312.29 s CPU, with one process reaching
313614272 KiB (299.09 GiB). PlaceMixtureJCheck took 12376 s. The log
does not identify a peak for either determinant alone. Four threads were
available, so the process peak need not equal a single proof's peak.

The original substitution merges each expanded monomial into the sum
of all later ones. That can repeatedly traverse a large polynomial.
[The change](../../lean-pressure/QS/Proofs/PlaceMixtureSubstitute.lean)
expands the same monomials, checking the same carries, then adds adjacent
pairs with `Cert.sumAll`. For 910 summands this takes ten merge levels.
[`cleaned_eval`](../../lean-pressure/QS/Proofs/PlaceMixtureSubstFit.lean)
proves evaluation agrees with the original substitution at every point
when the carry checks pass. The six denominator steps, coefficients,
minors, guards and direct [checks](../../lean-pressure/QS/Proofs/PlaceMixtureJCheck.lean)
and [applications](../../lean-pressure/QS/Proofs/PlaceMixtureJRows.lean) remain
unchanged. Each of the eight registered tables still supplies cofactors for a
distinct Bézout contradiction. There is no new intermediate polynomial table.

The cached local build through `QS.Proofs.PlaceMixtureSum` passed. The
[small probe](small.lean) checked equality of the old and new lists
on the first eight terms of generic M and exceptional C. It reported
only `propext`, `Classical.choice` and `Quot.sound` for `cleaned_eval`,
`normalized_zero`, `coeff_zero` and `detSound`. Both commands used the
shared lock, one thread and the 5 GB lane cap. Reproduce from the root with

```sh
mkdir -p lean-pressure/scratch
cp swarm/X308/small.lean lean-pressure/scratch/X308.lean
export LEAN_NUM_THREADS=1 SW_MEM_GB=5
flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X308 lake build QS.Proofs.PlaceMixtureSum
flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X308 lake lean scratch/X308.lean
```

### Cluster request for ORCH

Please run X308/balanced with the archived 33342476 cache in a private
pressure checkout at `399130455373cb2666e8015cf44eeb96f60c6a75`.
Suggested reservation of two cores, 336 GiB and eight hours gives room
to measure a result even near the old peak. In the standard
`pressure_targets.sh` driver use the following case. The first two calls
time the small dependencies and JCheck separately. The normal final call
builds the remaining consumers, including the P and K checks if stale,
and prints the axioms of every listed root.

```bash
  X308:3991304)
    export LEAN_NUM_THREADS=1
    build_targets QS.Proofs.PlaceMixtureSum
    build_targets QS.Proofs.PlaceMixtureJCheck
    targets=(QS.Proofs.ParticularPlacePole QS.Proofs.PlaceMixtureJEnd QS.Proofs.ParticularPlaces)
    roots=(QS.PressurePlace.LiftJet.Spin.Pull.Branch.{cleaned_eval,qSlow,qMain,qExc,detMain,detExc}
           QS.PressurePlace.LiftJet.Spin.Pull.{generic_det,exceptional_det}
           QS.PressurePlace.Orbit.{spin_lift,spin_test,half_residual,finite_mixture,finite_data}
           QS.PressurePlace.LiftJet.Spin.{at_end,Pull.final_test}
           QS.ParticularPlaces.proof) ;;
```

Return wall and CPU time, process RSS for each build, batch MaxRSS,
axiom lists and matching cache on success. The revised full checks
and any memory reduction are pending. If still expensive, keep the
measured results for a user decision between accepting the simpler
verified calculation and a separate effort to extract only the needed
coefficients before expanding the last powers. A killed run gives no verdict.

## 23 · Quartic transport

The [production job](../../rounds/R24/cluster_out/X254_prod/prod_33337154.txt)
at `af7e725` passed with 23 conditional on 22. X254's report at
`97d5d8b:swarm/X254/result.md` recommends the joint proof and witness at
`6a1dd4d`. The [timings](timings.txt) distinguish batch MaxRSS of
340018532 K from the largest process of 250135080 KiB (238.55 GiB,
256.14 GB). The first build took 4650.35 s wall and 6451.96 s CPU with
two independent chains running together. The later builds reached
137517268 and 4972744 KiB per process. No measurement attributes the
first peak to an individual identity.

In `97d5d8b:swarm/X254/cluster.sh`, set `export LEAN_NUM_THREADS=1` and
replace the first joint invocation with

```sh
measure lake build QS.Data.QuarticRigidityFullFifth
measure lake build QS.Proofs.QuarticRigidityHalfLast
```

Keep the later commands. This removes overlap and gives separate
measurements. It cannot guarantee a strict 256 GB batch limit. Splitting
`Full.checks5` by column would repeat the common fifth-degree terminal
used by `Full.last`. The [X240 trials](../X240/result.md) support keeping
the half-speed normal, binormal, wind and endpoint checks in order.
The proof sources need no change.

For handoffs follow AGENTS.md. ORCH resumes from swarm/ORCH/WORKING_MEM.md,
the repository rules and both full Lean guides, including memory, generated
data and current user decisions. The shared sync helper reported a read-only
Git index lock. Named Git commits succeeded.
