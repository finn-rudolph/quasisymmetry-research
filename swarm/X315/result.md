# X315 · Faster generated calculations for 13 and a smaller interface for 20

**Solved. Keep the pressure tree at `8ba1846b9b0d9fc16695928aaf64f0a3793fc61f`.**
The [paired trials](measurements.md) took RawTangent from 5087.83 to
114.10 seconds. The [last trial](weights.txt) took EndForceN from
1993.97 to 66.70 seconds. Companion 20 builds without any of the nine
modules deriving the corrected equations from the raw rows.

## Proof status

**Proved in Lean, internally checked.** The [final cached build and axiom
reports](weight_build.txt) passed. Every declaration in [the check
file](cluster/X315Proofs.txt) reported exactly `propext`, `Quot.sound`
and `Classical.choice`. The table covers every companion whose imports
could be affected, including 44.

| Companion | Declaration in QS | Status |
|---|---|---|
| 13 | TransverseKernelRigidity.proof | Proved |
| 16 | RankOneCircle.proof | Proved |
| 20 | ParticularAlgebraicity.proof | Proved |
| 22 | ParticularConics.proof | Proved |
| 23 | QuarticRigidity.proof | Proved |
| 26 | CubicFirstExclusion.proof | Proved |
| 29 | PressureP6Rigidity.proof | Proved |
| 30 | DefiniteCircle.proof | Proved |
| 41 | AngularRigidity.proof | Proved |
| 43 | ForceFreeProfile.proof | Proved |
| 44 | PressureRigidity.proof | Proved |

Both `TransverseKernelRigidity_witness.proof` and
`ParticularAlgebraicity_witness.proof` are proved. The other ten reports
cover `Flow.correct`, `Germ.correct`, `Path.fastCoefficient`,
`Correct.constant` and six `FastSpin` weight lemmas. No new or inherited
named obligations, admissions, mathematical GAPs or proposed changes to
frozen statements. The [static audit](audit.txt) checked all 139 frozen
hashes, the transverse data hashes, register coverage and forbidden
constructs in the 49 changed or new modules. The mathematical argument
and its hypotheses are unchanged. No edits to 21, 23 or 25.

## What changed and why

1. **Identify the expensive terms.** In [33812014](bench.txt), keeping
   just RawTangent's ten definitions reproduced 4600 of 4640 seconds
   of typeclass inference and 95.6% of the full module's CPU. On
   `Jet.vW40`, typing the exponents dropped the inference counter
   from 1320 to 37.8 seconds. Typing the coefficients as well brought
   it to 0.875 seconds. The complete file's inference fell to 6.69
   seconds and CPU from 5201.19 to 214.75 seconds with the same proofs.
   InvMid confirmed the effect. [Measurements](measurements.md) gives
   the import controls, peaks and the one final literal that differed
   between the InvMid trial and production.

