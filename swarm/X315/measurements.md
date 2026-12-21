# First three checks on the pressure build

All results here are internally checked. The engineering timings are
single observations on the cluster. See the [drivers and exact commands](cluster/README.md)
and [job records](../../rounds/R25/JOBS.md). All three jobs ran concurrently
on different hosts, without restarts. [build.txt](build.txt) gives the
reservations, elapsed times and Slurm batch MaxRSS in KiB and GiB.

## 1. Where the time goes

[bench](bench.txt), job 33812014, compares the full
`QS.Data.TransverseInvRawTangent`, the same file with its five theorems
removed, and just the first of its ten definitions. The polynomial
`Jet.vW40` has 714 summands. The experiment leaves all theorems alone
and changes the printed monomials. For example, give the exponent in
`z.X ^ (2 : ℕ)` and the coefficient in `(-3/2 : F)` their types directly.
[The pilot](pilot.txt) checked prefix equality by `rfl`.

| Input | Wall s | CPU s | Typeclass s | Checking s | Import s | Peak GiB |
|---|---:|---:|---:|---:|---:|---:|
| vW40 | 1450.98 | 1424.95 | 1320 | 0.0246 | 16.1 | 6.18 |
| vW40, exponents | 49.71 | 44.28 | 37.8 | 0.0203 | 6.39 | 1.42 |
| vW40, both | 12.50 | 6.11 | 0.875 | 0.0208 | 7.70 | 1.41 |
| Ten definitions | 5013.22 | 4970.81 | 4600 | 0.0827 | 16.0 | 6.18 |
| Ten definitions, both | 28.13 | 29.46 | 5.24 | 0.0828 | 7.97 | 1.75 |
| Whole file | 5087.83 | 5201.19 | 4640 | 25.4 | 16.0 | 7.90 |
| Whole file, both | 114.10 | 214.75 | 6.69 | 24.2 | 6.80 | 6.96 |
| Whole InvMid | 2364.88 | 2457.58 | 2130 | 19.4 | 16.1 | 6.57 |
| Whole InvMid, both | 98.83 | 178.44 | 8.36 | 20.9 | 8.45 | 5.68 |

Definitions alone reproduce 99.1% of the original whole-file typeclass
counter and 95.6% of CPU. The full file's CPU time falls by a factor
of 24.2. Its wall time falls by a factor of 44.6, or 47.3 subtracting the
import counter of each run. Its checking time barely moves. This isolates
the main cost to resolving overloaded arithmetic in definitions.
The counts support using **both** annotations. The first run of the
unchanged header alone took 70.45 s including 64.8 s of imports. Subtracting
that cold header from subsequent files would badly distort small times.

## 2. What 20 imports and uses

