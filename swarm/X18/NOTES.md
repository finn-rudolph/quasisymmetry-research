# X18 memory

Status: FINISHED. Mission outcome (a): exact local MHS rigidity near
rank-certified symmetric points on U. Final summary `result.md`, main
proof `theorem.md`. All computations and delegated tasks have ended.

Read in order README, SEARCH_INSTRUCTIONS, MISSION; then X15 result/theorem,
geometry/rank sources, M19 result/theorem/cart machinery, X7/X10/X5 results,
and the relevant referee sections. All writes stay in X18; root alone syncs.
Python runs only through `swarm/sw run X18`, no network/packages.

## Structural issue being resolved

The mission's phrase "symmetric = u Killing" needs a normalization caveat
for the full M19 one-system. A symmetric equilibrium with Killing generator K,
B cross K = grad psi and p=P(psi) has u=P'(psi)K, C=P'I,
D=I_psi (I=K.B). Thus nonconstant P' gives nonzero strain without magnetic
asymmetry, even on U. X7/X10 use *strong* QS for the literal-Killing claim.
The rank-family argument must include these ordinary symmetric profiles,
or explicitly restrict to strong QS. This is an analytical finding under
independent derivation; the complete proof is being written.

M19's stream-transfer formula is proved, but its FULL transfer rank at
zero strain is only a sampled CLAIM, unlike the vacuum theorem. We will not
silently promote it to a general lemma.

## Work split

- root: independent exact linearization of M19 Cartesian equations, modular
  minors at rational pressure seeds, theorem and final audit.
- symmetry subagent: symmetric-family parametrization/dimension, including
  pressure reparametrization.
- tails subagent: exact finite-tail family and constant-rank prerequisites.
- seeds subagent: rational axisymmetric and helical MHS seeds on U.

An initial axisymmetric rational seed is available with C=1,D=0 and
u=(-y,x,0), B=(x-y/R^2,y+x/R^2,R^2/2-2z),
p=-R^4/8+z R^2, centered at (1,0,0), with constant pressure shifted away.
Correction: choose C=2 rather than C=1 at this center. C=1 has G=0;
C=2 has G=-6 and grad F cross grad G=(0,-20,0), hence lies on U.

## Round 1 exact ranks (first notable result)

`linearize.py` implements analytic exact modular derivatives, with an
independent dual-number directional derivative and exact high-level
finite-difference controls. `certify_ranks.py` saves explicit nonzero
minor row/column indices, determinant residues, and matrix hashes.
The initial rotation run ended successfully (no process remains).
`runs/initial_ranks.txt`, `runs/rank_certificates.json`, prime 32003:

| stage | columns | rank | nullity | two-level fiber dimension |
|---|---:|---:|---:|---:|
|7|384|329|55|23|
|8|539|484|55|24|
|9|731|673|58|25|
|10|964|901|63|26|
|11|1242|1174|68|27|

The provisional geometry predicts Sym_m dimension4m+5 and exact tail
family dimension5L+13 (full symmetric transfer rank L-3, including
flux-scaled Killing witnesses). The observed ranks match at L9-11.
Until the geometry proof is audited these are exact modular CLAIMs /
characteristic-zero lower bounds, not yet full-Q equality claims.
At the seed L7/8 fail this criterion. No branch follows from that failure.

The seed module also supplies exact screw germs with rational Taylor
coefficients. Their equations and U guards passed independent checks.
Next: two-prime ranks at rotation and two screws; full written geometry
and transfer proof audit; derive the local IFT theorem and scope.

## Round 2: theorem established; final audits in progress

`theorem.md` now states and proves local magnetic rigidity near regular
symmetric pressure equilibria on U, with dp0*C0*G0!=0. The criterion is
rank J_L=n_L-(5L+13). Geometry: `symmetric_geometry.md` proves Sym_m
dimension4m+5 and analytic extension sections; `tail_geometry.md` proves
full transfer rankL-3 at all flux-scaled Killing data, exact N_L dimension
5L+13 and the IFT step; `germ_rigidity.md` proves the smooth/formal upgrade
using K=u/a(p), a'/a=(C'-D)/C. Root and two proof agents independently
audited the transfer coefficients and symmetric-family dimension.

Two-prime certificates at FOUR seeds (rotation, two screws, flux-scaled
translation) agree: exact Q ranks673/901/1174 at L9/10/11, using the
geometric upper bound plus nonzero rational minors. The flux-scaled seed
has S_u!=0 on U and refutes the unqualified normalization in the brief.
All full-rank computations ended successfully. Files
`runs/rank_certificates.{json,txt}` and
`runs/scaled_rank_certificates.{json,txt}` retain every minor index and
determinant. Exact independent directional-derivative and high-level
finite-difference checks passed at every matrix.

The universal syzygy count proves L6-8 cannot satisfy the criterion;
stage9 is first possible and is attained. At the certified seeds the
stage10/11 genuine-condition derivative ranks are12/13. The five normal
kernel directions are top tails; symmetric older directions contribute
five, unlike M19's generic seven.

Remaining: supplemental exact audit of the written transfer formula,
final independent theorem review, artifact audit and result.md. No
open all-symmetric-point claim: exceptional all-minor loci, C0=0 and
pressure-critical strata, far-from-symmetry germs and global tori remain
unresolved. Outcome (a) of mission is achieved once final audits finish.

## Final audit and stopping point

All final audits passed. `check_transfer.py` compared the written formula
against every kernel column for16 exact modular cases (L6-9, lambda0/1,
two primes), with independent affine finite differences. `audit.py`
replayed42 saved minors and all guards/hashes, and independently checked
ALL731 Jacobian columns at each of rotation/scaled stage9 (1462 columns).
The initial audit launcher hit a harmless module-name import collision
with M16/seeds.py; importing local seeds first fixed it before the final
successful replay. No mathematical discrepancy occurred.

`proof_audit.md` records a separate clean review of family dimension,
transfer algebra, IFT, earliest-stage syzygy bound, formal/smooth germ
upgrade and exceptional-set scope. All outputs are below2MB; all jobs
exited. Root reviewed the same central proofs independently.

`result.md` records each evidence level and all open limitations. Lane is
finished because the requested open regular-symmetry theorem, exact seeds,
first-stage decision and later-stage certificates are complete. Do not
resume generic scans or exceptional-locus work as if part of a missing
certificate; that is a separate future problem. Final sync follows.

Next: implement exact Jacobian and certify seed ranks, then match the
kernel dimensions against the actual symmetric-plus-tail family. Finite
jets will not be called fields, and no outcome is yet established.
