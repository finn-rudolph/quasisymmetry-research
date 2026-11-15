# Search evidence ledger (not a final lane result)

All quantities below are numerical unless explicitly identified as the interval
certificate. No stage10 zero, original-problem positive minimum, or global
nonexistence result has been established. Work remains active; see NOTES.md.

## Definitions and scope

B=grad chi, Delta chi=0. Stage L retains chi through degree L and u through
L-1; bracket/divergence through L-2 and u.B-1 through L-1. The independent
harmonic basis is inherited from M16/X3. Weighted residuals use X3's fixed
row scaling. Raw residuals are monomial coefficients; the interval certificate
uses raw infinity norm and is therefore not directly comparable to weighted
search norms.

Canonical normalization has B0=e_z, u0=(a,0,1), a free, and Frobenius
||Hess chi(0)||=1. G=B.grad |B|^2 and E=|grad F cross grad G| are evaluated
in this normalization. K3 is the smallest/largest singular value ratio of
the magnetic Killing map through degree3, using the stated rotationally
invariant polynomial weights (newton.py). K3>0 excludes any nonzero Euclidean
Killing generator compatible with this finite jet. S=||sym grad u(0)|| is
an additional diagnostic; its positive floor was eventually lowered to1e-8
because it is not a requested boundary of U.

All searches impose signed G, E and K3 positive lower bounds. These are
artificial compactness guards inside U, not the actual boundaries G=0,
E=0 or K3=0. Contact with a positive guard does not prove a boundary infimum.

## Main searches

| Artifact in runs/ | Final weighted residual | Main observation |
|---|---:|---|
| cert10.json | 1.078e-3 | Exact-envelope trust-constr, checkpoint recovered after final serialization failure. |
| dense_cert10.json | 2.453e-4 | Dense exact-Hessian trust method, checkpoint recovered. |
| old27.json | 1.701e-6 | All guards inactive, indefinite/nonstationary endpoint. |
| mf_cert.json | 1.879e-4 | Stage9 manifold; K3 reaches .0073258 guard, still descending. |
| mf_fresh0.json | 3.863e-5 | Randomly perturbed/retracted stage9 start; K3 reaches .0075242 guard. |
| full_b3.json | 2.013e-5 | Extra strain guard binds; not evidence for a requested U boundary. |
| b3_nostrain.json | 1.368e-5 | Release strain; K3 approaches .00029065 guard, indefinite endpoint. |
| mf_s0_retry.json | 2.112 | K3 reaches .0024754 guard; poor basin, nonstationary. |
| fixedk_fresh0.json | 1.532e-5 | Positive local minimum supported only with K3 fixed at .00753175. |
| fixedk_half.json | 1.829e-7 | Halve fixed K3; still descending, clean rank gaps but ill-conditioned. |
| fixedk_half_continue.json | 1.104e-8 | Same fixed K3, smaller rank cutoff; all required metrics positive. |
| hp_initial.json | 1.10354707245e-8 | 120-digit evaluation; lower constraints <4e-77, negative Hessian mode. |

Three new random starts fresh9_0..2 were made by perturbing the null tangent
of X3's certified family and retracting. They explore that component, not
three independent algebraic components. Only fresh0 was continued deeply;
M16 b3 and s0 and X3/free27 supply other numerical histories, not a proof
of exhaustive coverage.

The fixed-K minimum has a verified finite-difference positive weakest
curvature (1.2665e-10) and small projected gradient. audit_fixed.py then
RELEASES the K equality and explicitly lowers the objective while all original
inequalities remain strict. Therefore it is not case(b) in the mission.

## High precision

The independent rational assembly in rational.py confirms the small float
residuals are nonzero. highprec.py additionally re-solves the independent
stage9 equations plus normalization in a polynomial coordinate chart and
eliminates all active high fiber directions in120-digit Arb arithmetic.
All205 fiber directions are checked, although only185 independent columns
are used in its Gram solve. The initial span defect is1.05e-104 and full
orthogonality defect1.72e-116.

The high-precision Hessian-vector audit passes with relative error2.95e-4
at epsilon1e-6; weakest directional curvature is -3.923811e-13 by finite
difference versus -3.923876e-13 analytically. Thus this near-zero is not a
positive minimum. Midpoint Newton refinement is not a validated existence
certificate. The current continuation releases the K equality and uses
K3>.000941469, |G|>.00530473 and E>.0413242 (plus S>1e-8).