2. **Remove the derivations from 20.** At `ca8c9d5` I moved all four
   polynomials Q, C, M and N together into
   [InvEquations](../../lean-pressure/QS/Data/TransverseInvEquations.lean).
   Their definitions need just the jet. This also removes the low and
   middle row proofs from 20, going beyond [the proposed split of
   N](../M273/REVIEW.md#next-steps). [InvConditions](../../lean-pressure/QS/Proofs/TransverseInvConditions.lean)
   exports `Correct` and its fixed-curvature lemmas. The four callers
   on the 13 side privately import [InvCorrect](../../lean-pressure/QS/Proofs/TransverseInvCorrect.lean)
   for the actual derivation.

   In [33815017](build.txt) Lake built 20 and its interface test first.
   Its QS imports fell from 1224 to 1217, losing nine and gaining two.
   The new modules took 13 and 5.5 seconds in Lake. The two compiled
   walks from `QS.ParticularAlgebraicity.proof` had identical normalized
   dependency records for 79,643 names. No declaration from either
   group was reached. Other declarations imported by 20 use the new
   interface. The old chain also leaves 22, 23, 26, 29 and 30. It stays
   in 13 and hence 44, whose QS closure grows by two. This establishes
   the import change. There was no paired wall-time measurement for
   building 20 or the entire project.

3. **Apply the change by family.** At `2df7ddd` the [printer](../../lean-pressure/gen/transverse/gen.py)
   gives natural exponents and scalar coefficients their types where
   they occur. Use ℝ before applying the algebra map, and F or R in
   the target field or ring. [33815018](families.txt) found lower wall
   and CPU times for all six additional complete targets across the
   initial recurrence, pole tests and local calculations. EndSliceFour's
   peak rose 12.36 → 12.81 GiB with wall time 1496 → 213 seconds.
   [All eight initial comparisons](measurements.md) support keeping
   the common printer. The slowest remaining module, EndForceN, took
   1715 seconds in the cached build.

4. **Type the coefficients inside proofs too.** A [small elaboration
   trial](weight_pilot.txt) localized another instance of this problem
   to arguments of `f.wC`. At `8ba1846` the [weight generator](../../lean-pressure/gen/transverse/ends/localfast.py)
   adds 3820 real coefficient types and 3515 natural exponent types.
   [Term comparisons](terms.txt) against the [first version](terms_first.txt)
   show that erasing the numeric annotations recovers the split sources
   across all 34 generated files. The split itself retained 177 declaration
   blocks in the [source comparison](terms.py). The Lean checks verify
   the actual applications.

## Matched weight trials

[Job 33835183](weights.txt) used the same host, four cores and cached
`2df7ddd` imports within each pair. The left column of each comparison
uses `2df7ddd`, the right `8ba1846`. Each row is a complete module.
Wall includes imports, CPU is user plus system, and the Lean cumulative
counters may overlap. These are single measurements. EndForceElimination
appears in two experiments with different baselines and machines.

| TransverseEndForce suffix | Wall s | CPU s | Typeclass s | Peak RSS GiB |
|---|---:|---:|---:|---:|
| N | 1993.97 → 66.70 | 2020.60 → 84.43 | 1750 → 4.23 | 9.94 → 4.73 |
| M | 277.90 → 24.87 | 276.17 → 28.29 | 226 → 1.70 | 3.22 → 2.63 |
| Elimination | 213.12 → 45.77 | 560.85 → 98.28 | 525 → 11.30 | 5.69 → 4.57 |
| C | 45.80 → 11.65 | 37.29 → 8.53 | 27.4 → 0.632 | 2.10 → 2.02 |
| Derivatives | 29.96 → 13.28 | 34.33 → 15.71 | 19.9 → 1.84 | 2.25 → 2.17 |
| Q | 8.29 → 7.83 | 4.29 → 3.72 | 0.808 → 0.347 | 1.803 → 1.810 |

EndForceN's wall time drops by a factor of 29.9 even with imports rising
from 6.91 to 12.60 seconds. EndForceQ spends about 6.5 seconds importing
in both runs. Its small timing difference and 0.4% peak increase do not
warrant a separate printing rule. I kept all six changes. The first
build already put RawNormal at 553 seconds and RawArea at 126. I kept
the related solves together given that cost and the extra modules and
concurrent memory a finer split would require.

## Verification and handoff

The [commands and required inputs](cluster/README.md) are pinned in
[build.sh](cluster/build.sh) and [weights.sh](cluster/weights.sh).
From the cluster checkout root in the project environment, the cached
build commands are `bash swarm/X315/cluster/build.sh` followed by
`bash swarm/X315/cluster/weights.sh`. The first uses a private copy of
33707756. The second uses a private copy of 33815017. Lake checked freshness.
The [full graph check](coverage.txt) covers all 443 potentially affected
modules for the first build and all 19 for the last edit, including
`QS.Tests.OneCircleWitness`. The last build explicitly recompiled all six
edited files. Its two Lake stages took 125.57 and 17.32 seconds and its
axiom check took 23.51 seconds. The full job, including copy and pairs,
took 41 min 12 s on 16 allocated cores with 96 GiB requested and 46.055
GiB Slurm batch MaxRSS. Per-stage CPU and peak RSS are in
[weight_build.txt](weight_build.txt).

The [job ledger](../../rounds/R25/JOBS.md) records that 33833117 hit a
scratch file-count quota before measuring anything. ORCH resubmitted the
same input after cleanup. Locally the untyped 312-term weight pilot hit
the default recursion limit. The full cluster pair passed with the
existing module options. An early [scratch trial](pilot.txt) mistyped
indices and was discarded. No unfinished runs or pending requests.

The Git archives of `lean-pressure` have these SHA-256 digests.

| Revision | SHA-256 |
|---|---|
| `2df7ddd7e6916ed4586db056f5026955ad5a0a98` | `e7cc847db24aea937a4b7bccbfe48004174c8ba068c7bdfe1eec20c0b8941699` |
| `8ba1846b9b0d9fc16695928aaf64f0a3793fc61f` | `3820586c07e240c0f2cc9035178efdd37b4eb682a1c39b4d145b32e2049e7fcb` |

The generator check reproduced all 117 outputs (94 Data, 23 Proofs).
To replay the final source and timing checks from the X315 root, use
the unpacked returns from ORCH. [The build summary](weight_build.txt)
records hashes of the stripped Slurm log and all returned weights files.
The raw weights files are excluded from Git by request.

```bash
export SW_CORES=12-13 SW_MEM_GB=4
swarm/sw run X315 lean-pressure/gen/transverse.py --check
swarm/sw run X315 swarm/X315/terms.py
swarm/sw run X315 swarm/X315/audit.py
swarm/sw run X315 swarm/X315/build_coverage.py
d=swarm/X315/cluster_out
swarm/sw run X315 swarm/X315/results.py "$d/weights/weights/results" --weights 8ba1846
swarm/sw run X315 swarm/X315/weight_build.py "$d/weights/checks/logs" "$d/weights_33835183.txt" "$d/weights/weights/results"
```

For integration ORCH can reuse the private cache under
`../out/X315/weights/run-8ba1846b9b0d9fc16695928aaf64f0a3793fc61f/project/lean-pressure`.
Preserve the main branch's full JOBS ledger. The [pressure workflow](../../lean-pressure/README.md#proof-checks)
reserves the combined incremental `check.sh` for ORCH before merging.
The lane checks are internal and do not constitute independent review.
