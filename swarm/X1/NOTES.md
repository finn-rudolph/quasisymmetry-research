# X1 notes

Status (2026-11-15 00:52 UTC): K75 planar Phi5 control passed360-digit evaluation of ALL677 general equations, max1.10e-237. First nonlinearPhi6 K22 trial stopped with NO DESCENT (128s), not an obstruction. Interval backend pilot is running (session65837, `runs/probe_interval.txt`); if it passes, attempt a contraction certificate for the positive control. Then retryPhi6 with explicit rank diagnostics/least squares and finish extra exact rank audits. No FOUND or universal nonexistence proof.

Key files: `exact_tower.py`, `operator_jacobian.py`, `cached_extension_proof.md`, `planar_embedding.md`, `planar_odd_constants.md`, `control_nondegeneracy.md`. General off-solutionK75 rank648/null51; inflection rank636/null62; planarPhi6K40 rank154/null24, all at two primes. K14/22/30 real controls were refined to79/83/272 raw decimal digits. The current control fails Phi6; this is not a universal obstruction. Read the most recent rounds below for active-run details.

## Scope and reading
Read the protocol, SEARCH_INSTRUCTIONS, X1 mission, L2 closed_line_near_axis.md, M7 result/NOTES and the four local scripts, and referee sections L2/M7. Work concerns weak QS (W), closed toroidal lines around a regular axis with varying B0; no Boozer-form conclusion.

## Reasoning and next round
- Reproduce the generic-point and inflection-point eliminated tower using exact trigonometric Fourier algebra and modular Taylor coefficients, with exact Jacobians. First reproduce the K=14,18,22 counts and independently check geometry.
- Use two primes and random points to extend linear counts to K=75. Preserve zero-column counts: total nullity cannot literally go to zero while unused top coefficients remain.
- A full-rank Jacobian at arbitrary data is only an off-solution rank statement, not nonlinear inconsistency. Inspect degree-wise affine extension and solution-locus ranks before claiming any obstruction.
- Planar through Phi_5 is a count-zero control, not yet a proved solvable family. A real control requires actual exact jets or a written existence argument.

All writes remain in swarm/X1; run scripts only via swarm/sw run X1. The current active-run status is at the top; older session entries below are historical.

