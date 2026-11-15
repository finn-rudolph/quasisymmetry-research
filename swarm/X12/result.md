# X12 result: local stage-10 obstructions; existence on U remains open

X12 has finished at a mathematical impasse on the global question. No
stage-10 zero on U, positive interior minimum over the stage-9 family, or
necessary approach to a degenerate boundary was established. There are
proved structural identities, two validated local nonextension regions,
and a new validated normalized stage-9 point on U. All runs have ended.

The system is B=grad chi, Delta chi=0, div u=0, [u,B]=0, u.B=1.
Stage L retains chi through degree L, u through degree L-1, divergence and
bracket through degree L-2, and dot product through degree L-1. Write
F=|B|^2, G=B.grad F and E=|grad F cross grad G|; U means G!=0 and E!=0.
Searches use ||Hess chi(0)||_F=1, canonical B0=e_z and u0=(a,0,1).
“Raw” residuals are polynomial coefficients in the stored harmonic basis;
weighted residuals use the fixed positive row weights of X3's SparseStage
(`Q.rs`, restricted to stage-10 rows). These norms are different.

Under swarm conventions the numerical certificates below are **CLAIMs
(computer-assisted)** pending independent checking, even when their proof
inequalities use outward interval arithmetic. Pure algebraic statements
with written proofs are **LEMMAs**. There is no FOUND claim.

## Proved structural results

**LEMMA: exact real symbol rank.** For L>=2, B0!=0 and u0!=0, the
homogeneous extension symbol on harmonic chi_L and vector u_(L-1) has
kernel dimension L+5 and cokernel dimension (L-2)^2. Thus at stage 10 its
186 columns have rank 171. The normalized witness condition u0.B0=1
ensures these hypotheses. The proof uses surjectivity of nonzero real
directional derivatives between homogeneous harmonic spaces, followed by
integration and cancellation of planar divergence. See
[extension_certificate.md](extension_certificate.md).

**LEMMA: complete one-level compatibility.** For L>=4, every real
stage-(L-1) witness jet with u0.B0=1 extends to stage L exactly when

    [Delta(u.grad |grad chi|^2)]_(L-4) = 0.

M18 discovered this explicit map. X12 supplies a real surjectivity proof
valid at every level, replacing a finite modular rank check: the divergence
syzygies and the displayed compatibility map jointly span the symbol
cokernel. At stage 10 this gives 36 divergence identities and 28 genuine
conditions. These counts do not prove nonlinear incompatibility. See
[compatibility.md](compatibility.md), with attribution to M18's theorem.

**LEMMA: exact metric for the 28 conditions.** For canonical B0=e_z, let
T=[S;C] be the full 64-row cokernel operator and W the stored positive
stage-10 weights. On the stage-9 solution set, with Phi=C E10, let H be
the lower-right 28-by-28 block of (T W^(-2) T^T)^(-1). Then

    min_new_coefficients ||W E10||_2^2 = Phi^T H Phi.

H is positive definite. This preserves the original weighted objective,
including its curvature, when replacing 235 equations by 28 equations.
The proof is weighted least squares on ker T=im(symbol), in
[compatibility.md](compatibility.md). Its implementation is
[projection.py](projection.py).

**LEMMA: scale normalization.** Spatial dilation multiplies level-L
residuals by s^(L-1) and h=||Hess chi|| by s. Consequently
||W E10||^2/(2 h^18), |G|/h and E/h^3 are dilation invariant for h>0.
This justifies the chosen slice; it proves neither a minimum nor robustness
to changing equation weights. See [scaling.md](scaling.md).

## Validated local results

**CLAIM, computer-assisted: an open neighborhood of X3's accepted point
cannot extend.** For every one of the 594 raw lower-coefficient vectors in
the closed infinity box of radius 0.01 about
`swarm/X3/runs/certcenter_decimal.json`, and for arbitrary, unbounded 186
new coefficients,

    max raw stage-10 residual > 3.276.

The box contains X3's accepted exact stage-9 zero. The selected compatibility
row has interval obstruction contained in (-3536.142,-953.319) and row
1-norm at most 290.946. This certifies an open part of the stage-9 family
as nonextendible. Radius 0.02 was inconclusive.

The certificate expands the cubic off-solution compatibility polynomial
with exact rational cancellation and uses outward centered Taylor bounds.
The symbol-annihilating row works even off the stage-9 solution set and
with varying B0; it imposes no bound on the new coefficients. Proof and
reproduction: [extension_certificate.md](extension_certificate.md),
[row_certificate.py](row_certificate.py), and
[runs/row_certificate_centered.json](runs/row_certificate_centered.json).
The older determinant/Neumann certificate is retained as an independent,
smaller-box argument, not the strongest bound.

**CLAIM, computer-assisted: a new exact normalized stage-9 jet on U.**
The 120-digit Arb contraction certificate around the final search endpoint
passes at radius 1e-40. It solves 560 independent stage-9 equations plus
the physical Hessian normalization in 561 dependent variables. Bounds are
Y<1.290e-75, Z<2.095e-111, contraction factor q<2.412e-29, and self-map
bound <2.412e-69. The exact polynomial assembly and normalization map are
checked independently of the midpoint optimizer.

