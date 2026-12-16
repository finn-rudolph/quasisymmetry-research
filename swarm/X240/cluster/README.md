# X240 · Private pressure measurements

Use one **driver** tar for all four jobs. On the workstation, set `r` to the full
hash of the driver commit in the REQ rows. Prepare a git archive as for
pressure_merged and stage it in the usual cluster input directory.

```bash
git archive "$r" lean-pressure swarm/X209/generated.txt swarm/X240 > "ORCH-X240-$r.tar"
```

For the first job also retain ORCH-X225-54830432b243ebbfb0060cfe10508890216a7c57.tar
from job 33138882 including swarm/X225/generated.txt. The script takes a new
private copy from that archive and the verified original project cache 33126660.
No reads from any live build. In shell_job.sbatch from the repository root,
set `r` to the same full revision, `m` to the exact case-sensitive request
name and run

```bash
set -eo pipefail
tar -xOf "../in/ORCH-X240-$r.tar" swarm/X240/cluster/run.sh | bash -s -- "$m" "$r"
```

Use mit_preemptable, one node each. Please send the stripped **Slurm stdout**
for each including X240 records, prebuild and experiment timing, sacct MaxRSS
and TotalCPU. X240 records are also in ../out/X240/$m/job-*/measure.txt.
Please forward partial stdout if a job runs past 18:30 Eastern.
Each fresh attempt is independent. The script prints partial measurements
after each process. Use only pairs from the same attempt. Exit 3 with a
finish record means a limit or Lean error, with the successful arms still
usable. Any error before a setup record needs investigation. A nonzero
status in any arm is not a completed timing. Check for resource limits,
then proof or harness errors. No mathematical claim from timings.

Workstation small test, with cached imports and 4 GiB, from checkout root
`SW_MEM_GB=4 LEAN_NUM_THREADS=1 SW_TIMEOUT=190 swarm/sw lean-pressure X240 lake env python3 ../swarm/X240/run.py smoke`.
Three variants of BoundMinorL passed. Source paths and the actual checks
are in cases.py. No production edits or regeneration, package check or comparator.

## half

Highest priority. m=half, 8 cores, 256 GiB, 4h. Set `export X_GUARD_GIB=225`
before the pipeline. Measure X225 at 5483043. Compare the five-block and
direct transfer, and both literal endpoint checks from rawBf5 against
all 75 split modules. The endpoint attempts may time out (1,000 s each)
or hit the memory guard. Retain measurements. An outer time limit may
truncate the long split chain. Test every terminal proof by #print axioms.

## Bound

m=Bound, 8 cores, 96 GiB, 3h. Eleven constant-curvature range splits.
Use `export X_GUARD_GIB=82` before the pipeline.

## Full

m=Full, 8 cores, 96 GiB, 4h. Fifteen full-speed range splits.
Use `export X_GUARD_GIB=82` before the pipeline.

## Half

m=Half, 8 cores, 96 GiB, 3h. Five half-speed range splits.
Use `export X_GUARD_GIB=82` before the pipeline. This is distinct from
the lower-case X225 job.

All range splits compare separate modules, identical checks joined, then
one direct eqvO, rotating order. Expected outcome is rc=0 and standard axioms
for every arm. Inputs, outputs and defaults as above.

## Additional requests

Same archive recipe and pipeline as above with the **new driver** in
each REQ. No change to the four existing jobs. The added modes use
extra.py, tested locally on MixedArcSlowRows with both proofs passing
and on source construction for all arms. Use one node per job, 8 cores,
mit_preemptable. Return stdout and accounting as above. No new tuning.
The old dry-run command with `extra.py small` in place of `run.py smoke`
tests the mixed-arc transformation. Use `--deps` for the import list.

## columns

m=columns, 128 GiB, 4h, `export X_GUARD_GIB=112`. Compare all 14 sets of
three quartic component products and an entry with a direct coefficient
of Pu or Pv using the same checked W and shape, through the same Rep theorem.
If timed out, retain the completed pairs.

## algebra

m=algebra, 128 GiB, 4h, `export X_GUARD_GIB=112`. Compare one calculation
against the production partition in X190, X201, X226 and all five
profile-partitioned raw X204 reductions including the sub-blocks. A
type or tactic error is a missing comparison, not evidence that direct
checking is impractical. No comparator or project check.

## slices

m=slices, 160 GiB, 4h, `export X_GUARD_GIB=140`. Use the existing ORCH-X227-be732a73c6b9fa0e4a48f8b399a1a42fbe265faf.tar.
X227 main Trim calculation for every Slice with multiple weights, grouped
and direct. Both arms omit bounds for later users. If prebuild cannot
complete (in particular SliceR40), please retain the log and report
that first. The dependency list can be narrowed for an incomplete build.

## coarse

Only on request. m=coarse, 160 GiB, 4h, `export X_GUARD_GIB=140`.
Use the existing X225 archive as for half. Compare the old tangential
minor f7ebdfd and wind 42729be to 5483043. old.json restores the exact
historical modules in memory with hashes checked. Test both original
equalities and the selected keys on the unpartitioned expressions in Lean.
Run the old versions first.

