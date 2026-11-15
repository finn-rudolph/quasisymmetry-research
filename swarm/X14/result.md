# X14: validated planar S5 K17; a singular K25 locus is necessary for K30

Completed 2026-11-15. All searches and audits have ended.

## Decision and exact scope

The general planar S5 decision near K30 remains **unresolved**. This lane
advances the validated finite-jet existence frontier from X1's K15 to K17
and proves a global obstruction to extending the **regular K25 solution
stratum**: every K26 zero, and hence every K30 zero, must project to a
singular K25 zero. The remaining singular locus has not been excluded or
shown to contain a real prolongable point.

Here S5 means the eliminated map through radial order5 with all retained
Phi2,...,Phi6 equations, on the generic reflection-planar branch with
sigma0=1, sigma1*kappa0*j1!=0 and P1!=0. The quasisymmetry definition is
weak (W), as in L2/X1; no flux-function C or Boozer equivalence is imposed.
K is input Taylor degree along the axis, not the retained degree of every
residual. **Finite jets are not fields**: none of the results constructs an
infinite series, an analytic equilibrium, a periodic closed axis or tori.

## Validated existence (computer-assisted CLAIM)

| S5 input degree | Planar / general equations | Independent general residual | Box radius | Contraction bound | Self-map bound | Entire-box rank-two H0 |
|---|---:|---:|---:|---:|---:|---:|
| K16 | 40 / 107 | <2.982e-85 at 260 digits | 1e-45 | <7.714e-21 | <7.714e-66 | -82.0614792, nonzero |
| K17 | 46 / 122 | <1.121e-98 at 300 digits | 1e-55 | <2.799e-31 | <2.799e-86 | -89.7458560, nonzero |

Every nonidentity planar row is certified. The written reflection lemma
embeds these zeros in the general equations. Phi6 is retained through
degrees 4 and 5 respectively. Physical units are bounded away from zero
over the entire boxes; the K17 lower magnitudes are approximately
sigma1=1, kappa0=1.11588, j1=0.53324 and |P1|=24.61176. P1 is negative
at K17 and positive at K16. X1's finite-jet Killing exclusion and
nonzero-parallel-current argument apply under these unit hypotheses.
The rank-two interval radii are below 7.72e-40 and 7.80e-50 respectively.

Evidence and reproduction:

- [Contraction implication](certificates.md), referencing X1's accepted
  contraction/embedding proofs; [commands](REPRODUCE.md).
- Centers: [K16](runs/decimal_N5_K16_pl1_s103.json),
  [K17](runs/decimal_N5_K17_pl1_s2017.json).
- Certificates: [K16](runs/certificate_control_N5_K16.json),
  [K17](runs/certificate_control_N5_K17.json).
- Independent checks: [K16](runs/verify_K16.txt),
  [K17 in the continuation index](runs/chain_scaled_index.json).
- Entire-box invariants: [K16](runs/rank_two_K16.txt),
  [K17](runs/rank_two_K17.txt), [directed unit bounds](runs/certificate_unit_bounds.json).

A new K15 numerical zero was an intermediate stage, independently checked
in all 92 general rows to 3.42e-108. It is superseded by the two larger
completed certificates. The two certified centers are different local
data; no common periodic axis is asserted.

## Exact results with written proofs (LEMMA)

1. **All regular K25 zeros fail K26 extension.**
   [prolongation_singularity.md](prolongation_singularity.md) proves that
   a K+1 zero projects to `rank DF_K <= 4K-7`. A normalized shift along
   the axis supplies an additional kernel vector with
   `v_j1=sigma1*j1!=0`; the six earlier symmetry directions all fix j1.
   At K25 the rank is at most 93 for 94 rows. The exact coefficient identity
   was checked for every row at K14/16/25/30 over both primes:
   [check_axis_shift.txt](runs/check_axis_shift.txt).
   "Singular" means a rank drop of this finite compatibility Jacobian;
   the magnetic axis and physical units can remain nonzero.
2. **The ordinary full-row contraction template cannot reach K26.**
   [solution_rank_bound.md](solution_rank_bound.md) proves
   `rank DF_K <= 4K-6` at every zero in the stated unit domain, whereas
   there are `6K-56` rows. It uses eighteen identically inactive columns
   and six independent zero-set directions. Thus the unmodified X1
   square-subsystem certificate cannot certify all rows for K>=26.
   This is a limitation of that certificate, not nonexistence. Any high-K
   validation must incorporate exact compatibility identities or other
   validated algebraic methods.
