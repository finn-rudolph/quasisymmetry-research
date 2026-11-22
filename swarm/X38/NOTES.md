Last updated 2026-11-21 19:09 by X38 (Codex)

# X38 working notes — final authorized conic closure attempt

## RESUME HERE

RESUMED explicitly by the user at18:03: one final focused conic closure, up to
1800s/run and6GB for one heavy process at a time. Plan: same stage11 core as the
certificates, doubled unknown weights(4,2,6,4,10), parameter weight1. M61 measured
doubling as beneficial on lines; stage11 was cheaper than CORE10 in M60/X38.
First run source/hash/substitution, characteristic and planted-point controls
at both certificate primes. Then one6GB/1800s solver run per prime, sequentially.
If this formulation fails, consider only CORE10 doubled weights(4,8,2,6,4) as a
distinct bounded fallback. No cluster request. The user's new authorization
supersedes the previous90s stopping gate; no unrelated campaign is planned.

Controls PASS at both requested primes: the installation accepts p<2^31; a
guarded point returns vdim1, and planted stage11 rows with all Kummer weights
return vdim1920. Deterministic linalg2 and target linalg44 give the same full
planted basis at P2; the P1 full run repeats this new comparison before solving.
All104 direct row-specialization checks pass at each prime. A first reporting
failure from FLINT integer JSON types was fixed by converting source exponents
to Python ints; log retained as conic11_initial_reporting_error.txt.

P1 conic COMPLETE, UNIT_CLAIM: basis[1] at2147483647, stage11,
weights(4,2,6,4,10). qslib monotonic782.45s, msolve CPU777.42s, peak1292688KiB.
Full run log, raw solver transcript and basis copied to runs/conic11_heavy_P1.*
(P1 in actual names is2147483647). Outputsha dbd3e658aeb472afdccb6963e33af5511e6b48a53ba4007b25125065a809543c.
Clock discrepancy: msolve realtime2696.41s, driver time.time total2718.08s,
versus monotonic782.45s. Date jumped from18:17 to18:54 on the next poll;
the1800s monotonic timeout was enabled and did not fire. Preserve both timings,
do not silently report the realtime value as CPU cost or infer a cause.
P1 session69288 ended0. Independent point check still pending; no final plane
status change untilP2 and that check.

P2 COMPLETE at19:09:23, UNIT_CLAIM. Solver elapsed807.44s/CPU804.53s;
same29575 pairs and maximum78749x102099 matrix asP1. Session78490 ended0.
Both long runs are finished, both raw bases/logs and compressed inputs saved.
Command used (no longer active):
SW_MEM_GB=6 SW_TIMEOUT=1860 swarm/sw run X38 swarm/X38/conic_final.py
2147483629 --stage 11 --weights 4,2,6,4,10 --seconds 1800
--prefix swarm/X38/work/conic11_heavy_2147483629
> swarm/X38/runs/conic11_heavy_2147483629.txt 2>&1
Solver log: work/conic11_heavy_2147483629.ms.solver.txt. Poll until finished;
do not end with it active. Same-prime hash pin matches certificate core.
NEXT: two sequential independent point identities, default3GB/120s wrapper,
Singular60s cap each, stdout runs/conic_point_P.txt and --prefix inruns/.
Final plane status waits for these gates; no other solver run is planned.
P1 deterministic/probabilistic planted bases also agree, vdim1920.
Read-only collaborators inspect weights/code and compare the observed conic to
M31/M46/X39/M64 records. No one else runs a heavy computation.

New review/proof files: conic_closure.md proves the exact rational substitution,
Kummer/guard equivalence and the conditional plane case split. quadric_records.md
compares M31/M46/X39/M64, with exact intersections. Important scope: the conic
is pair-common, while B cuts it to2317 points; the three do not vanish on the
whole conic. The proposed16hgs=(g-8h)(g+14h) extension is not established byh3
alone and has total degree3, whereas48gs=(g-8h)(g+14h) is another extension
agreeing ath3 and is quadratic. No existing scaling theorem selects one.
Only the factor g-8h in M64's accepted row syzygy was identified; no full
intrinsic meaning of the conic follows. Root independently read cited formulas.

If conic solve is UNIT, run the same formulation atP2, then run
conic_point_crosscheck.py at each prime (<=60s Singular, default3GB).
That independent writer directly specializes all52 original rows, verifies
Singular lift cofactors by Python-integer multiplication and rejects a one-term
cofactor fault. P1 sample is an actual residual point; P2 is g11 ontheconic.
This is a second solver/writer sample check, still ONE original exporter chain.
The unexecuted work/finalize_conic.py is ready to rewrite final result/notes/
README, but asserts BOTH unit outcomes, compressed-input/output hashes and
BOTH independent point identities plus fault rejections before any write.
AfterP2 finishes copy its raw basis and solver log to runs/, gzip its input
there (P1 already saved,1.604MB), then run point checks sequentially with
--prefix swarm/X38/runs/conic_point_P and stdout runs/conic_point_P.txt.
Only then execute the finalizer through swarm/sw. Audit/sync all new artifacts
after reports are written. No fallback run needed if P2matchesP1.

