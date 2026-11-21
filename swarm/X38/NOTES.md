Last updated 2026-11-21 10:12 by X38 (Codex)

# X38 working notes — resumed toward D1

## RESUME HERE

Status: closure is costed and feasible as a gated campaign. No computation is
running. Finish final code controls/audit, sync cluster/README.md, register
`swarm/sw ask X38 plane_closure`, rewrite result.md, sync and stop as requested.
The old result.md still awaits that final update. No X38 plane decision yet.

Latest results (all CLAIM/unrefereed; details in cluster/README.md): complete
M57 analogue passes at BOTH certificate primes, including split-resultant/merge
commands. Target-size geometric evaluation predicts2.24h/resultant, about9h for
four. Dense fibre gcds at extension degrees8,32,128,256 pass; degree256 takes6.78s
and174MiB (runs/fibre_bench.txt), with actual common-factor OPEN control preserved.
Retained line v104 takes34.68 CPU-s: use about82h recovery, not the old52h.
Reserve120 core-hours total. Global validation is now a deterministic identity
test, with complete proof in closure_theory.md and planted/fault controls.

Implemented: campaign.py prepare/block/reduce, closure.py geometric blocks,
checkpointed split resultants, same-core/plane manifest gates, exact extension
fibres and coprime mixtures. cluster/plane_campaign.sh gives all phases. Remaining
controls now pass: both mixture branches and mismatched-core rejection in
runs/closure_gate_controls.txt. Final record audit and request registration
remain. No hidden long run is active.

Immediate plan: finish larger-block/full-size interpolation benchmarks, implement
the deterministic streamed certificate gate and register the full campaign.
The actual-dimension closure/streaming budget run completed
(runs/closure_actual_budget.txt). Full-size interpolation completed:
2.5M nodes in76.57s/2,086,732KiB; chunk2048 full total-degree1600 pair predicts
4.65 CPU-hours (runs/closure_scaling_large.txt). The more relevant 1100x1400
rectangle and chunk8192 are measured in the latest log.
Bounded-memory geometric-convolution evaluation is validated against independent
dense evaluation at degrees64,128,256,512,1024,1600. At1600/chunk256 it predicts
9.22 CPU-hours per full resultant, including evaluation+scalar resultants but not
interpolation. Larger blocks should reduce overhead; measure before cost conclusion.
The COMPLETE real M57 analogue (degrees161/223/217) reproduces resultant degrees
31535/30725 and gcd g^2389 in29.78s/75MiB (runs/closure_M57.txt); this is a CLAIM
matching M57's other implementation, not an X38 plane decision. Investigate
deterministic streamed global certificate verification: interpolate full numerator
vectors in g at L training lines, accumulate their interpolated values at a extra
lines, where a bounds the g-degree of every original coefficient-matrix entry.
Agreement at all L+a lines proves the polynomial identity by a residual degree
bound, without storing all bivariate numerators. Read-only collaborators are
checking this argument and the closure implementation. No conclusion yet.

campaign.py now implements prepare/block/reduce, with numerator archives and
deterministic full vector comparisons; closure_theory.md contains the proofs.
Code review found no mathematical gap after hardening plan degree/hash checks.
First real prepare completed:844 columns, (deg_g,deg_s)=(1398,1093), exact
entry g-degree bound20, so1399 training+20 validation=1419 lines suffice.
Current conservative N2700 sample cost37.44s/1.80GiB in the prepare process,
which retains an unnecessary core copy; old isolated N2300 sample was22s.
Do not silently reuse the old52-hour estimate for the new full campaign.
Keep result.md unchanged until the final write; no request registered yet.

Record audit complete: 136 source/evidence files are tracked and below 2 MB,
with no missing files (runs/record_check.txt). Final sync includes that audit log.
All mathematical claims remain unrefereed; no plane or all-parameter statement was decided.

## Main measurements

Comparison line: (h,g,s)=(3,-7+2t,2+11t). All Python used swarm/sw run X38,
cores 8–11, default 3 GB; one heavy process at a time. No network or packages.

| Formulation | Support columns | Square size | Denominator degree |
|---|---:|---:|---:|
| Prior CORE10 dp | 6585 | 4577 | reported 3805 / 3751; projection caveat below |
| CORE10 wp(2,4,1,3,2,1) | 2888 | 2274 | 3376 at first prime; full identity passes |
| Stage11 dp | 3042 | not pursued | not measured |
| Stage11 wp(2,1,3,2,4,1) | 1462 | 1083 | 1823 at first prime; full identity passes |
| Stage11 wp(2,1,3,2,5,1), degasc | 1206 | 1000 | 1583 at both primes |
| Same, degasc_rev | 1206 | 1000 | 1591 at both primes |
| Same, degasc_r7 | 1206 | 1000 | 1589 at first prime |
| Target-pruned first section | 844 | 844 | 1093 on g=101,102 vertical lines |