3. **Two additional normalizations.**
   [radial_gauge.md](radial_gauge.md) proves the local radial gauge j3=0
   via `r_old=r+a*r^3`. [scale_normalization.md](scale_normalization.md)
   proves that a physical similarity normalizes sigma1 to +/-1 without
   changing local finite-jet existence. Together with X1's four time
   gauges these supply the six directions above. Exact map and equation
   covariance tests pass at K16/K30 over both primes. These are local
   statements, not normalizations of a fixed global 2pi period.
4. **A restricted axis family is excluded with all lower freedom.**
   [circular_profile_obstruction.md](circular_profile_obstruction.md)
   proves that `sigma=1/(1+s), kappa=k real nonzero, j1!=0` on an open
   interval cannot satisfy Phi3 and Phi4 with P1!=0, allowing arbitrary
   smooth g2 and all order-two/three constants. Phi3 is a solvable linear
   ODE; its homogeneous solutions cannot change the nonzero leading
   Phi4 term. This theorem requires that exact axis profile on an
   interval; it does not exclude arbitrary axes or all finite K30 jets.
   Exact operator, leading-term and independent Taylor checks passed.
   The attempted full arctangent Phi4 expansion timed out at 600s; it is
   explicitly not used as evidence for a completed symbolic calculation.

## Precise remaining algebraic problem

[reduced_chart.md](reduced_chart.md) gives an exact conditional elimination
of every fourth-order variable. On a nonzero 25-by-25 pivot chart at K30,
S5 reduces to 99 rational compatibility expressions in 89 normalized lower
variables. The two-prime witness test verifies the same formulas and
all residuals exactly at normalized integer data
([artifact](runs/reduced_chart_normalized.json)); it does not find a zero.
Rank-drop pivot charts remain part of the problem.

If the normalized S4 Jacobian is regular, the implicit function theorem
reduces this locally to 36 analytic Phi6 conditions on 26 S4 parameters.
That K30 chart has not been explicitly constructed. More importantly,
any K30 solution must lie over the singular K25 locus proved above.
The missing step is analysis of that locus and its higher compatibility,
including possible S4 rank drops. Generic regular K25 roots, raw
least-squares descent, and dropping Jacobian-dependent rows do not answer it.

## Numerical outcomes and limits

The first fresh K16 search ended 45 iterations at raw 9.98e8. A different
path, combining the new radial gauge with X1's certified negative-P1 K14
seed, found K15 and then K16. K17 first hit an improving iteration cap;
resumption with the proved similarity normalization found its zero in
six additional corrections. These changes were made together with the
numerical path; no controlled experiment attributes convergence to a
single gauge choice.

K18 ordinary continuation ended 32 iterations at raw 4.64e12. A numerically
tested nonlinear correction of the lower S4 equations reduced this to raw 5.95e9
in 16 further outer steps, without a zero. A separate affine-order4 fit
and separable-step test ended 24 iterations at raw 5.64631e9 after 938s;
its last accepted step was 1/1024. All methods accept on the actual
full S5 residual, and independently verify a prospective zero before
advancing. Different runs can have different fixed row weights; their
weighted merit values are not compared as a universal floor. No
stationary positive minimum, universal degeneration or nonexistence
was certified from these numerical searches.

Logs/checkpoints: [ordinary chain](runs/chain_scaled_index.json),
[S4 correction](runs/chain_s4_index.json),
[affine test](runs/chain_affine_index.json). The S4 correction's separate
actual-tower test passed ([record](runs/check_s4_correction.json)); that
is a method validation, not an S5 existence theorem.
An independent 300-digit evaluation of all 137 general rows confirms
the three failed K18 endpoints and their residual magnitudes
([endpoint audit](runs/audit_endpoints.txt)).

## Open and handoff

Open: planar S5 at K>=30 on the necessary singular K25 locus; nonplanar
S4/S5 strata; all higher radial compatibility; convergence; a single
periodic closed axis; compact nested tori and the original equilibrium
search. No FOUND and no universal no-go is claimed.

This closes the mission's "precise statement of what stops it" alternative,
not its unrestricted existence decision. No tractable elimination of the
99-condition lower-data system on the necessary singular locus was found.
Longer K18 searches remain possible, including resuming the improving S4
correction, but no theorem identifies their branch as prolongable through
that locus. Their iteration caps are computational choices, not exclusions.
The concrete next task is to impose the singular-K25 condition in the
reduced compatibility system and analyze its real, unit-preserving
prolongations. Nonplanar work was not started because the planar decision
remains open.

All searches, certificates and checks ended and were polled to completion.
The [artifact audit](runs/audit_artifacts.txt) checks JSON integrity, file
sizes, certificate/source consistency, contraction inequalities and local
Markdown links. Work and outputs stayed inside X14; no packages, network,
direct git operations or edits to other lanes were used.
