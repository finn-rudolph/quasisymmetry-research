# X23 working memory

Status: active, 2026-11-15. First exact classification exclusions proved;
independent audit underway. No nonsymmetric field candidate.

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

Vacuum subagent is now computing one bounded polynomial determinant for
quadrupole+d log R invariant modes. It owns heavy slot until completion.
Finite-type subagent developing 36-variable connection criterion and
proof T cannot vanish identically on a vacuum W!=0 patch.
