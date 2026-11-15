# X3 result: stage 10 remains open; stage 9 now has a validated real certificate

Status: finished this lane, honestly stuck on the stage-10 decision. No nonsymmetric stage-10 jet, no obstruction theorem, and no FOUND. All runs have ended. The new reusable results are an explicit low-order normal form, a correct complete affine reduction, and a validated nonsymmetric stage-9 solution with the expected local dimension.

## Hypotheses and scope

Vacuum B=grad chi, Lap chi=0, with a quasisymmetry witness normalized to C=u.B=1:

    div u=0, [u,B]=0, u.B=1.

This is the local C!=0 witness system accepted by the referee for M16. Define F=|B|^2, G=B.grad F. The positive control lies in the real stratum B0!=0, G0!=0, grad F x grad G!=0, sym grad u(0)!=0. Stage L means chi through degree L, u through degree L-1, bracket/divergence equations through degree L-2, and dot equation through degree L-1. A finite jet is not an infinite formal solution or a quasisymmetric field on an open set. No compact nested tori have been constructed.

## 1. Structural reductions — LEMMAs, written proofs

`affine_reduction.md` gives complete proofs.

- **Correct affine cutoff.** The factor levels in a level-l quadratic equation sum to l+1. High variables of levels>=h enter affinely precisely under the uniform sufficient condition 2h>L+1. Thus eliminate levels>=6 at both stages9 and10. The inherited shorthand "levels>L/2" is incorrect at odd stages; level5 times level5 contributes at stage9. This does not retract M16's count, which did not use this implementation.
- **Complete affine elimination.** Write all equations as b(x)+A(x)y. They admit a high completion iff r=(I-AA^+)b=0. On a constant-rank stratum the exact ambient derivative is dr=P J_x dx-(A^+)^T(dA)^T r. Both moving-projector contributions are retained; no syzygy rows are numerically discarded in the search.
- **Stage2 normal form on G0!=0.** Normalize B0=ez, u0=(a,0,1), a>0. All derivative data are explicitly parametrized by seven real numbers h11,h12,h13,h23,s,t,w, with G0=-2a*h13 and ||sym grad u||^2=2(s^2+t^2). Spatial scaling sets h13=1. The displayed matrices and proof are in Lemma4. This alone gives no higher-stage obstruction.

## 2. Nonsymmetric stage9 — validated computational CLAIM with proof argument

The independent rational assembly in `mp_polish.py` refined a perturbation of M16's d27 branch at90 digits to maximum raw residual3.45e-79. Then `certify9.py` validated an actual real zero, rather than identifying that decimal approximation with an exact zero.

The proof argument in `stage9_certificate.md` is:

1. The exact divergence identity removes84 bracket-z equations, leaving561 equations in594 variables. Vanishing of these561 implies all645 original equations.
2. Fix33 coefficients at the specified decimal center. On the remaining561 variables, interval arithmetic at110 digits and conservative IEEE754 matrix-product bounds establish

       ||C||_inf <190000,
       max row Hessian absolute sum <17440,
       max raw residual <3.46e-79,
       ||I-C Df||_inf <2.2e-6 at the center.

   A radius1e-40 coefficient box is mapped strictly into itself by x->x-C f(x), with contraction<3e-6. Banach's theorem supplies an exact zero on this square slice.
3. Throughout the box G0 lies in(-.021173,-.021172), and the first component of grad F x grad G lies in(-.145551,-.145549). A strain component is also separated from zero.
4. A six-row minor of the six Euclidean Killing columns K.chi, using monomials of degrees1..4 only, lies in(-1.880,-1.879). Thus non-symmetry is visible in the low jet, not merely in free highest-degree terms.
5. The same nonsingular561-column Jacobian and the implicit-function theorem give a smooth33-dimensional local family of full stage9 solutions near this point. This validates M16's stage9 dimension at one real solution.

