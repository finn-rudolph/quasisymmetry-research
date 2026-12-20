# X315 cluster requests

## bench

At the repository root with `swarm/X315/cluster` from this branch in conda env `qs`, run

```bash
bash swarm/X315/cluster/bench.sh
```

**Resources** are one node, 16 physical cores (`--hint=nomultithread`), 80 GiB,
3 h. Expect about 45–80 minutes. Resume a preempted job with the same command.
If the node changes, mark the affected pairs. All Lean inputs except the
current module come from the verified `run-33707756-0`, read only. The driver
checks its pass lines and both baseline file hashes. It uses M273's direct Lean
flags and four threads per process. Each worker runs its own baseline and
variant on the same cores. Other workers can finish at different times.

**Question.** Compare unmodified and typed `RawTangent`, its ten definitions
alone, the single definition `Jet.vW40`, and the whole `Mid` module.
The typed version changes only literal powers to `^ (n : ℕ)` and numeric
coefficients to `(c : F)`. For the single definition also time powers alone.
Lean profiles include imports. Record GNU time wall, user, system and
maximum resident KiB. Typeclass time close to the whole module's in the
definitions alone points to the definitions. A drop in both module CPU
and typeclass counters with untouched proofs warrants changing the generator.
If only the definitions speed up, look into proof elaboration. A nonzero
exit or timeout leaves the corresponding comparison open.