## Round 1: exact port and calibration (23:26 UTC)
- `exact_tower.py`: generic and curvature-zero towers, finite-field Fourier grid, modular Taylor operations, forward AD. BLAS float64 is used solely as an EXACT integer carrier: every dot-product sum is bounded by max(K+1,Nz)*(p-1)^2 < 2^53; modular inverses are integer pow(...,-1,p). Primes 65537 and 786433. All matrices reduced before multiplication. No numerical rank thresholds.
- `test_port.py`, `runs/test_mod.txt`: exact geometric/top-harmonic checks and AD linearity pass in both primes for general N=3,4, planar N=4,5, curvature-zero N=4. This is code validation, not solution existence.
- `runs/test_real.txt`: independent comparison with M7/JAX of residuals, valid map coefficients and directional derivatives: relative differences <=3.3e-13 for residuals, <=9.1e-14 for derivatives; generic/planar/inflection cases.
- `rank_mod.py`, `runs/rank_general_p65537_s1.txt` (running through K=75, SW_TIMEOUT=1800): EXACT ranks reproduce nullities 83,79,75 at K=14,18,22. K=40 gives null 57. There are 37 exactly zero columns (M7's floating count was 34), so effective null is 46,42,38,20. A literal extrapolation reaches zero at K=60, not 63; next high-degree ranks will test it.
- Active run: terminal session 83640; poll the above file and wait for completion before ending. No other runs.

## Round 2: high-degree off-solution rank (23:33 UTC)
- `runs/rank_general_p65537_s1.txt` completed: general Phi_5 rank at K=60,65,75 is 513,558,648; total nullity plateaus at 51, not zero. Zero columns=37, remaining kernel=14.
- `runs/audit_general_K75.txt`: of total kernel 51, 42 directions are supported above degree 10; projection to low jets AND constants has dimension 9 (already 9 at degree 1). Three c4 constants are identically unused, besides 34 high-coefficient zero columns. Thus M7's simple extrapolation to zero was not correct. This alone neither shows compatibility nor an obstruction.
- `runs/batch_general_control.txt` running (terminal session 64609, timeout1800): second-prime general ranks, extra random point, planar count-zero control through K75. Second prime already reproduces rank648/null51 at K75, and rank387/null51 at K46 (full row rank), rank423 at K50 (row defect4).
- `signature.py`: planar Phi_5 system's naive highest-derivative signature has Jacobi number21, offsets [4,2,0,0], derivative orders [9,8,7,3], but leading 4x4 matrix rank2. A direct highest-derivative ODE solve therefore needs further differential elimination; cannot invoke a naive Cauchy existence theorem.
- `newton_mod.py` prepared for actual nonlinear trials with high derivative pivots. Such trials can certify an exact finite-field solution if found; failure is not an obstruction.

## Round 3 in progress (23:41 UTC)
- General/control batch completed: `runs/batch_general_control.txt`. Third random general K75 sample has the same rank648/null51. Planar N4 control K75 has rank268 (all rows), null46, at both primes; this is a rank control, not yet a solved nonlinear control.
- `runs/batch_planar_infl.txt` running (session 61382): planar N5 through Phi6 null stabilises at24 (K40 and60), rank154 atK40 in both primes. Inflection N4 low nullities93/89/85 reproduce; K60 rank501/null62 (second-prime high case pending).
- Nonlinear pilots: `newton_mod.py` with fixed high-derivative pivots at planar N4,K14 did not converge in20 iterations; `newton_real.py` fixed-pivot float Newton and `solve_local.py` underdetermined float Newton also stalled. No nonlinear conclusion follows. Float residual scaling/conditioning remains severe even in this small pilot. Logs are `runs/newton_*`, `runs/local_control_K14.txt`.
- Preparing `decimal_tower.py` to evaluate the same residual/Jacobian with100-digit decimal arithmetic (numerical, not finite-field evidence). Need run `probe_decimal.py` after the current rank batch.
- `affine_extension.md`: complete elementary proof of safe affine dependence of high Taylor coefficients of a rational differential expression. At generic N4,K75, coefficients >=43 form an affine block. This can support exact partial elimination, but leaves nonlinear lower-jet compatibility conditions.
- Rank batch completed (23:43 UTC): inflection N4 K75 rank636/null62 at both primes. General N4 K75 rank648/null51; planar N5 K40 rank154/null24 at both primes.
- Decimal backend probe passed: residual matches real code to1.1e-15 relative; value ~0.45s, one tangent~1.2s at planar N4,K14. Starting100-digit Newton pilot with all active unknowns, keeping sig1=kap0=j1=P1=1. This is a nonlinear control attempt, not a nonexistence test. Log `runs/decimal_control_K14.txt`; SW_TIMEOUT=1800.
- Correction to M7: planar N5 K22 has exact rank76/null30, not the float64 null34 in its summary. The K18 null38 reproduces. The exact slope there is -2/degree; K30 already plateaus at null24. This is consistent with M7's warning that the planar singular values lose separation around K22.

## Round 4 (23:47 UTC): nonlinear control obtained in100-digit arithmetic
- `runs/decimal_control_K14.txt`, `runs/decimal_N4_K14_pl1_s1.json`: planar N4,K14 Newton converged quadratically in6 steps, max raw residual7.1e-79 at100 digits; fixed sig1=kap0=j1=P1=1. This is a finite-jet NUMERICAL CLAIM, not analytic existence. Runtime148s. The earlier float stalls were conditioning artefacts for this pilot.
- `planar_embedding.md`: proof that the planar residual is the restriction of the general one (cosine rows vanish identically by reflection). A solvable planar Phi5 control is automatically a general-system Phi5 zero. Thus a universal obstruction for this branch needs at least Phi6 on the planar subspace, or a separate nonplanarity hypothesis.
- `runs/kernel_general_components.txt`: at the exact off-solution K75 general point, all9 low-jet kernel directions involve ONLY radial-order4 data f4,g4,c4,lam4. Projection to sig,kap,tau,q,j1,all order2/3 data is zero. This identifies the persistent9 as last-order freedoms, not surviving axis perturbations.
- `runs/audit_planar_control.txt`: planar N4 K75 kernel projects to28 dimensions on low jets/constants (already stable at degree4), with18 high-only directions. All low coefficients through degree3 project freely. This suggests a finite-dimensional implicit ODE control but is not an existence proof.
- Next: search exact finite-field nonlinear control seeds, and audit affine extension before attempting higher-degree numerical continuation.

## Round 5 (23:54 UTC)
- `check_cart_mod.py`, `runs/check_cart_exact.txt`: independent integration of the Frenet/v frame and Cartesian recomputation passes EXACTLY at both primes for general N4, planar N5, inflection N4; ~4,000-5,600 checked coefficients per case. Inflection point residuals are included with their exact predicted corrections.
- `operator_jacobian.py`, `operator_method.md`: full Jacobian recovered from its finite-order Frechet differential operator by probing monomials of degree<=2N+1. Written derivation; `runs/check_operator.txt` agrees ENTRY FOR ENTRY with full forward AD at both primes throughK75. Runtime generalK75 ~6s instead50s, planarK75~2.6s.
- `runs/scan_control.txt`:16 fixed-pivot finite-field Newton starts (8 each at257,65537), K14 planar control, none converged in20 steps. This failure does not contradict the100-digit real control. It shows that finite-field Newton from arbitrary starts is not a useful nonlinear decision procedure here.
- `analyze_decimal.py` now running (session31710), rechecks the numerical zero at130 digits and measures the Jacobian ranks on that zero. Then apply the operator speedup to broader samples and high-precision continuation.

## Round 6 (00:04 UTC): verified real control; continuation and affine elimination
- `runs/analyze_decimal_control.txt`: K14 control recomputed at130 digits, raw residual9.4e-80. Full Jacobian has row rank24; even restricting updates to function coefficients of degree>=4 retains row rank24. Degree>=5 gives rank22 (two constraints on low-order data), matching the exact off-solution count. Smallest scaled full singular value ~1e-2; no rank ambiguity in this check.
- `runs/affine_audit.txt`: exact affine identity checked at both primes for three random degree>=43 perturbations at generalK75. The high block has297 variables, rank255, leaving422 equations on402 lower variables. This is a valid partial elimination, not the requested reduction to~50 constants.
- `runs/decimal_control_K22.txt`: continuation with fixed input coefficients throughdegree3,130 digits, squared-Jacobian step stalled. `decimal_linear.py` replaces it by complete-pivot elimination, avoiding loss from squaring the condition number.
- `runs/decimal_control_K22_pivot.txt` running (session8187, timeout3600):160-digit continuation now converges quadratically; raw residual9.0e-34 atiteration4, next accepted step scaled3.9e-100. Every linear solve cancels its RHS to~1e-155 relative. Need wait for final convergence before using its JSON.
- Preparing fewer differential-operator probes per input function and optional Jacobian reuse for higher-degree continuation; new reduced probe orders must be checked with `check_operator.py` before use.
- K22 control finished: `runs/decimal_control_K22_pivot.txt`, max raw6.46e-83 at160 digits, same fixed data throughdegree3 asK14. Reduced operator probe orders pass exact entrywise checks at both primes (`runs/check_operator_reduced.txt`).
- Next run: K30 control,200 digits, now hold all function coefficients throughdegree4 fixed; use pivoted linear solves and reuse Jacobians between corrections. Log `runs/decimal_control_K30.txt`, timeout3600.
- New route for K31..75: perturb only coefficients of degree>=K-10. The affine lemma applies for K>=31. Its Jacobian needs only differential-operator coefficients throughdegree9, hence input data throughdegree18, which are already fixed in the K30 seed. This permits cheap sequential affine extensions from one cached operator; implement and check against the stored full modular Jacobians before use.

## Round 7 (00:09 UTC): actual nonlinear control throughK30
- `runs/decimal_control_K30.txt`: with all input coefficients throughdegree4 fixed fromK22, one high-precision correction solvesK30 (200 digits, raw residual1.34e-80). Linear high block rank86 of88 rows, with relative RHS defect4e-67 from inherited seed error. Runtime101s. The control did not hit an obstruction.
- Next refine the K30 seed at300 digits, freeingdegree4 again (hold onlythroughdegree3 fixed), target raw<1e-220; `runs/decimal_control_K30_refine.txt`, timeout3600. This avoids magnifying inherited approximate initial compatibility conditions during the K31..75 affine extensions.
- Implementing cached affine extension: at degreeK>=31, updates restricted to coefficients>=K-10 are affine by the proved bound. Their Jacobian uses only Frechet-operator coefficients throughdegree9 (input jets throughdegree18), all held fixed from theK30 seed. Compare this cache against the full modular K75 Jacobians before running the decimal extension.

## Round 8 (00:14 UTC): safe cached continuation ready
- K30 control refined at300 digits: raw residual1.35e-272 (`runs/decimal_control_K30_refine.txt`). Data throughdegree3 are held fixed; degree4 was freed again to refine its two compatibility conditions beyond the earlier160-digit accuracy.
- `cached_extension_proof.md`: complete proof that N4 updates at degree>=K-10 are affine for K>=31 and their Jacobian depends only on input jets throughdegree19. Thus one cache suffices for every later degree.
- `runs/check_cache.txt`: cached matrices agree entrywise with full exact modular Jacobians at both primes, for generalN4K75, planarN4K75 and planarN5K40; random tail perturbations satisfy the affine identity exactly.
- Starting300-digit planar-control extension K31..75 (`extend_decimal.py`), log `runs/extend_control_75.txt`, timeout3600. It checks all equations at each stage and stops on an incompatible RHS. A successful numerical extension is a finite-jet control, not an analytic/global equilibrium.

## Round 9 (00:25 UTC): affine control reachesK48; next radial order isolated
- `runs/extend_control_75_v2.txt` running (session51124, timeout3600), nowK48. Direct recomputation of ALL retained residual coefficients after each affine correction gives raw maxima from8e-270 (K31) to9.5e-257 (K48).
- Diagnostic correction: the first extension run stopped because a scaled linear-defect test magnified five numerical zero rows. They have row norms1e-295..1e-289, while the next row is6.1e5 (`runs/diagnose_tail_scaling.txt`). Filtering these rows leaves33 active rows and the same rank26 (`runs/diagnose_tail_rank.txt`). Direct post-step residuals are the acceptance check; every original row is still verified. Earlier speculation that the RHS itself was tiny was wrong (RHS norms are large). No mathematical obstruction occurred.
- `planar_odd_constants.md`: complete proof that at odd n>=3, the planar top integration constants c_n,j_n do not affect Phi_{n+1}; their map variation is U(s)H(z)+V(s)Z(z), and its Phi variation cancels. Hence c5,j5 cannot repair Phi6 for fixed lower control data. The even-n non-mean c_n variant explains the c4 zero columns in Phi5.
- `check_control_phi6.py` prepared to evaluate Phi6 on the completed control and test sensitivity to c4. Do this after the extension job finishes. Verify the finalK75 control at higher precision independently before reporting it.

## Round 10 (00:33 UTC): passes the proposed degree63 decision
- The same nonlinear planar Phi5 control now reaches K63 (`runs/extend_control_75_v2.txt`), every retained coefficient recomputed directly at300 digits, max raw6.9e-247. By the proved planar embedding this is also a general-system Phi5 finite jet. It is not an infinite series or a toroidal field.
- `runs/phi6_initial_probe.txt`: this control fails Phi6 already at its first coefficients: sin2z s^1=7.0212964178e8, sin4z s^1=4.0502711287e8 (100-digit evaluation). New c5,j5 cannot change this by the odd-constant lemma. `runs/phi6_c4_probe.txt` shows the two c4 constants do change Phi6, so varying them/lower data remains a legitimate nonlinear search; do not claim a universal obstruction.
- `control_nondegeneracy.md`: written arguments that nonzero P1,j1 and varying B0 exclude identically zero parallel current, and a curved pressure axis with varying B0 excludes any continuous Euclidean symmetry of an exact realization. Thus this control is not a zero-current/isodynamic escape.
- After extensionK75: independent higher-precision verification; then a nonlinear planar Phi6 solve from this control atK22, followed byK26 if it converges. `solve_decimal.py` now supports rectangular high-precision QR least-squares steps and nonzero-data guards for that test. All runtime remains in one heavy process; current extension session51124 is still active.

## Round 11 (00:46 UTC): completed degree75 control
- `runs/extend_control_75_v2.txt` completed K75, raw residual1.61e-238 at300 digits. Final coefficients: `runs/decimal_N4_K75_pl1_extended.json`. No continuation job remains active.
- `runs/verify_control_75.txt`: separate360-digit evaluation in the FULL general tower (677 equations, including cosine modes) gives max1.10e-237. Sig0=sig1=kap0=j1=P1=1. This is a finite-jet numerical CLAIM, not a proof of an exact zero or analytic/global existence.
- `runs/fit_phi6_c4.txt`: on the fixed lower control, fitting the two first-degree Phi6 harmonics with c4 shifts leaves second-degree residuals4.07e8 and-1.80e8; augmented3x3 minor=-3.19e13. Thus this particular control cannot be repaired merely by choosing c4,c5,j5 (numerical claim). Lower data must vary.
- Starting160-digit Newton for planarS5,K22 with all live lower variables free except sig1=kap0=j1=P1=1, guard0.05, at most16 steps and1800s. Source is the solved S4K22 control. No universal nonexistence conclusion can follow from a failure of this search.

## Round 12 (00:52 UTC): Phi6 first trial and interval validation route
- `runs/decimal_phi6_K22.txt` ended after128s: first Jacobian numerical rank76, relative linear defect1.21e-58 at160 digits, but all16 line-search candidates failed descent. This is a failed local search only. The apparent loss of >100 digits in the linear solve suggests tiny pivots on/near the S4 solution stratum; added pivot-exponent reporting and an explicit optional rank threshold before a least-squares retry.
- `interval_tower.py`, `probe_interval.py`: outward interval port with algebraic16-point trigonometry and exact rational transverse harmonic inverses. A120-digit K14 inclusion/timing check is running; no certificate has been obtained yet.
- `certify_control.py`, `interval_certificate.md`: proposed contraction certificate with fixed exact decimal center, selected square variables, interval residual/Jacobian on a box, and explicitly bounded decimal preconditioner multiplication. Only a successful completed bound may be cited. This could strengthen the finite-jet control to validated existence without claiming an analytic field.
