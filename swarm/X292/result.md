# X292 · Finite isotropic directions in 20 and 13

**DONE. Both assigned statements are proved and checked in Lean.** The [unconditional audit](verified.txt) gives only `propext`, `Classical.choice` and `Quot.sound` for each root. There is no new or inherited open lemma in either dependency closure. No mathematical GAP found. No frozen statement changed or needs revision.

| Companion | Assigned theorem | Result |
| --- | --- | --- |
| 20 | [`QS.ParticularAlg.Fast.Branch.Isotropic.tilt`](../../lean-pressure/QS/Proofs/AlgFastBranchPoleTests.lean) | Proved. A finite isotropic face forces x to be small, contradicting the given non-smallness. |
| 13 | [`QS.RankTransverse.V.Path.iso_limit`](../../lean-pressure/QS/Proofs/TransverseInvPath.lean) | Proved for either sign. The proof does not need `hg`, `hs`, `dv` or `Path.no_other`. |

The local checks ran at `2734551`. The entire `lean-pressure/` tree matches `298b5e3`, already shared with X293 and X294. Neither lane needs a source update. The provisional [conditional report](result_1.md) is superseded.

## Reusable exclusion

For any prime Q of the signed image ring, `u.frame.tilt ≤ Q` implies x ∈ Q. Equivalently, on the image closure the six equations

```
c = Y = t−1 = (4+x)a+x = b−(2+a) = s+2b−2a(1−a) = 0
```

force x = 0. No dimension bound, curvature genericity at the landing, or stability of Q is required. The result also applies to a fixed vertical landing once these equations hold. Use [`QS.Isotropic.System.exclusion`](../../lean-pressure/QS/Proofs/AlgIsotropicArc.lean) through [20's `Signed.tilted_prime`](../../lean-pressure/QS/Proofs/AlgIsotropicBranch.lean) or [13's `Signed.tilted_prime`](../../lean-pressure/QS/Proofs/TransverseIsotropicSystem.lean). Import `QS.Proofs.AlgIsotropicRead` and supply `QS.Isotropic.Check.rigid QS.Isotropic.Check.direct` for the series hypothesis.

## Why the common proof works

1. [`finite_iso`](../../lean-pressure/QS/Proofs/AlgIsotropicPlace.lean) takes the prime of elements of positive order in the finite chart. Both choices of the imaginary unit give the same six signed equations. In 13, [`scalar_base` and `chart_limit`](../../lean-pressure/QS/Proofs/TransverseIsotropicLimit.lean) transfer the real base with J and the unsigned chart to this argument. In 20, [`double_spin`](../../lean-pressure/QS/Proofs/AlgIsotropicLimit.lean) matches the doubled last equation.
2. Suppose x is nonzero modulo Q. [`approach`](../../lean-pressure/QS/Proofs/AlgIsotropicApproach.lean) uses X281's `Frame.Core.stable` to pass to a differential prime under Q. For −D, the functions (x+2)/x and ℓ/x² have weights 2 and 6. Taking constant terms gives the equilibrium (x,t,a,b,s,Y,c,ℓ) = (−2,1,1,3,−6,0,0,0), including the case x = −2 to begin with.
3. At this point c is a nonzero ring element with logarithmic rate 2. [The tangent calculation](../../lean-pressure/QS/Proofs/AlgIsotropicTangent.lean) shows that each positive tangent eigenvector moves c, t−1 or Y and has integral rate. The pressure row eliminates the remaining block on x,a,b,s, with rate 12 handled by invertibility. [`Fixed.multiplicative_arc`](../../lean-pressure/QS/Lib/AlgIsotropicEuler.lean) then gives a nonconstant positive arc in arbitrary dimension. At a first failure of the Euler recurrence the defect kills products in the maximal ideal. The last nonzero nilpotent iterate would give a tangent eigenvector invisible to all three multiplicative coordinates.
4. Along that arc ℓ vanishes by its negative rate. The norm forces c = 0, reaching the section where both systems give [the same field and corrected pressure law](../../lean-pressure/QS/Proofs/AlgIsotropicSection.lean). This is the shortcut relative to X153 P and L. The contradiction comes from the positive arc at x = −2 itself. There is no need to continue a moving H1 branch to x = 1 for the quadratic projection. Both applications use X281's signed laws via their existing `Core` interface.
5. [Series uniqueness](../../lean-pressure/QS/Proofs/AlgIsotropicSeries.lean) leaves only U = [z⁴]Y and V = [z⁶]t free. The x,a,b,s block has determinant (n+2)(n³−6n²−n+24) ≠ 0 at positive integer n. [`Check.direct`](../../lean-pressure/QS/Proofs/AlgIsotropicCheck.lean) verifies a trial jet in all six equations through order 18 and four pressure comparisons. [`Check.rigid`](../../lean-pressure/QS/Proofs/AlgIsotropicRead.lean) interprets them over every characteristic-zero field. Order 4 gives U(4d+9) = 0. If U ≠ 0, then d = −9/4, order 10 forces V = 0, and order 16 gives a contradiction. When U = 0, order 18 forces V = 0 for all profiles. The arc must be constant.

## Verification

The single direct kernel calculation stayed intact. The local attempt exceeded 5 GB. At `a05f818` job 33367166 timed out and job 33392593 exceeded 512 GiB. Job **33402889** passed the same check using the cached build `LEAN_NUM_THREADS=1 lake build QS.Proofs.AlgIsotropicCheck`. It took 8014.54 s wall, 5710.98 s user CPU and 2185.50 s system CPU, with largest process RSS 726188160 KiB. `Check.direct` uses only `propext`. The input source still matches that revision. The check computes from X271's signed field and pressure polynomial. This lane adds no large generated file, intermediate table or new data dependency.

Lake accepted the installed cluster artifact. The two commands below exited 0 with the shared lock. The [audit generator](audit-inputs.sh) reproduces the final scratch input with SHA-256 `371a7108abe5a648af2e1844a1f49018008f876396ba0e220409bd01d73bff9e`.

```sh
bash swarm/X292/audit-inputs.sh
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X292 lake build QS.Proofs.AlgIsotropicCheck QS.Proofs.AlgIsotropicRead QS.Proofs.AlgFastBranchPoleTests QS.Proofs.TransverseInvPath
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X292 lake lean scratch/X292axioms.lean
```

All twelve targeted axiom reports passed. The two source modules still contain separate unfinished statements at the tested revision. In 20 these are `Angle.axis`, `Isolated.exclude`, `LargeTilt.exclude`, `Vertical.axis` and `Vertical.beta`. In 13 they are `Path.no_other`, `Path.fast_center` and `Path.fast_grading`. None is a dependency of the assigned results. These are writer checks. Integration and independent review remain with ORCH.