Primes: 2147483647 and 2147483629. Each modular core was generated at its own
prime; never interpret one prime's residues at another. All four principal
stage11 line identities pass on every coefficient row; third order also passes.
Files: runs/l11_best*_verify.txt, l11_p2*_verify.txt, l11_third_verify.txt,
l10_wp_verify.txt. The first weighted stage11 identity has 943 active rows;
the best support has 902 active rows. Zero-cofactor columns account for the rest.

Thirteen point-lift weights were tested; smallest support 1206, largest 4973.
Generator reversal and degree sorting did not lower support count. Singleton
row peeling removed no columns. Degree comparisons were completed only for the
selected formulations, not every weight.

## Plane calibration and limitation

Reuse the SAME pivots when specializing lines (probe.py rebind). Coordinate
degrees are deg_g=1398 and deg_s=1093; full polynomial identities on both
coordinate lines now pass (runs/l11_g_verify.txt and l11_s_verify.txt).

Target pruning removes 156 zero columns: two fresh off-diagonal g-line point
solves check all rows, then exact polynomial identities pass on g=101 and 102.
The restartable sampler needs about 22–23 seconds end to end and 1.25 GiB peak
RSS per vertical line, N2300. Evidence: runs/sample_v101.txt, sample_v102.txt,
sample_v102_restart.txt, and runs/calibration/.

About 1409 lines/order/prime implies 8.6–9 core-hours for one curve, roughly
52–55 core-hours for three orders at two primes if remaining coordinate degrees
are similar. Reserve 70–80 CPU-hours for recovery with calibration/repeats;
closure is NOT included and remains uncalibrated. The original M57 resultant
backend would allocate several arrays of tens of GB at this degree.

The prior D3 curve-only draft is superseded by the full gated plane_closure
request in cluster/README.md. Closure is now calibrated; no plane is decided
until all global identities and both-prime closure gates pass. This does not
declare I4 dead.

## Shared factors and exact reasoning

Two-order gcd degree 17 at BOTH primes: on the comparison line it is
s^9 g^5 (g-6)^2 (g+12), up to scalar. Third order keeps gcd17 at first prime.
No inference about the entire bivariate common-curve locus is made.

At (h,s)=(3,17), full-support ranks agree at both primes:
- g=6: A rank 987, augmented rank 988; this fibre cannot be certified by this
  learned support, regardless of pivots.
- g=-12: both ranks 998, below sampled generic rank1000; fibre consistency does
  not remove a local support obstruction at a rank drop.
Files: runs/special_P_G_rank.txt. Both ENTIRE special lines are [1] with CORE10
at the certificate primes in 5.2–5.6 seconds (runs/wline_P_G.txt, two primes,
one writer). Hence a support obstruction is distinct from an actual jet.

theorem.md has complete, unrefereed proofs:
1. C2's projection forgetting N3 becomes degree two at g=-4h, generically
   birational away from it, under hg(g+16h)!=0 and char !=2,3.
2. C4 meets C1 in the weighted projective boundary at g=2h, s!=0.
3. Guarded monomial jet/row rescaling with fixed support/pivots leaves all
   non-guard denominator valuations unchanged.
4. The denominator ideal is the annihilator of the constant class in the matrix
   cokernel; a fibre rank test needs care at rank drops.
5. A fixed affine line can miss a curve. The brief's finiteness inference, and
   inference of all shared curves from one line gcd, are not established.

Boundary coincidences do not prove causation of the certificate poles.
M46 already excluded generatorwise diagonal scaling symmetry; s0=1 still retains
k0=1/s0. I1 is being developed by M63; the known expensive stage9 norm route was
not repeated. A rectangular-module approach remains open, not measured here.

## Tools, controls, and reproducibility

Principal replay: bash swarm/X38/reproduce.sh. Scripts: probe.py (support/order/
series/verification/rank/pruning), plane_samples.py (restartable line sampling
and provisional curve interpolation), validate_tools.py, audit_record.py.
Large regenerated objects live in work/ and are ignored. Small evidence is in runs/.

Corrections found:
- prior/padedeg.py re-seeds for every weight: two seeds only rescale one sum.
  Its scalar degree observations are not two independent projections. New code
  uses real independent weight vectors and checks every numerator tail.
- Full-line verification is stronger: multiply all cofactors by all original
  rows and check the untruncated polynomial residual. Reviewer hardening also
  rejects zero D and mismatched characteristic or series dimension.
- Controls pass: opposite poles with zero sum; planted curve including vertical
  factors with ten spare lines and another horizontal restriction; +1 numerator
  fault rejected (64 bad rows); zero denominator rejected.
- Initial stage11 JSON serialization needed explicit int conversion of flint
  exponents. This was corrected before any mathematical measurement.
- v101 and v102 calibration manifests span a metadata-format improvement; do not
  assemble that mixed demonstration folder. The draft campaign uses a fresh folder.

Interpolation output alone is still a CLAIM: exact identities on finitely many
vertical lines do not prove a global identity without adequate degree bounds
or reconstructed cofactors. Full plane closure, h=0, all parameters and Q are open.