Evidence designation: **CLAIM, validated computer-assisted certificate, referee review requested**, following the protocol for computational evidence. The complete mathematical implication and arithmetic assumptions are written out. The result does not prove stage10 solvability, convergence of an infinite extension, or toroidal topology.

Files: `stage9_certificate.md`, `certify9.py`, `mp_polish.py`, `runs/cal9mp_decimal.json`, `runs/certcenter_decimal.json`, `runs/certificate9.json`, `runs/certificate9_low.txt`. The older `certificate9.txt` used a redundant higher-degree Killing minor; the latest certificate uses the stronger low-order check.

Reproduce using committed decimal data, without M16's ignored numpy files:

    SW_TIMEOUT=1800 swarm/sw run X3 swarm/X3/certify9.py

## 3. Stage10 searches — negative numerical CLAIMs, not minima or nonexistence

`reduced.py` independently assembles the sparse quadratic system, exact Jacobian and contracted Hessian, and implements affine variable projection. Comparisons with M16 and finite differences are in `runs/check_reduced.txt`. At stage10 the tested high block has rank620 in640 columns, leaving134 nonlinear coordinates with all six level1 coefficients fixed. Subsequent runs free the remaining physical level1 parameter a while fixing rotation/chi-scaling gauges. These are searches on the rank620 stratum.

Spatial scale is ||Hess chi(0)||=1. Guard penalties keep strain, signed G0 and |grad F x grad G| above fractions of their starting magnitudes. Actual endpoint magnitudes are recorded; finite penalties are not exact inequality constraints. Objectives use fixed row weights, never division by the high-degree inhomogeneity.

| Run | Weighted residual, start -> end | Maximum raw residual at end | Behavior |
|---|---:|---:|---|
| guard27, fixed level1,400 calls | 1.49e-2 ->2.58e-6 | 6.39e-6 | eFG approaches its .04170 guard; strain .385 |
| free27, a released,600 calls | 2.58e-6 ->2.47e-6 | 6.22e-6 | eFG at .04133262 guard; strain .383 |
| freeb3, a free,300 calls | 4.44e-3 ->3.81e-5 | 7.40e-5 | strain at .00095879 guard; G=.538,eFG=.664 |
| frees0, a free,300 calls | 1.70 ->2.27e-2 | 4.35e-2 | strain near .03827 guard; coefficients remain large |

These are three starting branches; the first two rows continue the same branch. Every run ended at its evaluation budget. None certifies a local minimum. Boundary attraction is weak negative evidence only, and cannot exclude a coincidence stratum elsewhere. No endpoint is close enough to a zero to justify a stage11 extension claim.

Endpoint coefficients and diagnostics are in `runs/{guard27,free27,freeb3,frees0}.json`; source jets are archived in `runs/source_{d27,b3,s0}.json`. `search.py` accepts either these JSON coefficient files or numpy arrays. `runs/archive_checks.txt` independently rechecks endpoint residuals.

An additional conditioning finding: d22's apparently strong strain (.95 relative to grad u) coexists with tiny magnetic variation when normalized by the combined second-level norm: G0=-.0018 and eFG=2.4e-7. Angle-only tests do not detect that imbalance. This motivated magnetic-Hessian normalization; it is not an exclusion of the d22 branch.

## 4. What remains open and why I stopped

M16's28 conditions on a23-dimensional quotient remain a count. The new stage9 certificate provides a rigorous positive calibration but supplies no nonvanishing identity for the stage10 conditions. The affine reduction still leaves a substantial nonlinear low-order system; no small factorization, resultant, or positivity certificate emerged. Guarded local searches approached the same symmetric/degenerate boundaries seen by M16. I have no further promising tractable reduction to pursue in this lane.

Open: nonsymmetric real stage10 zeros on this family or other components; rank-drop/coincidence strata; cases G0=0 or grad F x grad G=0; stage11 extension of any new stage10 jet; an open-set vacuum theorem. Further progress needs a structural identity for the reduced stage10 equations or a method that searches their exceptional components, not promotion of these local search failures into a proof.
