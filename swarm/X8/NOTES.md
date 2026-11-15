# X8 notes

Status: active. Second-order vacuum QS control reaches3.62e-11 at nf17. Third-order stationary floor1.27826e-5 is resolved at nf13/17 in one SS QA basin, with positive numerical Hessian at fixed axis amplitude. Formal reduction identities proved/audited. Fourth-order residual still falls with resolution and its geometry grows rougher; chain10 is testing nf21 and a free-amplitude N4 minimum. No exact field or universal obstruction established.

Active execution: tool session57087, `bash swarm/X8/chain11b.sh`: nf25 gradient stopping check, N4 free-amplitude Hessian, finite-nf N5 amplitude scans, N4 nf21. Poll logs and this session; do not start another heavy process until it ends. Next: chain12 (final audits/plots). Previous sessions have ended. No result.md yet.

## Scope and decisions
- Only writes in swarm/X8; Python exclusively via swarm/sw run X8; no network/packages.
- Import P2 nae.py and M10 SymNAE read-only. Vacuum constraints: I=pp=beta=0, G[0] fixed positive, higher G=0. B0=1. P_N contains QS through order N-1: P3 second, P4 third, P5 fourth.
- Start with the validated P2 QA shape R=1+0.045 cos(3 phi), Z=-0.045 sin(3 phi), eta=-0.9; first-order iota reference 0.418306910215178. Compare circular vacuum control iota=0. Use stellarator symmetry initially for cost/gauge removal; conclusions restricted to this class and basin.
- Freeze one nonzero radial axis Fourier coefficient and G0 to prevent drift to a circle or a collapsed axis; track eta, iota, axis torsion, coefficient norms and conditioning. Axis amplitude means the rotating Boozer-frame coefficient, not geometric cylindrical Fourier amplitude.
- Validate on an oversampled grid: P2's default 4*nf+3 phi points need not resolve the squared norm of cubic determinant terms. Compress residual by exact trigonometric projection to reduce linear algebra cost; verify norm/Jacobian against P2 before relying on it.
- M13 update changes the premise: latest NOTES reports a small cubic m=1 term (~8e-7 rho^3) as well as quartic content (~3e-5 rho^4). Third order is NOT established solved by those finite-radius optima.

## Evidence read
M1 accepted geometric reduction; M3/M10 numerical bifurcation facts apply to MHS nearly circular regular seeds, not vacuum. P2 saw apparent floors disappear after continuation. None supplies a vacuum second/third-order free-axis solution. Need directly solve and distinguish finite-nf truncation, optimiser stagnation, degeneration and a genuine resolved obstruction.

## Next
1. Implement memory-safe, projected vacuum residual and checkpointed solver.
2. Circular control and fixed nonplanar-axis first-order validation; then free-axis P3 nf5/7/9.
3. Continue P4 and P5, resolve Fourier tails and amplitude scaling as feasible.

## R1: controls and compressed solver
- `vacuum_tower.py`: SS vacuum constraints, checkpointed SciPy TRF, chunked AD Jacobian, exact Fourier projection. `method.md` explains support/parity and the exact circular control.
- `runs/validate_projection.txt`: N2..N5 norm and directional-Jacobian norm agree with raw P2 to <=4.5e-16; doubled-grid residual differs <=2.4e-15. Numerical TOOL validation.
- `runs/circular_control.txt`: exact circular toroidal-field controls N3/4/5 residual <=1.6e-15. Perturbed iota=.3 returns to |iota|<=1.7e-16 in one step, residual<=1.7e-15. This is the expected resonant, symmetric control, not a candidate.
- Running fixed QA-axis P2 nf9 (`qa_fixed_N2_nf9.*`) with B2 allowed phi-dependence, B1 fixed -.9, vacuum. Will compare iota with P2's pyQSC reference.