## longU

Only on request. m=longU. Direct U with a 10,800 s internal limit. Use
the X225 archive, 320 GiB, 4h, `export X_GUARD_GIB=300`.

## longV

Only on request. m=longV. Same procedure as longU for V.

## pilot

One further private job for Lib and Data. m=pilot, 4 cores, 256 GiB, 4h,
`export X_GUARD_GIB=225`. The driver archive for this mode also needs
M209's short existing direct proof. Use the following archive command and
the same pipeline as above with the pilot REQ revision.

```bash
git archive "$r" lean-pressure swarm/X209/generated.txt swarm/X240 swarm/M209/bench/lean/Mono.lean > "ORCH-X240-$r.tar"
```

Compare the complete and leading angular determinants with plain Laplace
expansion of the same respective matrix, the two degree-three identities
with M209 Mono, and C43 with one reduction from the same x3T. Include
the production-specific data and proof modules in checking times. One
Lean thread per measured process. 6,500 s per individual computation.
No speed trials. A timed-out or killed computation is unfinished.
The workstation link test
`SW_MEM_GB=4 LEAN_NUM_THREADS=1 SW_TIMEOUT=110 swarm/sw lean-pressure X240 lake env python3 ../swarm/X240/extra.py links`
passed all three new applications with the reductions as parameters.

## before

One additional comparison for the non-range derivative splits. m=before,
8 cores, 256 GiB, 4h, `export X_GUARD_GIB=225`. Same archive recipe as
columns. Use X209 modules for the longitudinal and Jacobian corrections
after Euler at degree 4 for Half and Bound, then at degree 5 for Full.
Compare with two reductions via X209's existing rep_beforeP as already
done at degree 4 for Full. No extra checkpoints in the direct arm other
than each output correction itself. Use 6,500 s per process to allow
for direct computation. Retain partial results. The smoke command
`SW_MEM_GB=4 LEAN_NUM_THREADS=1 SW_TIMEOUT=150 swarm/sw lean-pressure X240 lake env python3 ../swarm/X240/extra.py beforelinks`
tests the applications on cached imports with any new reductions supplied
as explicit hypotheses. Only the cluster command actually checks them.

## profiles

Complete the census of polynomial recombinations in 13 and 14. m=profiles,
8 cores, 192 GiB, 4h, `export X_GUARD_GIB=168`. Same archive recipe as
columns. Extra mode in the new driver. Compares the same simultaneous-pole
weight conclusions for R31, R42 and R43 and the corrected N identity,
ordinary weight, signed and scaled tests of N. No repeats or tuning.
2,400 s per process. Preserve incomplete records as before. The small
`SW_MEM_GB=4 LEAN_NUM_THREADS=1 SW_TIMEOUT=120 swarm/sw lean-pressure X240 lake env python3 ../swarm/X240/extra.py weightlink`
smoke run of the first pair passed with both original final statements.

## repilot

Corrected driver for pilot. If 33144395 is still pending, replace that
attempt with m=repilot. Use the pilot archive command including Mono.lean,
4 cores, 256 GiB, 4h, `export X_GUARD_GIB=225`. Same inputs and times.
The corrected driver treats the doc comments before the new scoped options
as ordinary comments in the direct calculations. Both split determinants
use the existing minor library via AngularEightInput and AngularEightJets,
so only the data table and its proof need recompilation. This avoids
reimporting the same library declarations under two module names.

## detpair

If 33144395 has already resumed and is checking the cubic and quartic,
let it finish and run only the repaired determinant pairs with m=detpair
instead of repilot. Same driver and settings. All pilot and detpair
attempts should retain separate logs, including preemptions and errors.

## clip

X209 Bound4 retry only. Use m=clip, 8 cores, 128 GiB, 2h,
`export X_GUARD_GIB=112`. Archive as for columns. Same private cache,
inputs, output, worker count and split chain as before. The direct
calculation now uses Xl on the degree-three truncation only, preserving
degree four for Xu and Xv. See Support.lean and before.clipped. The
closed checks are the two corrections. Check the same benchBefore root.
Use 2,400 s per Lean process. No new prebuild if a matching fresh
private copy is available, but still let Lake verify all external deps.

## stack

Quartic pilot C43 retry only. Use m=stack, 4 cores, 384 GiB, 4h,
`export X_GUARD_GIB=352`. Archive as for columns. No Mono.lean needed.
Same two complete arms as row4 of repilot. One Lean thread per measured
process, now with -s524288 for the stack overflow. 10,800 s per process.
Neither Lean source changes. The node may hide cgroup readings as in the
first batch, leaving Slurm as the memory limit. Use a single submission
per mode. Return the stripped Slurm logs, sacct including MaxRSS and,
if available, the batch step CPU times for the comparison jobs. The
previous sacct top-level TotalCPU fields were all zero.
