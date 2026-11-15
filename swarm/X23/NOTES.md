# X23 working memory

Status: active, 2026-11-15. No candidate field or classification theorem yet.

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

No runs active. Build exact canonical seed, certify regular rank, write
complete proof including formal category and propagation limitations.
Update after every notable result and sync within ten minutes.