## R2: first attempts, degeneration, continuation changes
- Fixed QA axis P2 nf9 (`qa_fixed_N2_nf9.txt`, TRF 100 evals): iota=.4183068453 vs reference .4183069102 (6.5e-8), residual 2.8e-6, mostly high Fourier content. Top x2 norm grew to 11: do not use this as a high-quality second-order seed.
- Direct free-axis P3 nf5 with only radial amplitude and eta fixed collapses toward a planar axis/iota~1e-5, residual .0545. Failed basin, not an obstruction.
- First-order P2 nf5 with radial+vertical amplitudes fixed (.045,-.045), eta=-.9 gives F=1.08e-5 (tail above nf: 9.97e-6), iota=.4001, bounded coefficients. Subsequent full-weight P3 GN moves away from this basin and has only F=.0768 after 500 steps. No solution and no floor established.
- Added independent sigma-equation seed (source refs/near_axis_quasisymmetry.tex 245-256), more accurate periodic-spline arclength inversion, affine highest-order fiber initial solve, and row-weight homotopy on the newly added radial order. A weight changes the optimisation path, not its zero set; all reports retain the unweighted residual.
- `chain1.sh` running serially: fixed-axis first-order nf15 validation; P2 nf9 with both amplitudes pinned; then P3 nf9 with new-row weight .01. All logs/checkpoints in runs; timeouts 1200/1800 sec. One heavy process at a time.

## R3: bounded controls, numerical solver limits, literature seed
- `mild_N2_nf7.txt`: amplitude .015 in radial/vertical modes, eta=-.9, P2 vacuum residual 9.98e-11; resolved <=nf 1.42e-11 and tail 9.88e-11. iota=.0455161, max coefficient1.11. Valid first-order numerical control, not second-order QS.
- P3 from it with new-row weight .01 (`mild_N3_nf7_w01.txt`) reaches unweighted F=.12377 at 500 steps, iota=.04458, max coefficient7.26, still falling. No floor. The larger .045 branch with a tiny top-fiber cutoff produced huge gauge coefficients (up to 8e10); its P3 run was stopped and is rejected as a seed.
- Affine-fiber variable projection attempted in `reduced_vacuum.py`: direct nested AD exhausted the 3 GB limit (chunk8 and chunk1); Hessian-product version failed allocating compiler threads. Finite-difference audit of a hard SVD cutoff failed (20-60% derivative errors): rank/truncation sensitivity, NOT validated. Those runs were stopped. A smooth Tikhonov fiber version is prepared but not yet used as evidence.
- Better seed from local reference `refs/near_axis_quasisymmetry.tex`, Sec.5.2 (lines690-714): nfp2, R=1+.173 cos2phi+.0168 cos4phi+.00101 cos6phi; Z=.159 sin2phi+.0165 sin4phi+.000985 sin6phi; eta=.632, B2c=-.158, vacuum. Reference rounded iota=.424; our orientation gives negative sign.
- `lit_N2_nf9.txt`: fixed literature axis first-order tower, F=4.55e-6 (mostly truncation), iota=-.4237226, max coefficient1.43. Sigma-only estimate -.4237264. P3 nf9 running with radial mode .174495619564039 fixed, vertical and other axis coefficients free, G0/eta fixed.
- Solver safeguards: affine fiber seed cutoff >=1e-6, GN step norm <=2, explicit singular-value cutoff recorded per run. Regularization-induced stalls are not evidence of an obstruction.

## R4: literature branch continuation and resolution test (active)
- Literature P3 nf9, G0/radial amplitude fixed: GN600 F=1.49e-4; freeing eta and lowering cutoff then TRF400 gives F=1.0566e-4, iota=-.43655, eta=.6326, vertical amplitude=.15338, max coefficient11.9. Fourier tail >nf is 7.76e-5, comparable to resolved residual7.17e-5: not resolved, not a positive obstruction.
- Active: `lit_N3_nf13.*`, warm from `lit_N3_nf9_trf.pkl`, TRF1200 in 100-evaluation checkpoints, 3600s timeout. Extending beyond mission's initial nf5..9 because the measured tail is too large to interpret those resolutions. One heavy job only.
- The reduced hard-cutoff derivative audit also used relative FD steps on tiny coefficients; this can itself cause the reported errors. Changed to an absolute 1e-6 coefficient step and prepared smooth ridge projection. It still requires a fresh audit; no valid reduced-solver result yet.

