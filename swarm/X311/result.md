# X311 · Cached audit of join261

Prepared locally on `swarm`. No commit, push, cluster access, Lean build or change to
`~/Code/mhd_wt/join261`. The branch and clean tracked worktree both identified
`375a79e300c0ad833744e41048a784043860a3d0`. The real audit is pending.

## What changed

I installed the [driver](../ORCH/cluster/pressure_merged.sh) by copying to a new
file in the same directory and renaming it. Only `X261` with that full revision and
argument 3 `final` uses the new path. Include both new files in the tooling revision
on `swarm` for the cluster.

- [pressure_preflight.sh](../ORCH/cluster/pressure_preflight.sh) reads a join tar
  from stdin with `--stdin` or from the staged path without arguments. All extraction
  is temporary. It runs no Lean, Lake or Slurm commands.
- [pressure_join.py](../ORCH/cluster/pressure_join.py) shares the pins, source checks
  and counts with the job. It checks the join tar, all donor paths, final attempt
  and success lines, the three archived builds and the X261 stage-2 input tar.
  The latter digest in the [live register](../../rounds/pressure-verification/JOBS.md)
  covers the staged source input. Only the three `cached-build.tar` files have
  recorded whole-build digests in [R24](../../rounds/R24/JOBS.md).
- Each donor must match the toolchain, Lake configuration and manifest. The X270
  base must also match the eleven pressure keys. A module needs identical source,
  a compiled `.olean` and a Lake trace. Missing required builds stop the run.
  The preflight reports both matching and retained counts. Later matching donors
  win. The job privately copies the winning module's artifacts, hashes, traces
  and IR together. Lake checks dependency freshness.
- The job runs separate timed `lake build` commands for
  `QS.Data.QuarticRigidityFullFifth` and `QS.Proofs.QuarticRigidityHalfLast` in
  that order, each with `LEAN_NUM_THREADS=1`. The allocation's thread count
  applies to the single ordinary check and the existing final type checks.

The original X190 integrated pass at `33126660-0` remains a prerequisite.
The combined log confirms `33577967-3` and the stage-2 log names its cache.
Only the successful stage-2 tree supplies X261 modules. I used the family
assignments in `a4651e2^:swarm/ORCH/WORKING_MEM.md` before the table was shortened,
with the stage-2 update.

| Job | Run | Selection |
|---|---|---|
| X270/clock | 33517375-2 | Base, including the direct fifth-order calculations and original ordinary recurrence |
| X261/stage2 | 33677465-0 | Transverse, rank, mixed arc and related X263 inputs |
| X310/section | 33547450-0 | HorizonSection, IndependentClockDimension and ShellCut |
| X310/clock | 33547453-0 | ClockUnitPlace only |
| X308/balanced | 33424971-1 | Place and ParticularPlace |
| X254/endpoints | 33459110-0 | QuarticRigidity |
| X299/application | 33527830-0 | Cubic and quartic examples and the four witness applications |
| X271/grouped | 33419023-0 | Alg from verified tar |
| X272/reads | 33426199-0 | TransverseCenter from verified tar |
| X309/reads | 33424912-0 | AlgIsotropicCheck from verified tar |

## Local tests

Both `bash -n` checks and `git diff --check` passed. The scratch tests ran
through `swarm/sw run X311` on cores 0–3 with the default 3 GB cap.

- 39 invocations passed in a disposable fake tree. I used attempt and success lines
  from the saved job logs and substituted fixture digests only in scratch copies.
  Both preflight inputs and installation agreed on 17 retained modules. The
  preflight left no files or modified inputs. Changed, deleted, untraced and
  out-of-family sources were skipped. Overlapping copies preserved only the
  chosen donor's artifacts.
- Negative cases covered corrupt input and build archives, missing donor,
  wrong attempt, absent success, incompatible pins, a missing usable trace,
  mismatched required source, either serial build failing, missing ordinary PASS,
  an admitted axiom and failed type checking. Stub Lean, Lake and check commands
  recorded the one-thread builds, then one eight-thread check. The real
  `pressure_final.py` emitted 88 examples on the synthetic success report.
  Default, explicit audit, targets, another ID and a different full revision
  sharing the seven-character prefix all took the previous paths.
- A further stdin preflight used both real source archives, donor source files
  read from their Git revisions and stub build artifacts. Both source SHA-256
  values matched. The test saw all 4,310 join modules. Real compiled counts,
  freshness, available quota and actual wall time remain unknown.
  A source-level import comparison found the expensive endpoint, fifth-order
  and sampled transverse calculations unchanged. Three ClockUnitPlace imports
  differed for ClockCurveExclusion. Expect some consumers to rebuild.

## Reservation

