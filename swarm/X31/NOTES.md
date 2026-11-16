# X31 working memory

Status: FINISHED. All runs ended. Final report: `result.md`; theorem index: `theorem.md`.

Established: certified embedded closed axes and independent80-digit E1-E5 checks; a new third-order MHS component with seven certified closed-axis branches; complete fourth-order classification and nonclosure for that component; rigorous fifth-order exclusions for both it and M23's nonconstant G0 class; restricted pressure and vacuum rigidity results. General vacuum third order on closed axes remains open. These are finite formal expansions, not exact fields.

The entries below are a historical work log. Pending/run references in earlier rounds have all been resolved or superseded by the final verification entry.

## Work allocation and constraints
Parent handles independent closure and P2 E1-E5 cross-check of M23's three closed examples. Delegates (all writing X31 only, parent alone syncs): vacuum_flow (singular charts/restricted vacuum families); fifth_order (exact fifth-order class elimination); pressure_families (other MHS families/restricted classification). One heavy run at a time, coordinated by parent; fifth_order holds the first slot. Python only via swarm/sw run X31, SW_MEM_GB <=4. No network/install/direct git.

## Findings / caveats
- M23 closed_examples.json stores only 10 decimal parameter digits: its own closure_dx is 5e-10..9e-10, unlike earlier 1e-13 closure searches. Refine parameters before high-precision closure verification; this is a data precision issue, not yet a mathematical disagreement.
- For conversion from arclength s to toroidal angle phi (s=g phi, g=L/(2pi)): multiply G and iota coefficients by g; I and p_psi are unchanged. Test with P2's independent residual assembly and its rotating Cartesian frame.
- M23 eta scaling statement has a likely direction typo (delegate auditing); eta=1 actual computations unaffected.

## Next
1. Independent high-precision Bishop integration/root refinement, preferably interval certificate if feasible.
2. Build V1..V4 from class recurrence, independently insert into P2 NAE and check Fourier convergence of P4 residual; P5 obstruction via F4,D4.
3. Act on delegate results; keep hypotheses and exact/numerical evidence distinct.

## Round 1 results
- `closure_mp.py` independently integrates the Bishop ODE by analytic Taylor stepping (no M23 imports), refines all three rho=I2/nu=0,1/5,2/5 examples, and verifies full position/tangent/Frenet-normal return after 3*pi/nu. At 60 digits, residuals ~1e-60 and changing steps/order agrees ~1e-60. CLAIM (high precision, no error enclosure yet); data `runs/closure_mp.json`, stdout `runs/closure_mp.txt`. All this run has ended.
- Independent P2 residual script `p2_crosscheck.py` prepared, not yet run; uses M23 coordinate output but P2's independently assembled E1-E5 with all arclength conversion factors explicit.
- Delegates: complementary vacuum chart P!=0 constructed exactly; constant-P,T periodic MHS axes restricted to helix/G0; sinusoidal-kappa-squared extension restricted to G0 already at level2. Proof/audits in progress.
- Fifth-order delegate extracted small necessary F,D,H,J in (A,I2^2,nu/I2) and holds heavy slot for bounded elimination. Parent preparing an Arb interval closure certificate next.
- `closure_arb.py` prepared: Arb Taylor integration with variational equations, explicit complex-disk Cauchy remainder, and a two-dimensional interval-Newton contraction. Run pending heavy slot; proof must document bound M=24, disk radius1/2, step<1/10, 120 terms, and actual interval inequalities before promoting closure to certified.
- Notable fifth-order intermediate: the delegate obtained Singular unit ideal over Q (and mod32003) for six necessary polynomials on the full guarded nonconstant G0 class. Rational Bezout certificate/audit in progress; do not yet mark LEMMA. Root reviews sources after certificate is saved.

