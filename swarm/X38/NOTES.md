Last updated 2026-11-21 19:12 by X38 (Codex)

# X38 working notes — D1 achieved as a two-prime stage11 CLAIM

## RESUME HERE

STOPPED after the user's final focused step. No local process or pending X38
request remains. The nominal-stage11 h=3, g*s!=0 plane is decided over the
algebraic closure at2147483647 and2147483629, CLAIM/one exporter chain.
Both conic runs return[1]; both independent actual-point identities pass,
including Python-integer cofactor products and a rejected cofactor fault.
The full scope, costs, case split and structural comparison are in result.md.
Finite stage10 on the whole plane, other h, and characteristic zero remain open.

Do not rerun curve recovery, resultants or residual fibres: those completed
earlier. All2317 off-boundary cover points are on the rational conic, now closed
at stage11. g=6,-12 had whole-line CORE10 units at the same primes already.
g=0,s=0 and the boundary point(-48,0) are outside the statement's guard.

## Final continuation: why this formulation and what was checked

The earlier CORE10 probe stopped after90s and did not decide the conic. The
user then explicitly authorized up to1800s/run and6GB for one heavy process
at a time. We chose the same52-row stage11 cores as the certificates (source
hash pinned separately at each prime), and doubled jet weights to(4,2,6,4,10)
with parameter weight1. This uses M61's measured benefit from heavier unknowns
relative to a line parameter, and M60/X38's smaller stage11 formulations.
No CORE10 fallback was needed once both stage11 runs returned[1].

conic_final.py performs the explicit rational substitution using conic10.py,
clears only powers of t, retains all52 rows, and uses guardt(t-24)(t+42).
Both primes satisfy msolve's documented p<2^31 bound and pass actual prime/
guard smoke tests. All104 direct row-specialization checks pass per prime.
Planted shifted-row controls have vdim1920; linalg2 and44 yield identical
full planted bases at BOTH primes. The first setup run hit only a JSON fmpz
reporting error, fixed by integer conversion; its log remains preserved.

Both main runs used SW_MEM_GB=6 SW_TIMEOUT=1860, msolve1800s, one thread,
-g2 -l44 -m300. Full run logs, raw solver profiles, raw[1] bases and compressed
complete inputs are runs/conic11_heavy_P.*. Decompressed input hashes are
verified against the run; each committed compressed input is under2MB.
Metrics and hashes: runs/conic_final_summary.txt. P1's realtime and monotonic
clocks disagree; all values and the observed date jump are explicitly retained
in result.md. Neither run hit its configured monotonic timeout.

conic_point_crosscheck.py is independent of the conic substitution and qslib
writer/runner. It directly specializes the same original52-row stage11 source,
writes native Singular wp(2,1,3,2,5), obtains lift cofactors and checks the full
identity with Python-integer polynomial multiplication. A changed cofactor
coefficient is rejected. P1 checks the actual residual rational point; P2
checks g11 on the conic. These are independent writer/solver sample checks,
not a second original exporter or a full independent symbolic conic decision.
Full scripts/transcripts are committed in runs/conic_point_P.*.

conic_closure.md proves rational-graph localization, Kummer equivalence and
the plane case split, including compatibility with the certificate inverse
rowrho*3gs-1. A collaborator independently reviewed the argument and found
no gap, but this is not a formal referee grade. residual_theory.md remains
the exhaustive fibre proof; all previous factor data remain in runs/.

## Structural limits and successor guidance

One final cheap comparison used the already checked point cofactors, with no
new solver run: at the actual P1 residual point they match the original local
1206-column learned support EXACTLY; same at the P2 conic sample. The full
support therefore expresses1 on that P1 fibre, while the three selected
denominators vanish. This is not a fibre-level full-support obstruction.
Do not infer a regular local certificate or uniform statement on the conic;
theorem.md section4 warns that consistency at a rank drop is insufficient.
Files: compare_point_support.py, runs/conic_point_support.txt and the two
committed learned-support copies, whose source hashes match the earlier logs.

quadric_records.md compares M31,M46,X39,M64 in their shared parameter conventions.
Only A,C vanish along the conic; B cuts it to2317 points. The proposed extension
16hgs=(g-8h)(g+14h) is degree3 and unestablished away fromh3; the homogeneous
quadric48gs=(g-8h)(g+14h) is another extension agreeing onthisplane. No scaling
symmetry selects one. M64's g-8h row syzygy is a factor overlap, not a proof of
an intrinsic parameter stratum. No complete relation was identified in the
requested earlier records. The fixed-plane intersections are written out.

Future work, only if explicitly resumed: interpret the factor structurally,
extend to anotherhplane or obtain characteristic-zero certificates. Do not
report the stage11plane as finite-stage10 or infer an all-h surface fromh3.
The new conic identity makes further extension-field fibre runs redundant.
No additional cluster request is needed for the completed plane calculation.

The tracked-file audit is runs/record_check.txt:221 files PASS, none missing or
oversized, including .gz and .sing evidence.
All writes are in X38, Python runs through swarm/sw, no network or packages.

## Historical measurements before the cluster outcome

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

The prior D3 curve-only draft was superseded by the full gated plane_closure
request in cluster/README.md. At that historical stage closure was calibrated
but the plane was undecided. The completed global identities, residual analysis
and conic units now decide the nominal-stage11 plane as recorded above.

## Shared factors and exact reasoning

Two-order gcd degree 17 at BOTH primes: on the comparison line it is
s^9 g^5 (g-6)^2 (g+12), up to scalar. Third order keeps gcd17 at first prime.
This earlier line-only observation is superseded by the full bivariate and residual analysis in result.md.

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
numerator-vector checks and a rigorous residual degree bound. The residual left
by the original campaign has now been closed on its conic at both primes;
the current nominal-stage11 plane decision is in result.md. Finite stage10,
h=0, other planes, all parameters and Q remain open.