I recommend **8 cores, 1024 GiB, 24 hours on mit_preemptable** for one cached job.
This is a reservation estimate. The older X190 audit took 32 minutes on eight
cores for 954 files. X254/endpoints (33459110) measured 2,602 and 4,837 seconds
for the two serial builds with a batch peak of 260,581,068 KiB. X270/clock
(33517375) took 1 h 24 min and peaked at 251,696,696 KiB. The largest inherited
comparison in X270/joint (33458156) reached 706,121,184 KiB in one process
(673 GiB). The reservation leaves room for that calculation and other work if
Lake invalidates it. The limit allows for long rebuilds such as X261/normal
(33398643, 18 h 59 min). Several simultaneous large rebuilds could still exceed
it. Preemption starts a new private attempt.

## Commands for ORCH

Run from the main checkout after review and inclusion of the three tooling files
in the `swarm` tip. Keep the join local. Use the primary URL directly to avoid
the failing mirror. Check scratch **file count** and space before staging or
submitting. Allow about 74,000 entries plus headroom per attempt (4,491 tar
entries and about 16 build files per module). The quota report may lag.
The cluster checkout must have clean tracked files and show the pushed tip.

```bash
set -euo pipefail
timeout 60 ssh -o BatchMode=yes engaging 'squeue --me && cat ~/orcd/.quota'
primary=$(git remote get-url origin)
tip=$(git rev-parse refs/heads/swarm)
git push -q "$primary" refs/heads/swarm:refs/heads/swarm
test "$(git ls-remote "$primary" refs/heads/swarm | cut -f1)" = "$tip"
timeout 90 ssh -o BatchMode=yes engaging 'set -e
cd ~/orcd/scratch/orch/mhd
git pull -q --ff-only origin swarm
git status --short -uno
test -z "$(git status --short -uno)"
test "$(git rev-parse HEAD)" = '"$tip"
```

Generate the archive locally, preflight before staging, then upload the checked
bytes. If the identical tar is already staged, run
`swarm/ORCH/cluster/pressure_preflight.sh` without arguments from the cluster
checkout instead of streaming it again.

```bash
rev=375a79e300c0ad833744e41048a784043860a3d0
test "$(git rev-parse join261)" = "$rev"
mkdir -p scratch/X311
archive="scratch/X311/ORCH-X261-$rev.tar"
git archive "$rev" lean-pressure lean/check.py lean/check.sh >"$archive"
test "$(git get-tar-commit-id <"$archive")" = "$rev"
printf '%s  %s\n' 55ab32902a757bd6a7061ce76a0b5045e8be2d8551d541579904c122afa1061f "$archive" | sha256sum -c -
timeout 60 ssh -o BatchMode=yes engaging 'cd ~/orcd/scratch/orch/mhd && swarm/ORCH/cluster/pressure_preflight.sh --stdin' <"$archive"
timeout 300 scp -C -o BatchMode=yes "$archive" engaging:orcd/scratch/orch/in/
```

After a successful preflight, inspect the counts and submit once. The wrapper
already has the node exclusions. The driver checks the staged input again.

```bash
timeout 60 ssh -o BatchMode=yes engaging 'set -e
cd ~/orcd/scratch/orch/mhd
rev=375a79e300c0ad833744e41048a784043860a3d0
test -z "$(git status --short -uno)"
echo "55ab32902a757bd6a7061ce76a0b5045e8be2d8551d541579904c122afa1061f  ../in/ORCH-X261-$rev.tar" | sha256sum -c -
mkdir -p ../out/ORCH/checkX261
sbatch -p mit_preemptable -c 8 --mem=1024G -t 24:00:00 -J ORCH-checkX261 \
  -o ../out/ORCH/checkX261/slurm-%j.out swarm/ORCH/cluster/shell_job.sbatch ORCH \
  "swarm/ORCH/cluster/pressure_merged.sh X261 $rev final"'
```

Append the SUB row to `rounds/pressure-verification/JOBS.md`. After the job ends,
set `jobid` to the returned Slurm ID and collect the draft with

```bash
swarm/ORCH/cluster_out.py ORCH/checkX261 "$jobid" \
  --jobs-md rounds/pressure-verification/JOBS.md \
  --dest rounds/pressure-verification/cluster_out/ORCH_checkX261
```

Inspect the full logs if the copy is truncated. Require exit zero, ordinary
`  PASS`, 136 frozen rows, no admissions, closure of the five inherited
dependencies, the line confirming all 44 statements and 44 witnesses at their
frozen types and `Integrated check X261 375a79e300c0ad833744e41048a784043860a3d0 passed.`
Repeat collection with `--meaning` and `--append` for the reviewed OUT.
No comparator or second audit is scheduled.