## R5: terminal-order reduction (new promising angle)
- P3 nf13 reached F=2.69e-5 at 900 evaluations, tail3.76e-6, still creeping. Stopped after its next checkpoint to test a better-conditioned formulation; not a floor.
- `terminal_reduction.md` proves a smooth formal completion lemma: for QS through N-1, allow the terminal B_N to depend on phi, eliminate x_N using E1_(N-1) and E4_N, and retain only C_N=E2_N-(1/N)dtheta E1_(N-1) beyond the lower equations. The normal E4 map is onto by homogeneous-polynomial divergence. This removes the artificial finite-Fourier restriction on still-free terminal geometry.
- `TerminalTower` implements those necessary/sufficient smooth terminal conditions (not the original finite-nf P2 residual, and not QS through N). `verify_terminal.py` will audit cancellation and reconstruction at N2..5 before solving with it.
- `runs/verify_terminal.txt`: N2..5 terminal cancellation and explicit E1/E2/E4 reconstruction agree <=3e-15; circular controls <=8e-16. Written proof plus independent algebraic numerical audit complete. This is a formal-coefficient lemma, no analytic field or finite-Fourier equivalence claim.
- Next run: terminal N3 nf9 from the bounded literature P3 checkpoint, fixed G0/radial amplitude, other constants/axis free; checkpoint every40 evals. This tests whether top-order finite-Fourier conditioning caused the previous slow convergence.
- Terminal N3 nf9 (TRF500) now F=1.9543e-6, resolved1.09e-6/tail1.62e-6, iota=-.41972, eta=.6191, zsin=.1488, maxcoef1.47. New formulation materially improves the solve; not yet resolved or converged.
- `MALLOC_ARENA_MAX=2` avoids virtual-address exhaustion under the 3 GB cap (initial Terminal run failed in OpenBLAS allocation; same run with arena cap succeeds). Use it for subsequent heavy jobs; this does not change core/thread limits.
- Next serial chain: terminal N3 nf5,7 (500 evals each, from nf9 branch) and nf13 (1200 evals). Logs/checkpoints per step; no other heavy process. Then lift a resolved N3 state and test N4/N5.

## R6: important vacuum conditioning artifact and second-order progress
- Found/proved (`method.md`, last section): odd P_N^vac highest iota_(N-1) enters only as iota_(N-1)*dtheta(E1_0) in E3_N. It is undetermined on the constraint set. Early full P3 runs let iota2 grow to12688 (nf9),33917 (nf13), magnifying lower residuals. Their slow convergence is not evidence for an obstruction. Current mask/initialization/load fix this unused coefficient to0; when extending to even N it is newly free and starts0.
- Terminal P3 nf13 at400 evals: F=2.04e-8, low8.21e-9/tail1.87e-8, iota=-.41973, eta=.6188, zsin=.14884, maxcoef1.47. Still descending, regular nonplanar data. Chain3 remains active (1200 eval cap), then top lift and N4.
- nf5 and nf7 terminal runs (500 evals) are unfinished family descents, not comparable optima: F=1.58e-6 and3.54e-6 with different iota/eta. Do not interpret their nonmonotone values as resolution floors.
- Chain3 ended: terminal P3 nf13 F=1.8776e-8 after1200 evals (tail1.72e-8), regular data: iota=-.41812, eta=.6172, zsin=.14848, maxcoef1.47. No resolution floor: nf13 is >100x below the nf9 value, with tails still dominant.
- Next chain4: nf17 second-order refinement (300 evals), updated algebraic audit including the odd-transform identity, affine top lift to full P3 with bounded coefficients, then terminal P4 nf9 (third-order QS;1000 evals). All jobs serial under3GB with MALLOC_ARENA_MAX=2; checkpoints and logs in runs.

