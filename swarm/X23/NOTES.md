# X23 working memory

Status: FINISHED, 2026-11-15. Exact partial classification completed;
result.md and theorem.md are the handoff. No nonsymmetric field candidate.
All runs ended normally; all agents completed; no active process.

## Scope and protocol

Classify symmetric data on U admitting non-Killing members of
V(B)={v: div v=0, (sym grad v)B=0}, axisymmetric vacuum and pressure
first. All writes in X23; all Python through `swarm/sw run X23`;
only parent syncs. No network, installs, or direct git operations.
X22 owns nonlinear closure at known exceptional backgrounds.

## Read and accepted inputs

Read README, SEARCH_INSTRUCTIONS, MISSION in order; referee X15-X21,
X17 finite type and rotation reductions, X19 angular classification,
X20 normalized strain/lifting theorem and full-spectrum moving-center
argument, X15 linear modes. Prior exact ranks are accepted inputs but
new exclusions will have independently assembled certificates.

Finite type9 for vacuum requires W!=0 AND nonzero transverse tracefree
Hess chi. It does not by itself give a uniform pointwise finite jet
criterion for existence. Finite jets are not solution germs.

## Parallel tasks (all inside X23)

- finite_type: differential-algebraic criterion via a prolonged connection;
  careful distinction between neighborhood identities and pointwise ranks.
- vacuum_profiles: analytic invariant-mode classification of quadrupole
  profiles; extend to logarithmic or other shapes if productive.
- pressure_classification: extend X20's already-classified dilation mode
  to v_R=aR+b/R, v_z=-2az with arbitrary toroidal twist.
- parent: full V exclusion for chi=C phi+a(z^2-R^2/2)+b z, aC!=0.
  Translation removes b; similarities and constant scaling reduce all
  profiles to one canonical field. One exact regular-rank certificate,
  propagated as an analytic minor, should exclude local strain modes
  throughout the connected spatial domain. This is a plan, not a result.

## Runs / next steps

Parent run ended normally: `multipole_certificate.py`, 16 cases, all
stage9 rank553 over Q (nonzero minors at primes40009,40031 plus X15 upper
bound); independent assemblies agree and exact U guards pass.
`multipole_theorem.md`: one-center regular rank propagates a cleared
analytic strain identity, including formal germs at centers where the
minor vanishes. Similarity then excludes full unrestricted V extras in
interior zonal degrees2–5 and exterior degrees0–3, for all nonzero a,C in
C phi+a H, all U centers. Quadrupole permits arbitrary linear z term.

Pressure subagent proved separated-meridional modes v_R=A(R),v_z=Z(z)
force only the known hyperboloids on U; b/R term excluded by real
Frobenius obstruction. Files pressure_classification.md and
pressure_affine_check.py; symbolic run passed. Parent audit pending.

`multipole_audit.md` independently accepts the full-mode propagation proof.
It can even extend to non-U centers of these fixed profiles; the main
theorem deliberately retains mission-relevant U scope.

`pressure_classification.md` audited independently in
`finite_pressure_audit.md`: complete separated-meridional pressure
classification; new b/R term impossible over the reals. Symbolic checks
pass, with exact everywhere-on-patch G,W guards.

`vacuum_profiles.md`: ALL additively separable harmonic axisymmetric
profiles have only axial Killing rotation-invariant V modes on U.
Normalized profile phi+z²-R²/2+d logR, arbitrary real d. Exact81-minor
polynomials at3 spatial centers have gcd1 overQ, covering all d.
These are invariant modes only; non-invariant/generalized modes not yet
excluded for d!=0. All its runs finished; independent symbolic checker
passes. Output JSONs saved.

`finite_criterion.md`: vacuum W,T!=0 -> rank36 analytic connection with
constraints; covariant row closure stabilizes by30 because6 Killing
solutions remain. Exception iff all30-minors vanish IDENTICALLY as
functions (differential order<=43 in B). No universal pointwise jet bound
claimed. T cannot vanish on an open W!=0 patch; analytic/formal dimV<=36
even at shear-zero centers. General pressure finite type remains open.

`vacuum_finite_audit.md` independently accepts all finite-criterion proofs
under their precise scope. No general pressure finite type imported.

Full separable extension SUCCEEDED, all runs ended: two stage9 553-minor
polynomials at(1,1),(2,1) have exact gcdQ=(d²+1)², hence no real common
zero. First determinant degree277 mod40009 is preserved: exactQ ranks
of N=(A0^-1 A1) powers1..8 are316,297,287,281,279,278,277,277.
Modular gcd degree4 bounds rational gcd degree4. Both minors have exact
rank551 overQ(i), so both contain(d²+1)²; this identifies gcd exactly.
For each real d, a minor is nonzero at one spatial center; nearby U
centers exist densely, and the propagation lemma proves ALL modes
analytic/formal are Killing. Non-invariant/generalized modes covered.

Audit checks PASS: exact d0,d1,d2 seed residuals zero; independent dense
Jacobian matches at d=0,1,7,13403 at both centers; withheld determinant
evaluations match. Exact rankQ A1=316 at both centers independently
justifies interpolation lengths320/321, without relying on SciPy's
assignment calculation for a proof bound. All files<2MB.

Final full-separable proof and independent audit completed and accepted:
`full_separable_theorem.md`, `full_separable_audit.md`. theorem.md and
result.md consolidate all statements and distinguish complete restricted
classifications from the remaining general problem. NO run active.

## End state / open limits

Every real separable axisymmetric harmonic profile is nonexceptional
for unrestricted analytic/formal V modes;8 homogeneous classes excluded;
separated-meridional MHS modes force only known hyperboloids; vacuum
finite differential criterion and no-open-umbilic theorem proved.
General nonseparable axisymmetric profiles, full pressure finite type,
codimension/finite-union classification, and general helical data remain
open. No claim that the known exceptional families are exhaustive.
No numerical field candidate, no finite-jet-to-field existence inference.