## Round 2 results
- CERTIFIED closure: `closure_arb.py` finished `CERTIFIED_THREE_CLOSED_AXES`; each rho=0,1/5,2/5 has exactly one closing (a,b) in a square radius1e-35 around the saved centers. Explicit rigorous Taylor truncation and interval-Newton proof: `closure_proof.md`; balls/inequalities `runs/closure_arb.json`. Proves closed regular nonplanar immersed curves; embeddedness not yet certified.
- `closure_checks.py` also encloses F4 away from zero on each certified box: all three examples fail fourth order on the particular beta branch, hence fifth as well.
- P2 independent cross-check has run nf16,32,64,96. E1-E5 residuals decrease with Fourier resolution; sharp V4 coefficients still yield max residual ~1e-2 at nf96 (E3 degree4). Need nf192/256 to resolve; no discrepancy conclusion from unresolved truncation. Exact formula-based checks still stand.
- NEW PRESSURE COMPONENT found by delegate: same closed geometric axes but independent transform nu vs curvature frequency omega. Third order reduces to one explicit polynomial H(A,J,nu,omega), generic nu!=omega. Seven high-precision real branches found on the three certified axes; Arb root certification and fourth-order tests underway. P=(1-nu/omega)k'/k and T=(omega-nu)(A-1/k^2), generally nonzero. H|nu=omega equals M23 F4, consistent with generic isolation.
- Fifth-order exact Q lift verified in memory; direct degree6 E2 audit currently holds heavy slot. Expanded Bezout certificate would be90MB and was deleted; compact reproducible proof driver retained.
- P2 dense Fourier projection at nf192/256 reaches ~1e-9 max residual, with roundoff growth at256 (spurious high modes from dense trigonometric projection amplify derivatives). Preparing FFT projection audit with an explicit tiny coefficient cutoff, to separate this numerical floor from an obstruction; original outputs retained as `p2_crosscheck_high.txt`.
- New pressure theorem/proof now saved `pressure_new_family.md`: seven branches certified by uniform Arb signs for H over closure boxes, nu radius1e-25. Exact rational point (A,omega,nu,J)=(2,2,1,0) independently passes third order and fails fourth; generic fourth test currently holds heavy slot.
- Vacuum exact singular-slice rigidity and complementary chart saved in `vacuum_theorem.md`; parent reran `vacuum_zero_audit.py` PASS. General vacuum question remains open.

## Round 3 results
- `embedding_arb.py` now proves all three certified closed axes EMBEDDED. rho=0,1/5 need256 cells; rho=2/5 needs512 (first256-cell run failed only because two interval balls overlapped). Exact pairwise separation + unit-speed/tangent-monotonicity proof in `closure_proof.md`; final data `runs/embedding_arb.json`. Thus simple closed regular nonplanar axes, not merely immersed curves.
- Original and new-component examples all fail fourth order. For new component, C42[kappa^4]=-4(nu-2omega)(nu-omega)^2/5, independently of new profile coefficients. General new-component fourth order therefore reduces to nu=2omega; the delegate prepared three small polynomial equations in(A,J/omega,omega^2), saturated by omega^2*A*(A^2-1), elimination pending.
- Fifth exclusion proof/source models now complete, with direct E2 degree6 audit and lower-order audit. Parent rerun of compact Q certificate next.
- `p2_pointwise_mp.py` prepared/running: direct literal P2 E1-E5 assembly at80 digits in a local Frenet frame, mpmath derivatives of coordinate-map output (no engine residual/derivative routines), all three geometries. This resolves dense Fourier projection's float64 floor. New-component version also prepared.
- Independent literal P2 assembly `p2_pointwise_mp.py` PASSED at80 digits: all E1-E5 P4 coefficients <2.6e-79 for original three examples; selected new branches <1e-49 (stored root precision). No recurrence derivative or terminal-residual logic used. `crosscheck.md` explains all conversions, numerical floors and proof levels. No unresolved M23 discrepancy.
- Embeddedness and high-precision runs all ended. pressure_families currently owns solver slot for the nu=2omega fourth system (bounded120s). Parent Q certificate rerun next.

