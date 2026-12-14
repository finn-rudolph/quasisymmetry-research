# What the first pressure certificates cost

The three pressure rows C, M and N now share a proof by clearing denominators.
On these rows the largest individual Lean check takes about 12 seconds.
[Replaying all three rows on six kernels](combined_replay.txt) took 22% less
wall time and 42% less peak resident memory. Both proofs passed all six
kernels when the virtual memory ceiling was removed.
The measurements cover specific computations on the workstation. The
[whole-project estimate](implementation.md#cost-acceptance-and-recalibration)
remains provisional.

## Pressure identities in the constant-transform case

The equations use two inverse variables with relations $k k_i=1$ and
$\nu\nu_i=1$. The first proof used two extra polynomials to account for
these relations. In [M193](../../../swarm/M193/result.md) the proof substitutes
the inverses and clears denominators, for row N by $k^{12}\nu^2$. This
removes two large polynomials and reduces the number of product terms for N
from 52,499 to 23,489. The hypotheses on inverses stay in the theorem.

[M200](../../../swarm/M200/result.md) moved the multipliers needed to state
each identity into their own module. This change lets the build omit the
old auxiliary polynomials. The comparison used the three original row
proofs at `ac420cd` and the replacement at `c12abef`, integrated at `731507e`.
The measurements include the supporting Laurent proof.

| Measurement | Original | Replacement |
|---|---:|---:|
| [Kernel time for the largest check](../../../swarm/M200/measure/parts.txt) | 19.5–20.1 s | 11.3–12.4 s |
| [Sequential build of the changed modules](../../../swarm/M200/measure/build.txt), wall time | 57.4–60.0 s | 39.9–41.1 s |
| Peak resident memory for these modules | 2.81–2.86 GB | 2.12–2.17 GB |
| All three rows with the 19 shared modules, wall time | 132.1–137.3 s | 115.9–127.9 s |
| [Successful replays of the combined export](../../../swarm/M200/measure/replay_CMN.txt) under 4 GiB of virtual address space | 2 of 6 | 6 of 6 |

The build ranges cover two runs with cached Mathlib. The replay harness
limits virtual address space, which includes reserved memory. The four
failed replays ran out of address space. Treat them as incomplete. C alone
is close to break-even on build time and its export grows by about 0.6 MB.
Generating the new certificates took 5.24–5.29 CPU seconds. The original
generator alone took 3.57 seconds in its [recorded run](../../../swarm/M200/measure/gen.txt).

### Does a smaller proof save time?

For these identities it did. The [matched rerun](combined_replay.txt)
used both original exports, with the same hashes as in M200. Each job
had a 6 GiB memory budget and no per-process virtual address limit.
The table gives wall seconds and peak resident GB. The last line sums
the six sequential times and takes the highest peak of each run.

| Checker | Original time | New time | Original memory | New memory |
|---|---:|---:|---:|---:|
| lean4lean | 47.27 | 34.52 | 1.88 | 1.20 |
| nanoda | 14.38 | 10.47 | 1.29 | 0.86 |
| leanchecker | 36.90 | 28.56 | 1.96 | 1.28 |
| leanchecker-paranoid | 50.11 | 38.47 | 2.30 | 1.46 |
| con-leche | 66.62 | 56.03 | 2.35 | 1.45 |
| con-ron | 77.53 | 59.83 | 3.77 | 2.17 |
| All six | 292.81 | 227.88 | 3.77 | 2.17 |

The original con-leche process mapped 7.63 GB and had only 2.35 GB
resident at peak. A virtual limit can stop a valid proof even on a
machine with ample free RAM. Total CPU time fell from 302.61 to 237.49
seconds. This is one run per version on a shared workstation. The
timings exclude generating the proofs and exporting them.

A different way to reduce memory is to split one large check into
separate pieces. This can cost time when it repeats work. In the
[M190 block experiment](../../../swarm/M190/first_pass.md) the final sum
still took 21–22 seconds for each of three block sizes. Extra partial
products made the total cost larger. Assess the full calculation,
including the final sum, when choosing a split.

## What stays fixed

* The [comparison of exported types](../../../swarm/M200/measure/compare_CMN.txt)
  found 898 matching declarations among the inputs to the six row statements.
  The comparison includes the defining data and the hypotheses. Lean checked
  the new proofs, and the [corruption tests](../../../swarm/M200/measure/tamper.txt)
  exercise their sensitivity to changed inputs.
* The paper statements import mathematical definitions and exclude proof and generated data modules.
  `python3 lean-pressure/interfaces.py --files` lists the imported project files
  and fingerprints their contents. The 17 paper statements present at integration
  had identical fingerprints. Changes in a physical assumption, sign convention
  or conclusion require separate mathematical scrutiny.
* [Companion 19](../../../lean-pressure/statements/PressureRows.md) requires
  deriving the equations from the physical disk. The pilot concerns reductions
  on four inputs in one regime. It does not establish the derivation or the
  six other rows. See [X175's obligations](../../../swarm/X175/result.md#proof-and-certificate-obligations).

## The angular determinant

[M191](../../../swarm/M191/result.md) proved a general formula for the first
factor. [M197](../../../swarm/M197/result.md) checked one nontrivial set of
Taylor coefficients for the full eight-row problem. A direct Laplace expansion
hit the 4 GB cap. Reusing checked minors made the full determinant feasible.
For the degree and top coefficient alone, a weighted calculation used 34
leading coefficients. Its largest check took 1.3–1.6 seconds, compared
with 7.6–7.8 seconds for the full table.

The [sandboxed comparator](../../../swarm/M197/replay/verified.txt) accepted
both challenges with all six kernels and rejected the wrong sign. They check
different conclusions. The full challenge also includes the link to the
specified input jet and divisibility by the rigid factor. The general
determinant argument and its use in continuation remain open in Lean.

## Connecting the identities to smooth fields

[M201](../../../swarm/M201/result.md) constructs the differential ring and
proves the required rates and inverse relations from the smooth data of 19.
The argument applies to an open set in arclength.
[M205](../../../swarm/M205/result.md) proved three input equalities
directly from the frozen recurrence in the pilot regime. The four table
inputs should be $3Q_2$, $24C_{32}$, $12Q_3$ and $360C_{43}$. Only the last
equality is still open in Lean. The [review](../../../swarm/M205/REVIEW.md)
gives a smaller coefficient calculation for it. Deriving the data of 19
from a physical disk is a separate open step. The input lemma
`QS.PressureRowModel.InputIdentification` names a specific encoding
of the inputs, so it stays outside the 44 paper statements.

## Current project build on the cluster

[Job 33058341](../cluster_out/ORCH_cold/cold_33058341.txt) ran the
[clean build script](../../../swarm/ORCH/cluster/pressure_cold.sh)
on commit `3a42ddd` with four CPUs and 48 GiB allocated. It started with
an empty project build directory and cached Mathlib. The register,
build and axiom audit passed in 1,587 seconds. The Slurm batch step
reported 8,175,528 KiB maximum RSS (7.8 GiB). The largest single process
reported 5,106,700 KiB (4.9 GiB).

The snapshot has 328 project files, 5,232 declarations checked and
28 of the 44 main statements frozen. Five have complete proofs. Nine
witnesses are also proved. This measurement includes named open lemmas
and excludes comparator replay. Much of the algebra and continuation
proofs is still missing. The final build time and peak memory remain
uncertain.

## Time and memory in the degree-three input calculation

[Job 33059898](../cluster_out/M209_paired/paired_33059898.txt) ran
M209's three variants at `eabd0e7` twice on the same node, in opposite
orders. Each run had two CPUs and a 32 GiB job limit. All files passed.
Each row below covers the tests for $C_{32}$ and $Q_3$ together.

| Division of the work | First pass, wall s | Reverse pass, wall s | CPU s, first and reverse | Peak process RSS, GiB |
|---|---:|---:|---:|---:|
| 9 stages and the final comparison | 265.52 | 240.97 | 154.13 and 145.14 | 5.03 |
| 3 stages and the final comparison | 158.01 | 153.47 | 118.65 and 114.42 | 7.99–8.00 |
| 1 check | 124.01 | 122.04 | 114.10 and 111.08 | 16.74–16.75 |

Each file was checked by a separate `lake env lean` process with the
same prebuilt dependencies. Wall times add the per-file timings,
including repeated loading of imports. Data generation, the initial
import builds, writing compiled modules and independent replay are
outside this comparison. The coarse files test the stages separately
and check the final implications with those stages as premises.
Integration into the full package requires a separate test.

The coarser split saves roughly three quarters of the wall time that
combining all ten files would save. The last 31–34 seconds of savings
cost another 8.75 GiB of peak memory. The gain here comes from changing
the calculation. A larger allocation by itself cannot eliminate a
repeated computation. The earlier three-row replay also showed that
an algebraic simplification can lower both costs.

### Computing just the coefficients required for the two input rows

[Job 33062437](../cluster_out/M209_fastcmp/fastcmp_33062437.txt)
repeated the comparison on one node with M209's new method at
`9e8f2b5`. The new calculation extracts only the needed entries of
the degree-three polynomials. Both rounds used the same order,
two CPUs and a 32 GiB allocation. All 48 file checks passed.

| Method | Wall seconds, passes 1 and 2 | CPU seconds, passes 1 and 2 | Largest process RSS, GiB |
|---|---:|---:|---:|
| Selected coefficients, five files | 117.7 and 113.5 | 61.5 and 60.7 | 4.45–4.46 |
| Original, ten files | 240.7 and 237.0 | 132.8 and 129.7 | 5.01–5.03 |
| Four files | 148.9 and 144.5 | 104.8 and 101.3 | 7.99 |
| Single evaluation of the original calculation | 108.3 and 104.3 | 97.0 and 93.4 | 16.74–16.75 |

These use the prebuilt imports and timing convention above. The
separate data-module tests took 11.5 and 11.8 seconds for the new
method and 36.6 and 38.7 seconds for the original one. The new method
roughly halves wall time against the ten-file calculation and lowers
peak process memory. Actual project savings depend on which of the
original stages are needed elsewhere. In particular, compiling both
proofs still incurs the cost of the original stages.

## The remaining quartic input in the pilot

[Job 33064148](../cluster_out/M213_full_check/full_check_33064148.txt)
used the project at `3a5e111` with the four proofs in M213's patch and
a private copy of the earlier `3a42ddd` build. All four source hashes
match the proofs at `7e428fb`. The eight-core project check took
451 seconds. The whole allocation including the separate axiom audit
took 490 seconds. The Slurm batch step reported 44,497,960 KiB peak
resident memory (42.44 GiB). This is an incremental project build
with cached Mathlib. The two large degree-four checks run in parallel.

The build checked 6,082 declarations. The dedicated audit of
`QS.PressureInput.c43_input` and `QS.PressureInput.inputIdentification`
reported exactly the three standard axioms. This establishes the
algebraic identification for the pilot. The physical derivation of 19
and the independent replays of these large proofs remain separate work.

The earlier test of B reached Lean's default heartbeat limit.
[Job 33062416](../cluster_out/M213_stageb/stageb_33062416.txt) checked
the same expression with a higher limit in 232 seconds and 27.8 GiB
peak process memory. In the assembled proof, this limit is scoped
to the B calculation.

### One evaluation of the selected coefficients

[Job 33062443](../cluster_out/M209_fastone/fastone_33062443.txt)
took 53.31 s wall, 40.67 s CPU and 7.78 GiB process RSS on node1911.
This uses the same node as the five-file comparison above, with 16 GiB
allocated. The one-file proof also computes the degree-two shape.
It trades roughly 3.3 GiB of additional peak process memory for around
a minute of wall time. It also improves time and memory over the
original single evaluation (104–108 s, 16.7 GiB). These results apply
to the two identities considered on their own. The quartic proof
reuses some intermediate results of the original calculation.

On a second node, keeping the calculation fixed, the
[16 GiB run](../cluster_out/M209_fastone/fastone_33066385.txt)
took 74.8 s. The two 32 GiB runs took
[71.2 s](../cluster_out/M209_fastone/fastone_33062444.txt) and
[73.4 s](../cluster_out/M209_fastone/fastone_33062445.txt). All three
peaked at 7.88–7.89 GiB process RSS and had the same Slurm warning
about simultaneous multithreading. These observations give little
reason to double the allocation for a single evaluation. They do
show a substantial advantage to changing what gets computed together.

## Smaller quartic checks (M220)

[Matched run on one node](../../../swarm/M220/result.md) in
[job 33071365](../cluster_out/M220_matched/matched_33071365.txt).
The same quartic input now follows from 37 small evaluations at the
keys used in the proof. Lean verifies how they combine. The two
earlier routes remain available as replays.

| Standalone tests, one thread each | Four whole tables | Eleven modules of smaller checks |
|---|---:|---:|
| Largest process RSS | 27.88 GiB | 4.67 GiB |
| Total user CPU | 445.5 s | 399.7 s |
| Sum of elapsed times | 540.3 s | 556.8 s |
| Longest single file | 244 s | 97 s |

The largest process used about a sixth as much memory. The extra imports
cost time sequentially. The longest single file gives a lower bound on
the elapsed time for a parallel run. The batch peak includes the old route.
The separate eight-thread project check with dependencies cached took
5 min 24 s. A cold comparison of both complete builds remains unmeasured.