The previous continuation stopped after fully classifying residuals. The current
findings, factor degrees and special-fibre table are in result.md; full proofs
of the residual classification are in residual_theory.md. All modular outcomes
remain CLAIM/unrefereed. Do not rerun the curve recovery or million-degree
resultants: they completed, with six global identities PASS.

The degree2318 residual has been completely checked at BOTH primes. Off the
excluded/previously closed lines, there are2317 genuine common certificate points
on48gs=(g-24)(g+42), plus the excluded boundary point(-48,0). They are cover holes,
not exhibited jets. No residual factor is a leading-degree-drop or projection-only
artefact. A and C share exactly this conic; B meets it in the residual. The
squarefree resultant gcd bounds each fibre gcd by1, so a rational substitution
checks every extension orbit exhaustively. Direct degree1649 extension arithmetic
and independent actual rational-fibre checks agree. The plane is OPEN, not D1.

Last cheap closure test: conic10.py at P1 timed out after90.03s,704MiB,
NO_DECISIVE_ANSWER (empty solver output). No second-prime test or new campaign
followed this failed gate. The process is finished. Input generation and38
specialization controls passed. Log: runs/conic10_2147483647.txt.

If explicitly resumed, prioritize a structural explanation of the conic or a
certificate restricted to Fp[g]/(Qoff). The current user prioritized structure,
not more mod-p campaigns. The finite curve intersection has already been solved;
only original-jet closure or a different certificate remains. Raising the old
fibre gate or running more extension gcds will not close these genuine points.
See result.md, "What this says about the structure", for open ideas and scope.

## Completed continuation and reasoning

The orchestrator supplied ignored work/cluster_copy/P/closure.npz and three
P/ORDER/D.npz files. residual_analysis.py checks them against copied sha256.txt
and committed merge-log INPUT hashes, and checks all global manifests have the
same core/plane. Exact factor and fibre records under runs/ carry those hashes.
Six global manifests have also been copied to runs/cluster_identity_P_ORDER.txt.

The factor stage removed very high powers by binary-power exact divisions;
repeated division118026 times would waste time. It exposed squarefree residuals
and no leading drops at either prime. Native calibration on a linear factor and
the largest degree1649 factor confirmed actual common points and measured the
cost before any broader local work. Pair bivariate gcds then revealed the conic,
which permits the much cheaper complete substitution check. No unmeasured
extension-field campaign was needed. result.md gives all timings and multiplicities.

Independent_fibre.py separately strips the raw arrays with Python-integer
synthetic division, evaluates by Horner, and uses plain list polynomial Euclid.
It agrees with the full native gcd coefficients on every rational residual and
g=0,6,-12 at BOTH primes. g=0 has finite common points AND formal infinity roots;
its giant resultant valuation was not apportioned. The other special fibres
have no common infinity root. The original raw curves vanish on all removed
lines; never confuse them with the stripped-fibre descriptions.

residual_theory.md records the DVR/Sylvester nullity proof, conic substitution
lemma, exact extension-orbit representation, and reducedness of the localized
three-curve intersection. This is not a theorem about the original jet scheme.
The reporting keyword/JSON errors are retained as negative logs; they were fixed
before mathematical results were saved. The final capped conic attempt followed
the cheap-completion allowance and produced no decision, as recorded above.

Local replay commands are in cluster/README.md. All Python runs used swarm/sw
run X38, default3GB, one heavy process at a time. All writes stayed in X38.
Final tracked-file audit is runs/record_check.txt; no large work arrays are cited
as committed evidence. New evidence is CLAIM pending formal referee review.
The audit passes for194 source/evidence files, with none missing or over2MB.
A separate collaborator's final read-only review found no substantive overclaim;
the Gauss-lemma justification for deriving conic divisibility from exact zero
substitution has been added to residual_theory.md. This is not a referee grade.

The historical sections below retain earlier reasoning and measurements. Where
they describe a planned campaign or line-only information, result.md is the
current outcome and cluster/README.md distinguishes the completed plan from replay.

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

The prior D3 curve-only draft is superseded by the full gated plane_closure
request in cluster/README.md. Closure is now calibrated; no plane is decided
until all global identities and both-prime closure gates pass. This does not
declare I4 dead.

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
numerator-vector checks and a rigorous residual degree bound. The full X38 plane remains OPEN after the completed campaign for the exact residual described in result.md; h=0, all parameters and Q are also open.