## Round 4 in progress
- New component atnu=2omega has a zero-dimensional fourth-order system. Singular gives quotient dimension58 mod32003; msolve (one thread; six-thread startup crashed) reports10 real roots, one physical A>1,omega^2>0: A~1.10477756687, J/omega~0.464008904825, omega^2~0.0226128023243. This is currently CLAIM until direct interval certification. All exact reduced equations saved; real-list completeness not yet certified.
- Parent independent `fifth_certificate_check.py` running with360s cap,3GB, output `runs/fifth_parent_certificate.txt`; no other heavy run concurrently. Delegate preparing interval/new fourth-point closure and fifth tests with light work.

## Round 4 certified results
- Parent reran `fifth_certificate_check.py`: `EXPLICIT_GENERATORS_MATCH`, `EXACT_Q_BEZOUT_PASS`, `FIFTH_ORDER_EXACT_Q_CERTIFICATE_PASS109.34`. Full nonconstant G0 class excluded atphysical fifth order overQ on particular beta; proof `fifth_theorem.md`. Direct E2_6 and lower-order audits also pass.
- New nonzero-quadrupole fourth-order solution EXISTS, rigorously: `pressure_fourth_candidate_cert.py` interval Newton on the exact3-polynomial system (radius1e-30, contraction<5.2e-27). Its half-period normal symmetry axes have skew -0.1368573... bounded away from0, hence nonzero screw pitch and it CANNOT CLOSE for any number of periods. `runs/pressure_fourth_candidate_cert.json`. This is a new formal open-axis fourth-order example, not a candidate for the main problem.
- Pressure delegate now holds heavy slot for its fifth-order check. Fifth_order delegate is preparing exactQ completeness/real-root classification of the new fourth system (only one physical root reported by msolve, still not used as completeness proof). General vacuum decision remains open after the proved restricted results.
- ExactQ classification of NEW fourth-order divisor completed by fifth_order: quotient dimension58, verified squarefree degree58 rational univariate representation satisfying all4 generators, exact Sturm count10real, exact rational sign tests give ONE physical A>1,x=omega^2>0. Parent independently reran RUR/Sturm PASS. Combined with certified nonclosure: NO closed fourth-order member anywhere in this explicit nonzero-quadrupole component. Full proof being finalized.
- The unique new physical fourth-order point numerically fails fifth at50 and70digits: affine residual0.2233525136958121; lower residuals<=4.7e-70. Four profile-free fifth coefficients nonzero; symbolic+Arb upgrade now running with pressure delegate's bounded slot.

## Final verification (15 Nov 2026)
- ALL COMPUTATIONS AND DELEGATE RUNS ENDED.
- Parent independently reran exactQ fourth quotient dimension58, the rational-univariate/Sturm complete real classification, and the new-family fifth Arb coefficient replay: PASS. The old-class rational Bezout proof also independently reran PASS109s.
- Entire new component: unique physical fourth-order triple, certified nonclosed; fifth-order C54[kappa^4] lies in [8.509375280072112197767e-5 +/-6.39e-27], so every new-component member fails fifth order. Proof `pressure_new_family.md` Sections1-7 + `fourth_complete_theorem.md`; exact source `pressure_fifth_exact.py` and fast `--audit`.
- Main vacuum decision still OPEN: two7D charts cover nonzero quadrupoles; a singular normalized SS slice is rigid, but the invariant set for general axis/profile constants is not classified. No further tractable global elimination/closure argument emerged. This lane stops with that honest limitation and the completed constructive/restricted classification results. Final result.md being assembled now; historical progress lines above describe earlier stages, not remaining jobs.
- FINAL: `result.md` and final `theorem.md` written; all proof links reviewed, no retained file exceeds2MB, every independent verification flag checked. All three delegated agents completed and confirmed no live runs. No further work planned in this lane; stop after final sync.