**Return** the Slurm log and `../out/X315/bench/bench.tgz` (results/*.json
and logs). On failure return the available files under `../out/X315/bench/results/`.
No build products needed. A local rehearsal `bash swarm/X315/cluster/bench.sh --small`
tested the original source hashes, transformations, timing, pinning and
profile parser on one core with a stand-in. Actual small Lean runs used
[pilot.py](../pilot.py) via `swarm/sw lean-pressure` because this workstation
does not have the full pressure cache.

## build

Test the split and typed candidate **2df7ddd7e6916ed4586db056f5026955ad5a0a98**.
The local [pilot](../pilot.txt) and the [term comparison](../terms.txt)
justify testing the complete revision. This cached Lake check can run while
the matched timings are in flight. Stage an ordinary Git archive of
`lean-pressure` from **that commit on the X315 branch** into
`../in/ORCH-X315-2df7ddd7e6916ed4586db056f5026955ad5a0a98.tar` as for
`pressure_merged.sh`. The lane's two driver files `cluster/build.sh`
and `cluster/check.py` run from the cluster checkout, which also has
`swarm/X235/Export.lean`. From its root in conda env `qs` run

```bash
bash swarm/X315/cluster/build.sh
```

**Resources** are one node, 12 cores, 192 GiB, 8 h. Expect 1–3 h with the
new term shape, less if the cache stops invalidation early. No newly stale
338 GiB or larger check is expected. Preemptible is fine. Requeue the same
command to reuse the private cache and completed traversal. The job checks
the verified 33707756 pass lines and pinned archive, copies the build with
`cp -a`, uses the standard Mathlib package link and lets Lake check freshness.
Nothing in the donor project is written. Keep the private project for ORCH's
integration and any follow-up check.

**Questions and outputs.** Traverse 20's original compiled proof with
[X235](../../X235/AUDIT.md), using types, bodies, auxiliary data and alternate
bodies. Build `QS.Proofs.ParticularAlgebraicity` and its interface test
first, then repeat the traversal and check the root. The after traversal
must not even load any of the nine late modules and must load both new ones.
An unexpected reached constant before the change deserves inspection.
Build groups have wall, user, system and largest-process RSS from GNU time.
Each group can include more than one module. The exact commands in
[build.sh](build.sh) cover all affected imports including
`QS.Proofs.TransverseEndFastGlobal` and `QS.Tests.OneCircleWitness`.
Check the eleven affected companion proofs up to 44, both witnesses and
four applications for only the three standard axioms. Any nonzero exit
leaves this revision unverified. Please return the first complete error.

**Return** Slurm log and `checks.tgz` (or `logs/` on failure) in
`../out/X315/build/run-2df7ddd7e6916ed4586db056f5026955ad5a0a98/`.
Do not send the large raw exports, absolute path lists or build products.
The workstation rehearsal `bash swarm/X315/cluster/build.sh --small` used
the cached `+QS:leanArts`, the same X235 exporter, and a real axiom report
on `Nat.add_comm`. It walked 47 names and passed.

## families

Use the same pinned tar as for **build** (2df7ddd), no further staging of
Lean sources. From the repository root in conda env `qs` with the updated
`swarm/X315/cluster/{bench.py,families.py,families.sh}`, run

```bash
bash swarm/X315/cluster/families.sh
```

**Resources** are one node, 16 physical cores (`--hint=nomultithread`),
96 GiB and 3 h, preemptible, same resume protocol as bench. Expect 30–60
minutes. Use the same read-only 33707756 cache, same options and same CPU
set within each pair. The two jobs share no outputs. Use the candidate's
complete source from the archive and the cache's matching original. Check
that erasing the numeric annotations gives identical files. Alternate which
source goes first. The small test `bash swarm/X315/cluster/families.sh --small`
exercised both sources, all pairs and timing on the workstation with the
same stand-in as bench.

**Question.** Does the simple change transfer to the other large generators?
Measure the initial real recurrence (`InvDegreeFour`), field and integral
pole tests (`InvScaledJets`, `InvPoleLimits`), and the differentiated,
projected and eliminated local rows (`EndSlowRules`, `EndSliceFour`,
`EndForceElimination`). These are six completed M273 targets. No M273 giants
are replayed here. A material regression should be isolated to the relevant
printer before merging. Any nonzero exit leaves that pair unverified.
The separate build job checks the imports of the actual combined revision.

**Return** Slurm log and `../out/X315/families/families.tgz`, or the available
`results/` files on error.

## weights

**One follow-up for the only remaining >15 minute module.** Stage a Git
archive of `lean-pressure` at **8ba1846b9b0d9fc16695928aaf64f0a3793fc61f**
on branch X315 as `../in/ORCH-X315-8ba1846b9b0d9fc16695928aaf64f0a3793fc61f.tar`,
as for build. The cluster already has parent project `2df7ddd` in
`refs/lanes/X315`. Only six files generated by `ends/localfast.py`, their
generator and register change in the Lean tree. Stage this lane's drivers,
including `cluster/{weights.sh,weights.py,bench.py,check.py,X315Proofs.txt}`.
From the repo root in conda env `qs`, run

```bash
bash swarm/X315/cluster/weights.sh
```

**Resources** are one node, 16 physical cores (`--hint=nomultithread`),
96 GiB and 4 h, preemptible, same resume protocol as build and bench.
Expect about 60–100 minutes. The driver requires the private X315/build
project of 33815017 to remain available. It checks the pass lines,
uses a private copy of that build, and never writes to the original.
The copy and Lake stage run first at 12 threads. The paired stage
runs separately at 4 × 4 threads. A workstation rehearsal with
`bash swarm/X315/cluster/weights.sh --small` verified the exact sources
and transformations, the timing harness with stand-ins, the cached
`+QS:leanArts` and an actual axiom check on `Nat.add_comm`.

**Question.** On `2df7ddd`, Lake still recorded 1715 s for EndForceN.
[The local pilot](../weight_pilot.txt) found that ascribing the real
coefficients and exponents in the generated `f.wC` proof expressions
removes most of the typeclass time there. Compare 2df7ddd against
8ba1846 on all six complete modules under the same imports. The Lake
stage builds all affected modules with their new imports and checks
23 axiom reports. A failure there blocks this last edit. A material
timing regression counts against it. The first three jobs and
the passing 2df7ddd candidate remain available either way.

**Return** the Slurm log and `checks.tgz` (Lake and axioms) and
`weights.tgz` (profiles) from
`../out/X315/weights/run-8ba1846b9b0d9fc16695928aaf64f0a3793fc61f/`.
On failure return the available `logs/` and `results/` instead.
Keep the passing private project for ORCH's integration.
