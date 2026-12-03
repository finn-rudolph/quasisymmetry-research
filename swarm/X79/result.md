# X79 final result

**Whether class T contains an exceptional analytic tokamak remains open.** The lane derived a two-row magnetic-axis test that characterizes regularity. If a guarded regular centre exists at any stage, one exists at stage 15 arbitrarily near the axis. For a round axis, rank 671 at stage nine already guarantees such a centre. Off round, an explicit example with Hessian diag(1,2) has axis rank 672 at stage nine and reaches regular rank at stage eleven. These proofs and exact calculations have been internally checked and await independent review. [Axis test](axis/strain_test.md) · [Stage bound](type/bound.md) · [Off-round example](axis/design.md)

Both full invariant-shear eliminations exhausted the 348 GB solver cap. They returned no basis, so the universal eight-parameter system remains undecided at both primes.

| Run | Prime | Solver time | Peak memory | Evidence |
|---|---:|---:|---:|---|
| SHU1, job 31506593 | 40009 | 3009.4 s | 348.03 GB | No answer, exit 3. [Run log](../../rounds/R15/cluster_out/X79_SHU1/SHU1_31506593.txt) |
| SHU2, job 31505832 | 40031 | 2811.4 s | 348.03 GB | No answer, exit 3. [Run log](../../rounds/R15/cluster_out/X79_SHU2/SHU2_31505832.txt) |

The characteristic-zero bounds still limit this branch. At every admissible Hessian, fixing three of its six lower coefficients leaves finitely many candidates. At a generic Hessian the entire candidate family has dimension at most one. Three other angular systems returned the unit ideal at both primes, graded as two-prime **CLAIM**. [Invariant-shear bounds](axis/projective.md) · [Cluster systems](cluster/README.md)

The [detailed research report](result_1.md) records the evidence for the other results, the surviving cases, and the unpursued ideas with resource estimates. For invariant shear, the unrun follow-up is to fix the round shape ℓ=1, retain every strength and all six lower inputs, and remove the common factor g after substituting S₂=g c.

X79 is closed. All local and cluster runs have ended, and no request is pending.
