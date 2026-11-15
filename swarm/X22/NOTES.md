# X22 working memory

Status: active; protocol and all mission proof references read. No candidate
and no new rigidity conclusion yet. Only X22 files may be written; Python
uses `swarm/sw run X22`; root alone syncs. No network or installs.

## Round 1

The accepted X19/X20 quadratic obstructions do not settle higher contact.
X19's curvature calculation quotients by the union of all mixed images,
which is too large for a continuation in a fixed log or P2 direction.
Next computation will retain the actual allowed correction space
`im J + H(e,TN) + H(t,ker J)` for a fixed exceptional mode e and its
missing symmetric tangent t. Test the next forcing against this space,
then against the added pure quadratic column. Exact Q arithmetic first.

Delegated independent analytic work (same X22 restrictions):
- pressure_families: missing pressure-family dimension / scalar high
  pressure compatibility, writes pressure_reduction.md.
- vacuum_profiles: log/P2 mode-preserving profile families and possible
  dilation reduction, writes vacuum_profile*.md.

All old lanes are read-only. X21 is independently auditing old proofs.

## Round 1 result: actual vacuum continuation space

Exact Q, log/pitch at L11: ranks J951, J+H(e,TN)970,
actual correction space J+H(e,TN)+H(t,kerJ)972, plus pure Q(e,e)973,
plus continuation curvature R974. This is NEW: the second incidence
curvature is independent even after adding the pure nonlinear column.
All saved X19 linear solves were reverified exactly. File
`constrained_curvature.py`, `runs/constrained_pitch_L11.{json,txt}`.
The computation finished in 12 seconds. P2 analogue now running.

Interpretation currently limited to a second-order incidence obstruction.
The geometry subagent is checking a second blow-up/division theorem;
do not infer full arbitrary-contact rigidity yet. The old union of all
three mixed images did absorb R, so it was too large for this test.

## Round 2 progress

- P2 L11 has the SAME exact-Q rank chain 951/970/972/973/974.
  Log/pitch L12 also confirms the next stage:1207/1228/1230/1231/1232.
- New analytic P2 first continuation along the angular ratio k exists;
  it requires log(rho). Full formulas and proof:
  `vacuum_profile_first_order.md`, exact symbolic reproducer
  `vacuum_profile_first_order.py`. This supplies the first-order pair
  needed for extending the incidence over the allowed tails.
- `geometry.md` develops a second projective division argument. A
  dual-number version of X19's tail proof supplies the persistent
  rank-drop subfamily. This appears to close log/P2 arbitrary-contact
  directions, pending independent geometry and all-column audits.
- Pressure translation L11, exact Q: J1173, mixed rank22, incidence
  dimension46. Projection of this kernel to the normalized Killing
  derivative has rank ONE, axial rotation only. Thus the missing
  dimension is axial screw, not another pressure-tail freedom.
  `pressure_incidence.py`, `runs/pressure_incidence_translation_L11.json`.
  The pressure subagent is examining generalized (non-invariant) mode
  corrections; invariant screw continuation is too restrictive.

All runs above ended. Current run: independent two-prime audits of all
vacuum Jacobian/Hessian columns and saved maximal minors, starting log L11.

## Round 3: vacuum result proved; pressure correction opened a route

Both vacuum stage11 audits passed over Q and every column agrees with
independent convolution assembly at32009/40009. Theorem1 in `theorem.md`
and `geometry.md` now prove second-division exclusion for log AND P2.
`formal_dilation.md` upgrades the parameter-family corollary to wholly
formal spatial coefficients using R((tau)); unrelated nearby germs and
a fixed finite-stage neighborhood are still not asserted.

Pressure translation modular stages12-14 retain the axial screw tangent
at both primes: mixed ranks25/28/31, incidence dimensions48/50/52.
`pressure_incidence_modular.md` records the bounded evidence.
Pressure rotation stage14 low incidence projects to8 dimensions through
levels2-10 (six known family directions plus two new low drift directions);
the low D-profile projection has rank1. This is exact-mod evidence only,
`runs/pressure_rotation_low_L14.json`.

IMPORTANT correction during independent pressure audit: a draft
`pressure_reduction.md` Lemma2 claiming invariant screw exclusion had an
incorrect z derivative. It is being replaced; do not use the draft.
Corrected formulas instead give an invariant FIRST screw mode continuation.
No false pressure lemma was promoted in theorem.md or the bulletin.
The pressure agents now pursue its persistence and actual second curvature.

Root derived an analytic symmetric screw background through h²:
K=e_z+h rotation, psi=s-h z T(s)+h²(f2+z² T²s/2),
Delta f2=-T²s+2(x s_x+y s_y)+(x²+y²)(1+s),
I=1+psi, P=(1+2h)(1-I²)/2, C=-1-2h+2p,D=1.
Delegated modular curvature code will retain the MHS THIRD derivative
via direct [h² epsilon] coefficient extraction, not use the vacuum formula.

## Round 4: pressure translation closure in progress

The corrected first screw pair is UNIVERSAL for any invariant strain mode
at any translation symmetric MHS background, with arbitrary flux/current
profiles. Written proof (including finite residual/lift/tail order bounds):
`pressure_reduction.md`, Section5. Independent symbolic audit passes.
It supplies the persistent incidence tangent across X20's entire
45-dimensional D11, including its extra finite pressure coefficient.

Modular full third-derivative curvature atL11 gives the new rank chain
1173/1195/1196/1197 at both32003/32009. The actual symmetric screw curve
passes EVERY equation through h², and the mixed mode equation throughh.
`pressure_screw_curvature.py`, `runs/pressure_screw_curvature_L11.*`.
Exact-Q promotion is currently running under the wrapper; do not end
while it runs. Geometry is being written in `pressure_geometry.md`.

Rotational low drift follow-up (modular L14): pitch and D0 projections
each have rank1, their JOINT rank is1. Thus one low drift couples screw
pitch to parallel-current change; another has neither. A homogeneous
quadratic-surface family is being examined for that remaining low drift.
The older fixed-hyperboloid variable-stream ansatz was already excluded
by X20 and will not be repeated.

## Round 5: translation pressure case settled

Exact-Q pressure curvature and FULL independent audits passed137s;
process ended. Rank chain1173/1195/1196/1197. The universal first screw
pair plus finite-error lift and dual-number tails make rank23 persist
over D45. Second division then proves Z11=N11 near the Gaussian mu1
pressure seed, including actual/formal germs and arbitrary contact.
Full proof `pressure_geometry.md`, consolidated `theorem.md` Theorem3.

No root computation remains active. The final independent pressure
geometry audit is being written. Rotational homogeneous quadratic-surface
mode follow-up has produced a restricted exclusion, not a new family;
the remaining general rotation higher-contact step is still open.

## Known limits to preserve

Finite jets are not fields. A finite modular rank gives a rational LOWER
bound, not an upper bound without an independent argument. A second-order
mode obstruction is not arbitrary-contact rigidity. Any new claimed
lemma will include its full hypotheses and proof in theorem.md.