## Failures and limits

Initial b3/s0 manifold correctors failed too-strict float tolerances. The b3
manifold Hessian finite-difference audit was inaccurate and that path was
rejected; its full-envelope audit passes. s0 was retried at a documented
looser constraint tolerance. A90-digit full-system Newton attempt from
fixedk_half accepted no trial in a short line search: no obstruction follows.
The first repeated Arb audit ran out of memory; removing JAX from the
value-only guard path allowed it to pass under the same3 GB cap. All these
are algorithm/resource failures, not mathematical exclusions.

Exact second-derivative formulas and proofs: hessian.md, manifold.md,
highprec.md. The exact symbol-rank lemma and interval local exclusion are
separate in extension_certificate.md. No finite-jet result supplies nested
tori, convergence of an infinite formal series, or a FOUND equilibrium.

## Subsequent high-precision continuation and explicit conditions

hp_small (120 digits) accepted6 steps to1.09931306525e-8. It was stopped
at a complete checkpoint to use the tangent predictor. hp_predict (80 digits)
reproduced that checkpoint to over60 digits, then completed24 steps to
8.66345944487e-9, lower constraints5.04e-55, G=-.114158,E=.0745111,
K3=.00353713. The endpoint is nonstationary with an indefinite chart Hessian.
These steps all retained the same positive G/E/K3 thresholds.

M18 identified the explicit condition Phi=[Delta(u.gradF)]_6. X12's
compatibility.md proves all-level real sufficiency without modular rank
assumptions and derives a constant metric making28 explicit quadratic
residuals EXACTLY equivalent to the old235-row minimized objective in the
canonical B0=e_z gauge. projection.py implements this reduction and lifts
saved points back to full stage10 coefficient vectors.

check_projection.py PASSED at80 digits: value difference5.74e-80,
gradient1.37e-72,Hessian1.40e-67, full reconstructed residual difference
5.82e-80. Full runtime31.96s and explicit31.78s: no claimed speed advantage.
An independent FD audit of the explicit representation at epsilon1e-7
passes with relative H-vector error7.13e-5. Subsequent hp_explicit continuation
uses the same objective and guards. Its current status is in NOTES.md.

M18 also found numerical stellarator-symmetric stage10 jets at G=0 and
reported tangent evidence against a local branch into G!=0. This is outside
X12's requested stratum and does not settle it; M18 is working that branch.

## Final numerical endpoint and rigorous follow-up

The exact-Hessian explicit run reached8.28589e-9; a residual-Jacobian FD
audit (relative3.51e-7) preceded a GN trial-model comparison that retained
the exact Hessian in every evaluation. That comparison reached4.59332e-9.
The final same-guard round hp_guard reached3.82891113868e-9 and repeatedly
rejected trials solely for the invariant-cross guard. Its final metrics are
G=-.11753282,E=.04132534956,K3=.00210121277, against floors .00530473,
.04132417547,.000941469 respectively. Coefficients have raw maximum1;
constraint residual3.42e-79. The exact Hessian remains indefinite and the
Newton correction infinity norm is.12645: this is not stationary.

This is actual finite positive-guard contact, not evidence that the
unconstrained infimum requires E=0, and not a global case(c) theorem. Earlier
independent numerical branches contacted K3 guards. Holding K3 fixed once
produced a positive minimum only on that slice; releasing K3 explicitly
lowered the objective. No original-problem positive interior minimum or
stage10 zero was established. The three nearby random stage9 starts are
from one component; coverage is not exhaustive.

The final lower stage9 jet was subsequently validated as an exact real
normalized nonsymmetric solution on U (optimized_certificate.md). Its
minimum over new coefficients with that lower jet FIXED is rigorously
positive at3.828911138683841e-9, and a lower-coefficient neighborhood is
uniformly excluded. These local statements do not decide the full search.

The strongest original-center exclusion is now radius.01 with raw residual
>3.276, using exact cubic cancellation and centered interval Taylor bounds.
The old determinant/Neumann proof remains a separate earlier certificate.