## R7: second-order vacuum control resolved to 4e-11 (numerical CLAIM)
- Terminal P3 nf17 at200 evaluations: F=4.3182e-11 (resolved1.17e-11/tail4.16e-11), compared with1.88e-8 atnf13 and1.95e-6 atnf9 on this continuation. iota=-.41810, eta=.6172, zsin=.14848, max coefficient1.47. Finite formal second-order control, not an exact field or a positive obstruction. Independent doubled-grid evaluation is planned after chain4.
- `terminal_reduction.md` now gives explicit N*C_N=sum_(a+b=N)[a D_a.x_btheta - b D_atheta.x_b], identifying third/fourth-order terminal compatibility, without claiming axis-only factorisation.
- Chain4 remains active: finish nf17, rerun terminal/odd-transform audits, affine top lift, then third-order terminal N4 nf9. Logs persist after every50/100 evaluations.

## R8: first third-order stationary point
- Chain4 ended. Terminal P3 nf17 final F=3.6228e-11. Repeated cancellation/reconstruction audit <=2.4e-15; odd-transform identity <=6.4e-16 with all other derivatives exactly zero numerically.
- `lift_lit_N3_nf17.txt`: bounded affine full-P3 lift has F=7.66e-8, norm17.95, high toroidal modes dominate. Affinity independently checked2.7e-15. It fixes the otherwise-undetermined iota2=0.
- Terminal P4 nf9 from that lift converged in16 evaluations: F=1.28009e-5, gradient infinity norm1.57e-14, iota=-.393885, eta=.7154, iota2=.37386, zsin=.15542, maxcoef1.67. Tail>nf3.20e-7, much smaller than resolved1.28e-5. This is a genuine stationary numerical residual, but resolution and basin tests remain. No obstruction theorem.
- Next chain5: independent doubled-grid N3 control audit, then P4 nf5/7/13 resolution tests from the same nf9 stationary branch. One serial heavy job, 1800s per run.

## R9: resolved third-order stationary residual (CLAIM)
- Terminal P4 stationary branch, fixed radial Boozer-frame axis amplitude .174495619564039 and G0=1.05484055, all other SS coefficients free:
  nf5 F=1.3168e-4; nf7 1.6312e-5; nf9 1.28008749e-5; nf13 1.2783e-5 (tail4.30e-9). Fits terminate in11-16 evaluations with gradient~1e-14. nf9->13 change0.14%; this is a resolved stationary residual, not yet certified a local minimum or universal obstruction.
- Independent doubled-grid evaluation (`validate_controls.txt`) agrees1.3e-15. Second-order control regularity: min section Jacobian1.05484055, min curvature .4744, torsion max1.717; |B| variation eta .6172.
- `function_count.md`: direct polynomial bookkeeping gives nominal vacuum balances +1,-1,-4 at second/third/fourth order. M10's balanced third-order assertion would need an extra identity not supplied there. Highest harmonic of C_N cancels exactly; profile constants are not phi functions. This is a count, not independence/nonexistence proof.
- Next: exact objective-Hessian audit at the N4 stationary point, amplitude scan, and N5 continuation. A nonzero N4 floor means a raw N5 floor cannot be labelled a pure fourth-order obstruction unless lower orders can be solved elsewhere.

## R10: positive exact-AD Hessian at the third-order minimum
- `audit_N4_nf13.txt`: N4 nf13,410 variables, gradient norm7.55e-14; AD objective Hessian minimum eigenvalue5.97e-8, maximum26896, no negative eigenvalues. Residual-Hessian symmetry error1.23e-18; directional finite differences agree1e-15..8e-14 absolute. Numerical evidence of a strict local minimum, not a rigorous interval proof. Saved Hessian archive excludes bulky J and is <2MB.
- Next chain6: nf17 stationary-point resolution check; nf13 amplitude continuation .1745->.14->.10 and .1745->.21->.25 at fixed G0; then full-P4 affine lift and fourth-order terminal N5 nf9/nf13. Each run at most3600s, sequential; logs checkpoint every50 evaluations. Raw N5 floors include any lower-order residual.
- Referee-facing count caveat: `function_count.md` is a nominal count, not a claim of independence at every vacuum solution. A balanced third-order exception would require an additional identity among the three C4 coefficients; none has been proved. The highest theta harmonic cancellation is exact and checked next.