[The split](../../lean-pressure/CALCULATIONS.md#13-transverse-kernel)
at `ca8c9d5` puts all four equations Q, C, M, N in one early data file.
The early proof file exposes `Correct`, `Correct.fixed` and `Correct.fixed_r`.
This goes further than moving just N in [M273's review](../M273/REVIEW.md#next-steps).
Only the 13 side needs the differential correction proofs. Only
`TransverseLargeTiltRowsInputs` and `TransverseLargeTiltRows` use Qd or
diff_Q outside their derivations. The hypotheses and conclusions of
`Flow.correct` and `Germ.correct` are unchanged in the late module.
Its four callers import it privately.

[Static imports](audit.txt) predict nine modules gone from 20, including
InvLow, InvMid, InvCorrections, InvRawTangent, InvRawNormal, InvRawArea,
InvRawR43, InvN and InvCorrect. Two enter, InvEquations and InvConditions.
The same change holds for 22, 23, 26, 29 and 30. Companion 13 keeps its
original closure and gains both early modules. The 44 closure grows
from 3991 to 3993 QS modules.

[The compiled check](build.txt) imported only
`QS.Proofs.ParticularAlgebraicity` in a fresh process at each endpoint.
The original used the private copy of 33707756 before Lake updated it.
The second ran just after building 20 and its interface test, before
the rows of 13. Both QS import sets agree exactly with the corresponding
static closures, 1224 → 1217. This checks that the late proofs really
can be omitted when building 20.

[X235's exporter](../X235/Export.lean) walked from
`QS.ParticularAlgebraicity.proof`, following types, values, constructor
and recursor data, mutual groups and alternative theorem occurrences.
The complete streams of reached dependency records, with module indices
replaced by their names, match by SHA-256. There are 79,643 names and
79,759 records from 765 QS modules plus external imports. They reach
**zero declarations from any of the nine late or two early modules**
in either environment. The interface serves other declarations in
files imported by 20. For example [radial](../../lean-pressure/QS/Proofs/TransverseAlgForced.lean)
uses `h.Q` and [Path](../../lean-pressure/QS/Proofs/TransverseInvPathBase.lean)
extends `Correct`. These data distinguish compilation dependencies from
proof dependencies. This comparison checks dependency edges. It does
not establish equality of proof terms.

## 3. Other generated rows, pole tests and local calculations

[families](families.txt), job 33815018, used the original and the
`2df7ddd` versions of six more complete modules.

| Module after QS.Data.Transverse | Wall s | CPU s | Typeclass s | Peak GiB |
|---|---:|---:|---:|---:|
| InvDegreeFour | 539.86 → 92.00 | 763.19 → 293.02 | 503 → 136 | 3.40 → 3.27 |
| InvScaledJets | 2383.13 → 65.56 | 2383.12 → 60.20 | 2170 → 2.53 | 7.61 → 3.42 |
| InvPoleLimits | 1057.19 → 21.58 | 1057.04 → 24.84 | 970 → 3.87 | 5.03 → 2.00 |
| EndSlowRules | 971.92 → 29.82 | 977.57 → 39.02 | 869 → 2.80 | 4.90 → 2.70 |
| EndSliceFour | 1496.39 → 212.70 | 1906.37 → 572.32 | 1320 → 135 | 12.36 → 12.81 |
| EndForceElimination | 1232.91 → 305.74 | 1854.40 → 727.99 | 1600 → 671 | 6.10 → 5.56 |

EndSliceFour is the only full pair with higher peak RSS (+0.45 GiB,
3.6%). I kept it because wall and CPU fall by factors of 7.04 and
3.33 while the absolute peak stays small for the cluster.

### Timing protocol

Both paired jobs ran Lean 4.36.0 directly against the same read-only
33707756 imports, using [bench.py](cluster/bench.py) with profiling and
olean, ilean and C output. Four workers each had four physical cores.
Both members of every pair used the same host and cores. Whole, definitions
and singleton are different workers. The families job varied which
variant ran first. CPU is GNU time user plus system. RSS is per process
and includes mapped pages. Wall includes startup and imports. Lean's
rounded cumulative counters can overlap, including across threads.
The text tables give the per-run import counter, wall minus import,
input SHA-256 and ratios. Background load, cache warmth and parallel
worker lifetimes vary. No confidence intervals or cold-build speedups
follow. The original hashes match `9efd254`. The typed RawTangent is
byte-identical to production. The trial InvMid left one final `+ 1`
untyped where production emits `+ (1 : F)`.

### Cached build

[build](build.txt), job 33815017, ran [build.sh](cluster/build.sh)
on a Git archive of **2df7ddd7e6916ed4586db056f5026955ad5a0a98**. The
private cache started as a copy of the passing 33707756 build of
`621db2e`. Lake checked freshness at 12 threads. The six build commands
cover all 443 potentially affected modules. There are explicit Built lines
for 422, including every edited module. Lake reused the other 21.
The new early files took 13 s and 5.5 s respectively. The stage building
20 and its interface took 552 s with dependencies. There was no paired
whole build of 20. The numbers in M273's mixed historical model cannot
be used as its measured baseline.

The entire job took 1 h 33 min 34 s including cache preparation and
diagnostics. See [stage times](build.txt) for user, system and maximum
individual process RSS. Lake rounds individual durations, which can
overlap. RawNormal took 553 s, RawArea 126 s and RawR43 461 s. The four
normal solves can feed independent area solves, but their new times
give little reason to fragment the calculations further. Only
EndForceN remained over 15 minutes (1715 s), prompting the separate
[weight experiment](weight_pilot.py).

### Replay

In this lane worktree at the root, run the following. The two JSON
directories contain the returned measurements. The build summary
requires the unpacked return in `cluster_out/` (hashes in [build.txt](build.txt)).
It rechecks the summaries and axiom lists against the original large files.
The large exports and build logs are excluded from Git at ORCH's request.

```bash
export SW_CORES=12-13 SW_MEM_GB=4
swarm/sw run X315 swarm/X315/results.py swarm/X315/evidence/bench
swarm/sw run X315 swarm/X315/results.py swarm/X315/evidence/families --families
swarm/sw run X315 swarm/X315/build_results.py
```