On the whole certificate box, G is near -0.1175328206, two components of
grad F cross grad G are separated from zero, and a six-row Euclidean
Killing minor is near 0.0018145056 and separated from zero. Hence the exact
jet is real, rank two, and nonsymmetric. The invertible square Jacobian
also gives a smooth 28-dimensional family in this normalized canonical
slice. The saved decimal center defines the validated nearby zero; the
decimal center itself is not asserted to be an exact solution.

Proof: [optimized_certificate.md](optimized_certificate.md). Code:
[validate_best.py](validate_best.py). Data:
[runs/optimized_certificate.json](runs/optimized_certificate.json) and
[runs/optimized_certificate_center.json](runs/optimized_certificate_center.json).

**CLAIM, computer-assisted: positive optimal extension residual with this
exact lower jet fixed.** The metric formula, evaluated outward over the
existence box, gives

    min_new_coefficients ||W E10||_2 in
    [3.8289111386838410821061225207e-9 +/- 7.35e-38].

This is a global minimum over all 186 new coefficients at the single exact
lower jet. It is NOT a minimum over the stage-9 family and does NOT meet
mission case (b). Saved new coefficients give raw residual <3.596e-8 and
weighted residual <3.8290e-9 at that exact lower jet.
See [certificate_bounds.py](certificate_bounds.py) and
[runs/optimized_extension_minimum.json](runs/optimized_extension_minimum.json).

**CLAIM, computer-assisted: a neighboring open set is excluded too.**
Allowing all 594 lower coefficients to vary within infinity radius 1e-10
of this center, the direct-row certificate gives raw maximum residual
>1.067e-8 for arbitrary new coefficients. Radius 2e-10 still gives
>5.635e-9; radius 5e-10 was inconclusive. This includes the validated root
and an open part of its normalized local family. See
[runs/optimized_row_certificate.json](runs/optimized_row_certificate.json).
These raw bounds should not be compared as the same norm as the weighted
minimum above.

## Numerical search and limits of its evidence

**CLAIM, numerical:** exact affine-envelope and stage-9-constrained
Lagrange/Schur Hessians were implemented, including moving-projector terms,
with the correct affine cutoff 2h>L+1. Search variants included negative
curvature trust steps, the full and explicit compatibility objectives,
high-precision polynomial charts, a Gauss-Newton trial-model comparison
that continued to evaluate the exact Hessian, fixed-Killing-ratio profiles,
X3/M16-derived starts, and nearby random stage-9 starts. The random starts
belong to the same certified component; they are not independent algebraic
components or exhaustive coverage.

The final endpoint `runs/hp_guard.json` reached weighted residual
3.82891113868e-9, raw maximum 3.59570e-8, and stage-9 constraint residual
3.42e-79. Its diagnostics are G=-0.11753282, E=0.04132534956, and Killing
ratio K3=0.00210121277. The corresponding floors are |G|>=0.00530473,
E>=0.04132417547 and K3>=0.000941469. An additional strain floor of 1e-8
is inactive there (strain approximately 0.160195).

Multiple trials were rejected solely for the E guard. Earlier branches
contacted Killing-ratio guards. These are observed contacts with positive
artificial thresholds, not a proof that any sequence must approach E=0,
G=0, or symmetry. The final exact Hessian is indefinite and its Newton
correction infinity norm is about 0.12645, so the tiny absolute gradient
does not establish stationarity. No case (b) or global case (c) follows.

A positive minimum found with the Killing ratio fixed could be decreased
when that equality was released. It is a useful negative result about
that proposed route to case (b), not a minimum for the original problem.
See [audit_fixed.py](audit_fixed.py) and its saved audit.

Implementation checks include an 80-digit comparison of the full and
explicit reductions: value discrepancy <6e-80, gradient <2e-72, Hessian
<2e-67, and reconstructed residual <6e-80. Finite-difference checks passed
for the exact Hessian and optimized residual derivative. These support
implementation correctness; they are separate from interval existence
certification. The explicit reduction showed no material runtime gain.

The full ledger, including failed corrections, conditioning problems,
resource failures, deliberately interrupted runs and recovered checkpoints,
is [search_evidence.md](search_evidence.md). Such failures are not
mathematical obstructions. Method details are in [hessian.md](hessian.md),
[manifold.md](manifold.md) and [highprec.md](highprec.md).

## Reproduction, remaining question, and stopping reason

[reproduce.md](reproduce.md) gives commands through `swarm/sw run X12`.
All proof and numerical output is under `runs/`. The final independent
float64 endpoint summary is a cross-check, not a replacement for Arb.
The final artifact check passed for 53 strict JSON files, each below 2 MB,
with finite saved coefficients. Historical nonfinite diagnostic entries
were changed to null; coefficient data were unchanged.

The central unresolved question is whether any nonsymmetric stage-10 jet
exists on U elsewhere in the normalized stage-9 variety. The local boxes
do not cover that variety, the count of 28 conditions is insufficient for
nonexistence, and finite guard contacts do not decide a global infimum.
M18's stage-10 examples on G=0 lie outside U and do not answer this lane.
No stage-11 attempt or claim about analytic fields or nested tori follows
from X12's results.

After the search variants, audits and local certificates above, X12 has no
promising tractable next step that would decide the global trichotomy.
Continuing approximate descent alone would not resolve it. A decisive
advance would require a new structural consequence of the 28 conditions,
a certified cover of a meaningfully larger normalized region, or a
validated stage-10 zero on U. This is an honest unresolved endpoint, with
the local results preserved for independent review.