## R11: amplitude continuation needs small steps
- N4 nf17 F agrees with nf13 (1.27826e-5), tail6.83e-11. At amplitude.14, nf13 stationary F=8.9494e-6, iota=-.26537, eta=.6933, zsin=.12522, maxcoef1.93.
- Jump .14->.10 left the local basin: after250 evals F=1.35e-4, still falling, eta=.46. Stopped chain6 during that solve (remaining upper-amplitude/N5 commands had not run). This is an unfinished competing branch, not a floor.
- Added `amplitude_scan.py`: reuse one compiled model, steps<=.005, halve failed steps, accept only stationary fits (gradient<=1e-10) with bounded step. Chain7 follows the known N4 branch down to.10 and up to.25, then lifts full P4 and runs terminal N5 nf9/13. All logs under runs, one heavy job; 3600s cap each.
- Small-step N4 amplitude continuation currently reaches a=.10316 with F=6.61e-6, iota=-.11613, eta=.5572, maxcoef4.12. Lower amplitude reduces the floor but forces shorter steps and growing higher-order coefficients; no zero. Chain7 remains active, fourth-order runs queued behind it.
- The amplitude continuation reaches a=.10178, F=6.405e-6, iota=-.10949, eta=.5451, maxcoef4.82, but repeated rejected steps cost100 evaluations each. Added a Gauss-Newton tangent predictor for the stationary branch. Stopped chain7 at its saved checkpoint; chain8 resumes from scan4_down_last, then runs the still-unstarted upper scan and N5 jobs.

## R12: fourth-order fits and completed third-order amplitude targets
- Chain8 ended. Predictor fixed continuation cost: at a=.10 N4 nf13 F=5.9726e-6, iota=-.10055, eta=.5274, maxcoef6.06. Upper branch: a=.21/.25 targets saved; at.25 F=1.2932e-5, iota=-.64493, eta=.6258, kappa_min.3405, maxcoef1.38. The floor turns downward again at large amplitude, so follow toward.30 before concluding.
- Terminal N5 at baseline a=.1744956: nf9 F=.0120750, grad5.3e-11, tail6.91e-4; nf13 F=.0116263, grad1.01e-8, tail8.89e-4. These are total stage-5 residuals and include lower-order violations; not a pure fourth-order obstruction. Coefficients bounded (max~2), x4 norm4.35->4.88, axis torsion max2.25->2.89. Resolution/regularity still need checking.
- Next chain9: N5 nf13 Hessian audit, N5 nf17 refinement, N5 nf5/7 resolution controls; N4 upper-branch nf17 refinement at a=.25 then amplitude continuation to.27,.30. Serial3GB jobs, timeouts<=3600s.

## R13: fourth-order Hessian and active higher-resolution run
- `audit_N5_nf13.txt`: total terminal N5 residual .0116263, gradient norm1.85e-8, exact-AD objective Hessian positive numerically (min7.91e-7, max3.88e5;615 variables), no negative modes. Directional residual-Hessian checks agree1e-12..3e-10. This is numerical local-minimum evidence; no interval certificate, and no pure fourth-order attribution.
- N5 nf17 active (795 variables,2620 compressed rows). Chain9 then checks nf5/7 and follows N4's upper amplitude branch to.30. All numerical states retain fixed G0 and nonzero radial axis amplitude.
- Fourth-order nf17 checkpoint50: F=.0108016, still descending (7% below nf13), so no resolved positive N5 floor. `regularity_provisional.jsonl`: x4 L2 norms nf9/13/17 =2.73/3.00/3.71; first phi derivative8.22/17.66/39.78; third derivative674/4266/11883; upper-half Fourier norm .367/.864/1.449. The added modes are being used strongly, not merely resolving a fixed smooth function. Axis third-derivative norm1.83/1.85/2.17 and tau_max2.25/2.89/4.04 also grow. Numerical trend only, not proof of an unbounded limit. Plan one further nf21 check with explicit regularity diagnostics.

