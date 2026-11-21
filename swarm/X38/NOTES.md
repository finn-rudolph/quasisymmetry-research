Last updated 2026-11-21 15:50 by X38 (Codex)

# X38 working notes — closure costed, campaign registered

## RESUME HERE

Status: explicitly resumed15:29 after the cluster campaign completed. All six
global identities pass. Four resultants completed; both merges stopped only at
the residual-degree gate: gcd degree120458, residual2318>2000. Input curves and
resultants are now in work/cluster_copy/P, with hashes matching the merge logs.
No new plane decision yet. P1 factor stage completed44.4s,584MiB: removed g^118026,
(g-6)^113,(g+12), leaving squarefree degree2318 with factor degrees1,1,3,7,657,1649.
The first linear root is g=-48 and all three stripped constant rows vanish there;
no residual factor divides any leading coefficient. Thus residuals are NOT leading
degree-drop artefacts. Files: runs/residual_factor_2147483647.txt and exact factor
coefficients runs/residual_2147483647.factors.txt. P2 also completed43.9s/584MiB,
same removed multiplicities and squarefree residual degree2318, but18 irreducible
factors (largest830); splitting differs as expected. No residual factor divides
ANY leading coefficient at either prime. Exact full factors are recorded.
Next active calibration (3GB/600s): `swarm/sw run X38
swarm/X38/residual_analysis.py fibres 2147483647 --ids 1 5`, to
runs/residual_fibre_calibration.txt: one linear factor and the largest degree1649
extension factor. Measure before full local completion. No new cluster request.

Calibration found a GENUINE common certificate point at P1, id1:
g=1266654004,s=748658343. Both pair gcds and triple gcd are degree1, no leading
degree drop, s!=0. This is an exception of this three-certificate cover, NOT a
jet solution. Independent Python-integer checker is prepared (not run yet).
Largest-degree1649 fibre completed245.77s/571MiB: pair gcds and triple gcd all
linear, no degree drops, s!=0. It represents1649 conjugate genuine certificate
points, not jet solutions. Full remaining checks fit locally (largest remaining
657 at P1,830 at P2); use900s cap per prime,3GB. Before them compute cheap pair
curve gcds to understand why the cover leaves these points. No new request needed.
The first attempt had only a logging keyword
collision (preserved in residual_fibre_logging_error.txt), fixed before saved output.

Major structural result, BOTH primes: gcd(A,C)=F=gs-(g-24)(g+42)/48; AB and BC
are coprime. Exact rational substitution s=N(g)/g gives A=C=0 and
g^1087 B(g,N/g)=unit*g^332*(g-6)*Qoff(g), where Qoff=Qres/(g+48), deg2317.
Qoff is coprime to g*N. The squarefree resultant gcd and no leading drops bound
every triple fibre degree by1, so this EXHIBITS AND COMPLETELY CHECKS all2317
nonzero-s common points; the remaining fibre is (-48,0). See residual_theory.md
for the complete unrefereed proof; conic_check_P.txt and conic_fibres_P.txt for
exact computations/coefficients. Native1649-degree check agrees. Fast check5.3s
per prime avoids repeating large extension gcds. These are cover holes, not jets.

Current: independent_fibre.py --include-special running to runs/independent_fibre.txt
(session94001,3GB/600s), pure Python-integer stripping/evaluation/gcd vs FLINT.
Next finish special-fibre classification and try ONLY a90s local CORE10 conic
test (g=t,s=N/t, guard t(t-24)(t+42)), to see whether the existing campaign can be
closed cheaply. No new mod-p campaign/request; stop if the capped test fails.

Earlier plan: factor the degree2318 residual at both primes, first measuring/gating local
cost. Record multiplicities at g=0,6,-12 separately. Then inspect stripped fibres:
A,B,C and M=C+2B, their actual degrees, pair gcds, triple gcd and s-adic valuation.
This distinguishes genuine affine triple points, s=0 boundary points, projection
coincidences and common infinity roots. The original D's already share the guarded
and separately-closed lines, so do not confuse their points with stripped fibres.
Particularly useful: deg_s(A,B,C)=(1084,1087,1085), hence lc(M)=2lc(B), so a common
leading-coefficient zero of A,B forces both formal resultants to vanish at infinity.
Keep one heavy process at a time, default3GB; no new campaign unless cheap/decisive.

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
fibres and coprime mixtures. cluster/plane_campaign.sh gives all phases.
Controls pass, including actual common-point OPEN cases; full details are in
result.md and runs/*controls*.txt. Code review found no mathematical gap after
hardening degree/provenance checks; no formal referee grade is claimed.

Successor: first run `swarm/sw jobs X38` and read the registered README. Do not
register a duplicate request or start an unplanned local curve campaign. Once
results exist, inspect all six global identities before either prime's closure,
and return every OPEN curve/fibre explicitly. All large artifacts are regenerable
ignored work files; core residues from different primes must never be mixed.
First prepared section has844 columns, bidegree1398/1093 and entry degree bound20,
so1419 lines suffice. Its local plan is in work/campaign_full/2147483647/degasc;
the registered driver builds fresh work/plane_campaign/P/ORDER paths.

Historical measurements below remain useful; current costs and gates are in
cluster/README.md. All mathematical claims remain unrefereed.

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

Historical D-only estimate:1409 lines/order/prime implied8.6–9 core-hours for one
curve and52–55 for six, before closure. It is superseded by retained numerators,
the deterministic validation count, current timing, and measured closure. The
original M57 dense evaluation backend would allocate tens of GB; the new geometric
chunk backend avoids this, with full-size interpolation measured below2GiB.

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

Interpolation output alone is insufficient. The new campaign reducer adds all
numerator-vector checks and a rigorous residual degree bound. Full X38 plane
closure, h=0, all parameters and Q remain open until the campaign gates pass.