## R14: upper-amplitude dip and fourth-order nf17 result
- N5 nf17 completed (137 evaluations): F~.010746, tail.001367, still below nf13 with increasing roughness. nf5/7 controls completed: F=.013081/.012374. No resolved fourth-order floor.
- N4 upper amplitude scan at nf17: F(.265)=5.0508e-6, F(.270)=5.8401e-6, then F(.2912)=6.4806e-5 with max coefficient9.68. Stopped the increasing branch at its saved checkpoint (chain9 session ended); no reason to spend increasingly tiny steps reaching.30. A local dip near.267 merits freeing the amplitude.
- Chain10, serial: N4 nf17 free-amplitude solve from.27; N5 nf21 refinement at the baseline fixed amplitude. Both have per-10-step checkpoints, 3600s caps, MALLOC_ARENA_MAX=2 and unchanged3GB limit. Then finite-resolution N5 amplitude checks and final audits/report. No full-field or nonexistence claim.
- Free-amplitude TRF trial stopped at a~.2697,F~5.6e-6: slow shallow-valley descent, not stationary. Replaced first chain10 step with `profile_minimize.py`: solve fixed-amplitude inner fits to gradient<=1e-10, find zero of the exact envelope gradient r.dR/da in [.265,.270]. This determines free-amplitude stationarity efficiently. N5 nf21 had not started when stopped.
- Profile solve reaches a=.26694856, F=4.63659597e-6, all-variable gradient~7.4e-14 including amplitude. Bounded regular geometry: max coefficient1.48, min curvature.295, section Jacobian1.054836, iota=-.69629, eta=.58237. This is stationary numerical evidence; free-amplitude Hessian and nf21 refinement still pending.
- N5 nf21 checkpoint37 F=.0097363, still descending and ~9% below nf17. Because this is a further material drop, extend once more to nf25 before interpreting the resolution trend. Added as first chain11 step (400 evals,3600s). N5 amplitude checks use nf9 and accepted gradient<=1e-8, explicitly an underresolved sensitivity test; default N4 continuation tolerance remains1e-10.

## R15: strengthened terminal lemma and nf25 continuation planned
- Extended `terminal_reduction.md`: if curvature is everywhere nonzero, B_N can be prescribed arbitrarily, including QS constants. After E1 sets tangent, E3 sets curvature-normal projection; the remaining binormal displacement solves E4 through an onto directional derivative on homogeneous polynomials. C_N remains the sole terminal condition. Complete written proof provided. This strengthens the smooth completion to full QS P_N; finite-nf equivalence is still NOT asserted.
- `verify_qs_completion.py` prepared for an independent pointwise coefficient/rank audit at N2..5. It is queued in chain12, after the heavy jobs. Existing first completion proof did not need nonzero curvature.
- N5 nf21 checkpoint75 F=.0093375, max coefficient2.46, still descending. Chain11 will follow to nf25, then audit the free-amplitude N4 Hessian, do nf9 N5 amplitude sensitivity, and refine N4 at nf21. `report_working.md` collects current evidence but is deliberately not the final result while runs remain active.
- N5 nf21 TRF stopped at checkpoint115 (F=.0091204), still descending, to accelerate with the audited exact objective Hessian. New `newton_refine.py` uses SciPy trust-exact with diagonal variable scaling, per-step checkpoints and the same AD Hessian formula. Chain10b first tests the known nf13 minimum for3 steps, then refines nf21 for30 steps. Chain11 now uses100 TRF evaluations then30 exact-Hessian steps at nf25. This is an optimizer change, not a new objective or modified equations.
- Exact-Hessian control leaves the nf13 minimum unchanged to displayed precision (no spurious improvement; residual-Hessian formula already independently audited). At nf21 it decreases the saved TRF residual .008964 ->.008938 within5 trust iterations; gradient still nonzero. Added small Hessian-vector batches for future runs to reduce Python/device-call overhead without changing the matrix.
- Exact-Hessian nf21 run ended at its30-iteration cap: F=.0088800, but raw gradient grows to.0936. This is a descending, nonstationary path, NOT a minimum. The Hessian method did not resolve the narrow valley efficiently. Retain its improved checkpoint and return to TRF for stationarity before treating nf21 as a resolution point. No heavy process remains from chain10b.
- `terminal_reduction.md` now gives the explicit complex theta-mode1/mode3 formulas for C5 (four real coefficient conditions) and a direct inequality ||R_terminal|| <= sqrt(2)||R_full P_N|| for any terminal extension. Formula proof is elementary Fourier substitution; `verify_fourier.py` independently checks the listed coefficients and vanishing highest mode to1.7e-14. No axis-only elimination/independence claim.
- Latest geometry audit (provisional nf21 checkpoint): nf9/13/17/21 x4 L2 norms2.725/3.001/4.020/5.304; first derivative8.216/17.658/48.046/91.824; third derivative674/4266/14611/42713. Mean toroidal mode .97/1.72/4.59/7.39. Axis max torsion2.25/2.89/4.18/6.11. These are coordinate-geometry diagnostics, not an invariant singularity theorem. Final diagnostics will replace provisional values.

## R16: fourth-order nf21 stationary fit
- TRF from the exact-Hessian checkpoint settled after143 evaluations: F=.0082654, tail>21=.001434, gradient infinity4.08e-10, status3. iota=-.3991172, eta=.71399, zsin=.15787, max coefficient2.83. This is a materially lower stationary fit than nf17 (.010746), not a resolved positive floor.
- Chain10c/11 has moved to N5 nf25. Remaining serial commands: free-amplitude N4 Hessian, nf9 N5 amplitudes.14/.21, N4 free-amplitude nf21. Chain12 will audit the high-resolution N5 Hessians, terminal proofs and doubled angular grids, then collect final data/plots.
- Minor historical metadata correction: the original `newton_refine.py` nfev field counted checkpoints, not function calls. Its DONE record gives the correct trust-region iteration count (30). Changed future metadata to iteration; no main selected TRF result is affected. The exact-Hessian trial remains explicitly nonstationary.
- N5 nf25 checkpoint91: F=.0069675, still descending. Provisional checkpoint65 x4 L2=5.225, first derivative95.67, third derivative52912, mean mode7.79, torsion max7.86: growth relative to nf21 is milder than the earlier nf13->21 change. Do not extrapolate unboundedness from the earlier trend; assess stationarity and resolution after this solve.
- The milder early nf25 spectrum was temporary. By checkpoint137, x4 L2=6.282, d1=144.58, d3=116922, mean mode10.216, upper-half norm fraction.599, axis torsion8.112. At nf21 final:5.358,93.76,42228,7.626,.538,5.962. Thus the descent again strongly populates newly available modes. At150 evaluations F=.0068783 but gradient.000945, still nonstationary; second TRF segment active. Further resolution alone is not producing a stable smooth formal expansion in this basin.
- Stopped nf25 TRF after >200 evaluations with essentially unchanged residual/coefficients since~160, rather than continue at gtol1e-14. Chain11b restarts the saved checkpoint for an explicit raw gradient<=1e-8 check (60 eval cap), comparable to the prior nf13/nf17 stationarity scale. Then resumes the still-unstarted N4 Hessian, N5 amplitude scans and N4 nf21 tasks. No simultaneous heavy jobs.

## R17: fourth-order nf25 is stationary; final checks active
- Explicit restart terminates immediately by gtol: N5 nf25 F=.0068783, raw gradient infinity5.15e-11, status1, one function evaluation. The prior fit was already stationary; its gtol1e-14 had prolonged roundoff-level iterations. Final state is saved in term_lit_N5_nf25.pkl and term_lit_N5_nf25_settle.txt.
- Resolution5..25 thus gives a sequence of decreasing stationary fits, with substantial high-mode coordinate growth. No resolved fourth-order floor and no regular smooth-limit claim. Further unbounded-nf descent alone would not identify a pure fourth-order obstruction while this basin's third-order residual is nonzero. Finish the scheduled independent audits and amplitude sensitivity, then report the lane's negative/unresolved outcome and exact reduction results.
