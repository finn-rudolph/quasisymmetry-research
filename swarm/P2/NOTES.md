# P2 notes (global nonexistence)

Status (11-13 07:40, end of fourth session; final report sent): identities proved (`identities.md`); near-axis solver `nae.py` validated
at order 2; obstruction-function experiments running (see "In progress"); referee work done for C3, C1, C6,
C2 step 1, P1 Theorem A (accepted; logic and Lemma S checked by hand, rigid_rank.py rerun). Runs last ~20 min: sync every 10 min, save solutions to pickles.

## Done
- `identities.md` (proved, short proofs): normal form (N): with the flux label fixed so that L_u B^flat = 0,
  J = -p'(psi) u - C'(psi) B, B x u = grad psi, u.B = C(psi); starred Shared facts (L_u B^flat = (C'-D)dp,
  S B = (C'-D) grad p/2, D = (CT)'/T) are correct. u-orbits are closed where |B| varies on the surface, period
  constant in the normalised label. Regular axis forces M = 1 (free circle action). Lagrangian form:
  x(psi,s,t), x_s = u, x_t = B, with x_t.x_t = B^2(psi,t), x_t.x_s = C(psi), x_t.x_psi = W(psi,t),
  W_t = d_psi B^2 + p', det = 1. Strain components: S_11 = -(B^2/2|grad psi|^2) u.grad|u|^2, etc.
  Hyperbolic-plane picture (loop of quotient metrics, speed 2|S|).
- Failed attempts recorded in `identities.md` I5: no identity of differential order <= 2 in u gives a sign
  (Maxwell stress, Bochner, d^2 det g_s, Gauss-Codazzi on one surface, zero count of S on tori/discs).

## In progress: near-axis tower with unknown axis (`nae.py`)
- Problem P_N: Boozer coordinates (r,th,ph), psi = r^2/2, Cartesian unknowns x_n(th,ph) in the frame rotating
  with phi about z (axisymmetric = phi-independent coefficients), field periods nfp, equations E1..E5 in the
  docstring of `nae.py`; solver `gn_solve` = Levenberg-Marquardt through the SVD (rank-deficiency safe).
- VALIDATED (`val2.py qa 8`): fixed axis R = 1 + 0.045 cos 3phi, z = -0.045 sin 3phi, etabar = -0.9 gives
  iota0 = 0.418307004 against pyQSC 0.418306910 (difference = Fourier truncation at nf = 8). Checks E1-E4 to
  order 2 incl. the sigma equation. E5 and orders 3, 4 are checked only by the existence of axisymmetric
  solutions with residual -> 1e-10 (weak). QH case (`val2.py qh 8`) not run yet.
- `run_tower.py` (free axis, QS): unconstrained solves of P_2, P_3 crawl towards axisymmetry (residual 1e-9
  at non-axisymmetry 4e-3, then 5e-10 at 2e-4), like the jet searches in the report.
- `obstruction.py` / `obs2.py`: F_N(eps; nf) = min residual of P_N with one axis Fourier coefficient frozen
  at eps (cos(nfp phi) mode, radial component, rotating frame), free axis otherwise.
  nfp 3, eps 0.03, 80 iterations each, not fully converged (`obs_nfp3_e03.txt`), nf = 3, 5, 7:
    N=2: 2.8e-5, 1.1e-8, 6.0e-12   (clean exponential decay: non-axisymmetric P_2 solutions exist)
    N=3: 4.5e-6, 2.9e-7, 1.5e-8    (decays by ~17 per two modes; floor not reached, if any)
    N=4: 5.4e-5, 3.0e-6, 5.7e-7    (decay slowing: 18, then 5)
  nfp 2, eps 0.1 (`obs_nfp2_e10.txt`, 150 its, running): N=2 nf=3: 1.5e-6; N=3 nf=3: 1.1e-5.
  Caveat (C5 warning): p'(0) is free and drifts small in P_2 (1e-3); rerun with p'(0) frozen (7th argument).
- CORRECTION (23:30) of my 22:36 bulletin CLAIM: the truncation P_N does NOT contain the full order-N
  quasisymmetry. The functions X_20, Y_20 (and so the B_20 = const constraint on the axis) are fixed only by
  order-3 equations. Evidence: nullity of the Jacobian at P_2 solutions grows by 3 functions of phi per
  resolution step (2 axis functions + 1 dangling), i.e. P_2 does not constrain the axis at all. So
  F_2 -> 0 is trivial; "second-order QS with B_20 exactly constant" (Landreman-Sengupta) is my P_3, and
  true third-order QS (Garren-Boozer count -1) is my P_4.
- nfp 2, eps 0.1 (`obs_nfp2_e10.txt`, 150 its each, conv10 = residual ratio over last 10 its), nf = 3, 5, 7:
    N=2: 1.5e-6, 1.3e-10, 9.2e-14 (zero);  nullity 20 (nf 5), 34 (nf 7)
    N=3: 1.1e-5, 5.0e-7, 7.9e-9 (still decaying, not converged; nullity(1e-6) 25, 35: >= 2 functions)
         => second-order QS with B_20 const exists for a function family of axes (numerical, consistent with
         the Garren-Boozer count +1).
    N=4: 8.9e-5, 1.3e-6, (nf 7 crashed: 3 GB memory cap in jacfwd)    <- the decisive order, OPEN
  Solver convergence is poor (conv10 0.93-0.99): improve (search over damping, chunked Jacobian) before
  trusting any floor.
- LINEARISED TOWER AT AN AXISYMMETRIC SOLUTION (`linax.py`, 23:40; numerical, SV gaps 1e-15 vs 1e-3):
  seed = axisymmetric P_N solution with iota0 = 0.158, p'(0) = 0.3, I2 = 0.2, etabar = -0.7, B2c = 0.15,
  B2s = 0.05 (up-down asymmetric), G0 frozen (scale). Dimension of the projection of ker J(P_N) onto axis
  perturbations of toroidal mode n (n = 2, 3): P_2: 4 (= 2 functions, axis unconstrained), P_3: 2 (= 1
  function; second-order QS, GB count +1), P_4: 0 (rigid; third-order QS, GB count -1).
  So the obstruction first bites at third order, linearly. Slopes c_N(n) = min |J dz| with the frozen axis
  coefficient = 1 are being computed (`linax.txt`).
- JUNK ATTRACTOR found and removed: without fixing the scale the solver collapses the axis to a point
  (G0 -> 0, x_0 -> 0, residual 1e-15). G0 is now frozen in `linax.py` and `obs2.py`. Runs before 23:35
  (`obs_nfp3_e03.txt`, `obs_nfp2_e10.txt`) did not freeze G0; their N >= 3 numbers are upper bounds only.
- Solver: `gn_solve` now searches over the damping each step and builds the Jacobian in chunks (memory).
- Running: `obs2.py 2 0.05 4 3,5,7 60 c` -> `obs_c_nfp2_e05.txt` (G0 frozen).
- 23:55 results, written up in `near_axis.md` (read that file first):
  * linear slopes at the generic axisymmetric seed (`linax.txt`): N=4 slope 0.47, 0.58, 2.2, 3.6 for n = 2, 3,
    4, 6; N = 2, 3 slopes 1e-14..1e-11. Third-order QS is linearly rigid at this seed. N = 5 axisymmetric solve
    stalled at 1e-2 (unresolved).
  * non-linear F_N, nfp 2, eps 0.05, G0 frozen (`obs_c_nfp2_e05.txt`): N=3: 1.2e-4, 4.7e-7 (nf 3, 5);
    N=4: 3.2e-4, 2.9e-4, 1.7e-4 for nf 3, 5, 7 (floor-like, still creeping; N=3 nf=7: 3.8e-6 unconverged). With G0 free and eps 0.1 the N=4 values were 8.9e-5,
    1.3e-6. P_4 is UNDECIDED.
  * the near-solutions are strongly 3D in the order >= 2 coefficients (phi-dependent part 2-4x the
    phi-independent part) although the axis is only 5-10 % non-circular: not perturbations of an axisymmetric
    solution; linear slope at the nearest axisymmetric seed is 0.14-0.19 (`seedslope.py`).
  * mechanism: about a dozen free constants cancel the lowest Fourier modes of the single third-order
    obstruction function, so F_4 is exponentially small without any exact solution. A truncated tower can
    disprove existence (persistent floor) but not prove it.
- Do not name a script `inspect.py` (it shadows the standard library and breaks numpy for every run).
- Heuristic count (free functions of phi minus QS conditions, cumulative): order 0: +1, order 1: +2,
  order 2: +1, order 3: -1, order 4: -4 (free: boundary harmonics m=1 | m=0,2 | m=n+1; conditions: n+1 per
  order). Matches Garren-Boozer. So P_2 should have a 1-function family and P_3 should be overdetermined by
  one function; the numerics must show a floor in F_3 if this is right. Not yet seen: open.
- On the axis: S = 0 there iff kappa and sigma are constant (then tau const from the sigma equation), i.e.
  S|axis = 0 iff the axis is a helix with a constant ellipse in the Frenet frame (closed: circle). Proof:
  normal block of grad u on the axis is l' tau J + M' M^-1 with M = [[eta/kappa, 0],[sigma kappa/eta,
  kappa/eta]], symmetric part zero iff M^T M constant.

- 07:30 (13 Nov): `resume.py` results, eps 0.05, nfp 2, scale fixed, nf = 7: N=4: 1.7e-4 -> 1.5e-6 after 200
  more iterations (then creeping); N=3: 3.8e-6 -> 4.0e-9. So the "floor" 2-3e-4 at order 4 was slow
  convergence. NO floor at third order down to 1.5e-6. Running now (background chain): N=4 nf=5 (8 rounds,
  `resume_c_N4_nf5.txt`), N=4 nf=9 (12 rounds, `resume_c_N4_nf9.txt`), N=3 nf=9 (`resume_c_N3_nf9.txt`).
  Restart commands: `swarm/sw run P2 swarm/P2/resume.py swarm/P2/sol_c_N4_nf9.pkl 2 9 12` (pickles are
  updated in place after every round of 25 iterations; `padto.py` pads a pickle to a larger nf).
  Free constants in P_4: about 20 (B_1..B_4 coefficients, G, I, iota, p' series); one function of conditions
  = 2nf+1 numbers; so a floor, if any, should appear only for nf >= 10 or so.

- 07:50: N=4 nf=5 continued: 2.9e-4 -> 1.25e-6 after 200 iterations and STILL falling (factor 4 per 25 its).
  So no floor at third order is established at any nf; all earlier "floor" readings were slow convergence.
  `resmodes.py` (toroidal Fourier split of the residual): no clear obstruction in resolved modes.
  Background chains queued (they append to the files; last line = best value so far):
  chain 1: N=4 nf=9 (12 rounds) -> `resume_c_N4_nf9.txt`, then N=3 nf=9 -> `resume_c_N3_nf9.txt`;
  chain 2 (after chain 1): N=4 nf=5 (16 rounds), N=4 nf=7 (16 rounds).
  DECISION RULE for the next reader: if F_4 at nf = 5, 7, 9 converges to the same positive number, third
  order is obstructed for this axis family (floor); if it keeps falling with nf like F_3 (4.7e-7, 4e-9 at
  nf 5, 7), third-order QS with a non-circular axis exists numerically and the test must move to P_5
  (needs the P_5 axisymmetric stall fixed first).

- 07:40: N=4 nf=9 (from the nf=7 point): 1.46e-6 -> 1.10e-6 after 50 its, creeping; suggestive of a floor
  ~1e-6 but not established. Chains keep running and append to `resume_c_N4_nf*.txt`.

- AFTER THE FINAL REPORT (chain 1 ended): eps 0.05, nfp 2, scale fixed:
    P_3: 4.7e-7 (nf 5), 4.0e-9 (nf 7), 4.3e-11 (nf 9)   -> zero, factor 100 per two modes
    P_4: <=1.3e-6 (nf 5), 1.5e-6 (nf 7), 7.6e-7 (nf 9)  -> flat: floor near 1e-6 (not fully converged)
  Clearest evidence so far that third-order QS is obstructed for this non-circular axis family while
  second-order QS is solvable. Chain 2 (N=4 nf=5, nf=7, 16 rounds each) appends to `resume_c_N4_nf*.txt`.
  Next: eps = 0.1 and 0.02 with the scale fixed (does the floor scale like a power of eps?), nf = 11.

- CORRECTION (13 Nov, afternoon): "chain 2" never ran. Its wait loop (`until ! pgrep -f resume.py`) matched
  its own command line and hung for 6 h; both hung loops were stopped. The N=4 values at nf = 5 (1.25e-6,
  still falling) and nf = 7 (1.46e-6) are therefore the 8-round values, not 24-round values. The two
  continuations were relaunched directly (16 rounds each, appending to `resume_c_N4_nf5.txt` and
  `resume_c_N4_nf7.txt`). Never wait with `pgrep -f <name>` inside a command line that contains <name>.

## Lemmas written (`lemma_ellipse.md`, 00:10)
- Lemma R (proved): C != 0, u = xi_psi on each compact flux torus with xi_psi Killing and C^1 in psi
  => xi_psi independent of psi (eta = d xi/d psi is tangent to T_psi by div u = 0 and perpendicular to B by
  S B = 0; a Killing field tangent to a torus is a multiple of xi_psi; eta.B = lambda C = 0).
- Lemma E (proved, incl. degenerate cases): if every u-orbit is an ellipse traversed harmonically in the
  u-time (degree-1 trigonometric curve), the orbits are coaxial circles and the equilibrium is axisymmetric.
  Degree K: top mode a = x_K obeys a_t.a_t = a.a_t = a_t.a_psi = 0 => a = A(psi,t) nu_0(psi) + beta(psi) e_3(psi);
  the remaining mode equations are not analysed (C5: degree 2 dead numerically).

## Dead ends
- See `identities.md` I5.

## Next steps
1. (done) referee C1, C2 step 1, C3, C6, P1 Theorem A. Not refereed: C2 steps 2-4, C1 order-4 series, C7 lemmas.
2. Converge `obstruction.py` (more iterations, nf up to 9-11, eps 0.03 and 0.1, nfp 2 and 3): does F_3, F_4
   decay with nf (solutions) or saturate (obstruction, then fit F ~ eps^k)?
3. Nullity of the Jacobian of P_N at converged solutions (dimension of the solution set).

# SECOND INSTANCE (started 11-13 07:35). Everything above is the first instance's record.

## Plan (07:40)
- Third-order question: stop running the same LM chains. New angle = bifurcation analysis. Count: after 2nd
  order ONE complex axis amplitude per toroidal mode n survives (linax: dim 2); 3rd order adds 2 function
  conditions => 2 complex (4 real) conditions on the SEED CONSTANTS for a mode-n kernel. An axisymmetric P_4
  seed has ~20 free constants, so bifurcation seeds (linear kernel at integer n, nonzero axis component)
  should form a codim-4 family. The first instance tested 3 seeds only. `bif.py` solves the bordered system
  {R(z0)=0, J_n(z0)v=0, v_axis=1} for (seed z0, kernel vector v) directly.
- If such seeds exist: third order is NOT linearly rigid everywhere; the nonlinear branch then needs one
  complex solvability condition per harmonic 2n, 3n, .. against finitely many constants, so F_4(eps) ~ eps^j
  with j large: explains residuals 1e-6 "neither converging nor growing"; test by eps-scaling on the branch.
- Referee: I take C7 toroidal_seed_rigidity.md and C1 zero_axis_rigidity.md (if time); rest left to P1.

## 08:10 bifurcation-seed search at P_4 (third-order QS): counts measured, no seed found
- `cok.py 4 2` (generic axisymmetric seed of linax): mode-n linearisation of P_4 has 110 real unknowns, rank 108
  (structural kernel 2 = one complex dangling function, zero axis component), and adding mode-n B
  perturbations raises the rank to 110: QS COKERNEL = 1 COMPLEX FUNCTION at P_4, 0 at P_2, P_3. (numerical
  ranks, gap clean.) This is the Garren-Boozer -1 with the axis unknown.
- Manifold of axisymmetric P_4 solutions with G0 and p'(0) frozen: dimension k = 21 (tangent space of R0 = 0;
  includes the z-translation gauge and constants P_4 leaves dangling).
- Extra mode-n kernel (bifurcation) = 2 complex = 4 real conditions on the seed: confirmed (`bif3.py`:
  derivative of the Lyapunov-Schmidt reduced matrix along the seed manifold has rank exactly 4).
- Searches for a zero from the generic seed: `bif.py` (bordered LM) stalls at 0.13; `bif2.py` (variable
  projection on slope) and `bif3.py` (Newton on the reduced matrix) both run away to degenerate seeds
  (iota0 -> 0.005, coefficients -> 1e2, kernel vector concentrated in x_4 with zero axis part). No
  bifurcation seed with O(1) constants found from this start. NOT a proof that none exists (one start).
- Consequence of the count for the non-linear runs: unknowns beyond 2nd order = one function + k constants,
  conditions = 2 functions; in Fourier 2nf + k unknowns against 4nf + 2 equations: UNDERDETERMINED for
  nf <= (k-2)/2 ~ 9. So the 3rd-order residuals at nf = 5, 7, 9 cannot show a floor whatever the truth is.
  At 4th order (P_5; cumulative count -4) the system is overdetermined from nf ~ 3 on: the test must be
  done there. Needs the P_5 axisymmetric stall fixed. Doing that next.
- The first instance's nf=5 near-solution (eps 0.05) is stellarator-symmetric with all coefficients O(1)
  (|x_n| = 1.0, 1.6, 0.6, 0.85, 0.56; B consts <= 0.75): not junk.

## 08:35 P_5 stall fixed; overdetermination measured at orders 3, 4, 5
- The axisymmetric P_5 "stall at 1e-2" was over-constraint/slow LM in linax.py (it froze B_1, p'0, I2, B2c, B2s
  at P_5). With only G0 and p'(0) frozen the axisymmetric solve converges: P_5 1.6e-15 (8 its), P_6 2.5e-15
  (`p5ax.py`; seeds saved `axi_N5.pkl`, `axi_N6.pkl`). No bug at orders 5, 6 as far as this shows.
- Dimension of the axisymmetric solution manifold (G0, p'0 frozen; incl. z-translation and dangling top-order
  constants): P_4: 21, P_5: 28, P_6: 31.
- QS cokernel of the mode-n linearisation (`cok.py`, `cok2.py`; = rank gained when mode-n perturbations of the
  B_k are allowed), in complex functions per toroidal mode: P_2: 0, P_3: 0, P_4: 1, P_5: 4, P_6: 8.
  This is exactly the Garren-Boozer cumulative count -1, -4, -8 (orders 3, 4, 5), now measured with the axis
  unknown. Structural kernel: one dangling complex function at every N (zero axis part).
  Axis slopes at these seeds: P_5: 0.61 (n=2), 1.36 (n=3); P_6: 0.58 (n=2).
- Non-linear count in Fourier (nf modes, general class): third order 2nf+21 unknowns vs 2(2nf+1) equations
  (underdetermined up to nf = 9); fourth order (P_5) (2nf+1)+28 unknowns vs 5(2nf+1): overdetermined from
  nf = 4; fifth order (P_6) 1 function + 31 vs 9 functions: overdetermined from nf = 2.
- Running: `obs5.py` P_5 from the P_4 near-solution (eps 0.05, nfp 2), nf = 3 -> `obs5_N5_nf3.txt`,
  pickle `sol_d_N5_nf3.pkl`. Then nf = 5, and eps-scaling (argument f of obs5.py).
- 08:40: first instance's chain 1 finished its N=4 nf=9 part: F_4(nf=9) = 1.46e-6 -> 7.55e-7 after 300
  iterations, still creeping 3 % per 25 its (`resume_c_N4_nf9.txt`). By the count above this number cannot
  decide anything. The remaining queued chains of the first instance (N=3 nf=9; reruns of N=4 nf=5, 7) are
  still running (I was not permitted to stop them); they share my two cores, so the P_5 runs are slow.
- (Clock correction: the times 08:10-08:40 written above by the second instance are ~25 min fast; real time
  of this line is 08:14.) Write-up of the counts: `near_axis2.md`. First instance's N=3 nf=9 continuation:
  F_3 = 3.95e-9 -> 4.4e-11 at nf = 9: second-order residual decays 4.7e-7, 4e-9, 4.4e-11 (nf 5, 7, 9).
- `obs6.py` = `obs5.py` with a single JIT compilation (gn_solve recompiles at every call, which is most of
  the "2 min per 25 its" of resume.py). Running: P_5, nfp 2, eps 0.05, p'(0) frozen at 0.143, nf = 5, from the
  P_4 nf=5 near-solution -> `obs6_N5_nf5.txt`, `sol_e_N5_nf5.pkl`; and nf = 3 with p'(0) free
  (`obs5_N5_nf3.txt`: 0.89 -> 3.1e-3 after 50 its, p'(0) drifting down 0.149 -> 0.067).
- 08:22 queued after the running P_5 nf=5 job (chain in background, outputs `obs6_N5_nf5_f2.txt` [eps 0.1],
  `obs6_N5_nf5_f05.txt` [eps 0.025], `obs6_N5_nf7.txt` [nf 7]): amplitude scaling and resolution check of the
  fourth-order residual. Restart by hand: `swarm/sw run P2 swarm/P2/obs6.py <in.pkl> 2 <nf> 5 <iters> <out.pkl> <f> 1`.
- `kerdang.py`: the structural kernel of the mode-n linearisation sits entirely in the top block x_N. The
  smallest non-structural singular value falls like n^-4..-5 (P_5: 4.8e-3, 1.8e-5, 2.1e-8 at n = 2, 8, 32;
  largest 11, 30, 110): the truncated system is a high-index DAE in phi, badly conditioned at high toroidal
  modes. This, not the physics, is why the LM runs crawl at nf = 7, 9.

## 12:45 status of the fourth-order (P_5) runs (machine was suspended 08:25-12:34; jobs survived)
- All runs start from the first instance's third-order near-solution (`sol_c_N4_nf5.pkl`, F_4 = 1.25e-6,
  eps = 0.05, nfp 2), padded to P_5. Not converged; values so far:
    nf=3, p'(0) free   (`obs5_N5_nf3.txt`, gn_solve):  0.89 -> 4.6e-3 (25 its) -> 5.5e-4 (175 its), still falling
                        15 % per 25 its; constants drift far: iota0 0.25 -> 0.149, p'(0) 0.149 -> 0.059,
                        nonax 0.69 -> 1.19. Count at nf=3 is borderline (not overdetermined); killed by timeout.
    nf=5, p'(0) frozen (`obs6_N5_nf5.txt`, gn loop):   8.6e-3, 5.1e-3, 4.1e-3 after 25, 50, 75 its (running)
    nf=4, p'(0) frozen (`obs7_N5_nf4.txt`, scipy trf): 1.7e-3 after 40 evaluations (running)
  For comparison the third-order residual at the starting point is 1e-6: the third-order near-solution does
  NOT continue to fourth order in its neighbourhood (first Gauss-Newton steps leave the residual at 5e-3 and
  the minimiser then travels). Whether the minimiser finds another point with small residual (as happened at
  third order after 260 iterations) is OPEN; these runs need ~2 h more CPU each.
- `obs7.py` = same problem with scipy least_squares (trf, x_scale='jac'); somewhat better per step.
- Queued behind the nf=5 job: eps 0.1 and 0.025 (`obs6_N5_nf5_f2.txt`, `obs6_N5_nf5_f05.txt`) and nf=7
  (`obs6_N5_nf7.txt`). They may have been lost in the suspend; restart by hand if the files stay empty.
- DECISION RULE for fourth order (replaces the first instance's rule): the count says a floor must show at
  nf >= 4. If F_5 at nf = 4, 5, 7 converges to a common positive value F*, and F*(eps) scales like a power of
  eps (runs with f = 0.5, 2), fourth-order quasisymmetry is obstructed on this branch. If instead F_5 keeps
  falling like e^(-c nf) at nf = 5, 7, 9, there is a genuine fourth-order solution family and the claim of
  overdetermination (cokernel 4 functions) is contradicted non-linearly: that would be the real news.
- Not done: Lemma E for trigonometric degree K >= 2. Top-mode analysis (by hand, not written up as a proof):
  if the top coefficient a = c_K has a_t != 0 and a.a != 0 then, after a rigid motion, a = A(psi,t)(e_x+i e_y)
  + beta(psi) e_z with constant frame; then W = x_1 - i x_2 has frequencies -(K-1)..K with W_K = 2A,
  W_-(K-1) = gamma(psi) = gamma_0 beta^((K-1)/K), h_(K-1) = -((K-1) conj(gamma)/(K beta)) A + eta(psi).
  The descent to lower modes branches into many cases (beta = 0, a_t = 0); no slick argument found.
- Idea not completed (near-axis analogue of P1's Theorem A): for a solution z(phi) of P_N, v = d_phi z solves
  the linearisation at z with unchanged constants; where the linearisation has only the dangling kernel, z
  is axisymmetric in x_0..x_(N-1). Obstacle: the operator is a high-index DAE (singular values ~ n^-5), so
  injectivity is not an open condition in any obvious norm; true at fixed Fourier truncation only.

## 12:58 where a floor can be SEEN: amplitude scaling of the count (heuristic)
- Harmonic j (toroidal mode j*nfp) of any obstruction function is O(eps^j) when the frozen axis mode is eps.
  The constants cancel the lowest harmonics; the floor is the first harmonic they cannot reach:
  third order: j* ~ 10 (general) => floor ~ eps^10 ~ 1e-13 at eps = 0.05: INVISIBLE in any run so far;
  fourth order (P_5): stellarator-symmetric class 5 functions x (nf+1/2) vs 1 function + ~14 constants,
  j* ~ 4 => floor ~ C eps^4 ~ 6e-6 C at eps 0.05, 1e-4 C at eps 0.1;
  fifth order (P_6): 9 functions vs 1 + ~15 constants, j* ~ 2 => floor ~ C eps^2 ~ 2.5e-3 C at eps 0.05.
  So the cheapest decisive experiment is P_6 at nf = 2..4 with eps = 0.025, 0.05, 0.1: a floor that is
  nf-independent and scales like eps^2..3. P_5 needs eps >= 0.1 to be clear.
- scipy trf does much better than the gn loop: P_5 nf=4: 1.7e-3 (40 evals), 3.5e-4 (80 evals), constants
  staying at the third-order near-solution (iota0 0.254). gn loop nf=5: 2.6e-3 after 100 its.
- Started (chain, trf): P_6 nf=3 from the current P_5 iterate -> `obs7_N6_nf3.txt` / `sol_g_N6_nf3.pkl`; then
  the same with f = 2 and f = 0.5 (`obs7_N6_nf3_f2.txt`, `_f05.txt`), then nf = 4 (`obs7_N6_nf4.txt`).
  Any small residual must be checked for degeneracy (constants O(1), nonax, iota0 not -> 0).

## 13:15 FIRST CONVERGED FOURTH-ORDER VALUE
- P_5, nfp 2, eps = 0.05 (axis mode frozen), G0 and p'(0) = 0.143 frozen, nf = 4, scipy trf from the third-order
  near-solution: F_5 = 1.74e-3, 3.51e-4, 2.569e-4, 2.556e-4 after 40, 80, 120, 160 evaluations: CONVERGED to a
  local minimum 2.56e-4 with the constants where they were (iota0 0.254, eta -0.72, nonax 0.50); saved copy
  `sol_f_N5_nf4_conv.pkl`. Third-order residual of the same configuration family: 1.25e-6 (nf=5, unconverged).
  This is a local minimum of the least squares, at one resolution. To call it an obstruction it must (a) stay
  near 2.5e-4 at nf = 5, 6 (if it drops by the factor ~10 per mode seen at second order it is truncation
  error), (b) scale like a power of eps.
- Started: (a) `obs7_N5_nf5.txt` (nf = 5 from the converged nf=4 point, segments of 30 evals), then
  (b) `obs7_N5_nf4_f2.txt` (eps 0.1) and `obs7_N5_nf4_f05.txt` (eps 0.025). P_6 chain continues
  (`obs7_N6_nf3.txt`: 7.1e-3 after 40 evals).

## 13:22 where the residual lives (`resmodes2.py`): the separating diagnostic
  rms residual per toroidal harmonic j (mode j*nfp), all equations, evaluated on a fine phi grid:
    P_5 converged point, nf=4 (F 2.56e-4):  j=0..4: 1e-6 4e-5 2e-4 1e-4 3e-5 | j=5..: 3e-5 8e-6 1e-6 5e-8 2e-10
    P_4 near-solution,  nf=5 (F 1.25e-6):  j=0..5: 7e-9 4e-9 3e-8 2e-7 4e-7 8e-7 | j=6..: 8e-7 2e-7 5e-9 6e-10
  Fourth order: the residual sits in RESOLVED low harmonics (j = 2, 3), where the unknowns have Fourier freedom
  and still cannot cancel it; the unresolved tail is 8x smaller. That is what an obstruction looks like.
  Third order: the residual rises towards the truncation edge (j = 4..6) and is as large outside as inside:
  truncation error of an underdetermined problem, as the count says.
  So: third-order QS with a non-circular axis is NOT obstructed at any resolution reached (and cannot be, by
  the count, below nf ~ 10); fourth-order QS is obstructed on this branch at the level 2.6e-4 for eps = 0.05
  (numerical; one branch, one eps, nf = 4; nf = 5 and the eps-scaling are running).

## 13:32 RESULT (second instance): fourth-order floor confirmed at two resolutions
- P_5, eps 0.05, nfp 2, G0 and p'(0) frozen, trf: nf=4: 2.556e-4 (converged); nf=5: 2.105e-4 (converged, same
  value after 30 and 60 evals; `obs7_N5_nf5.txt`, `sol_f_N5_nf5.pkl`). Residual dominated by resolved harmonic
  j=2 (2e-4) at both resolutions. P_6 nf=3: 7.13e-3, 6.93e-3, 6.70e-3 (`obs7_N6_nf3.txt`, not fully converged).
  Table and reading: `near_axis2.md` section 4.
- STATUS of the third-order question: third order itself cannot be decided by residuals at nf <= 9 (count,
  section 2) and need not be: the same configurations fail at fourth order with a resolution-independent
  residual in resolved modes. The near-axis tower gives no evidence for existence. Evidence level: numerical.
- Jobs still running in the background when this instance stopped (they write to these files; last line =
  latest value): `obs7_N6_nf3.txt` (P_6 nf=3, then `obs7_N6_nf3_f2.txt`, `_f05.txt`, `obs7_N6_nf4.txt`),
  `obs7_N5_nf5.txt` (then `obs7_N5_nf4_f2.txt` eps 0.1 and `obs7_N5_nf4_f05.txt` eps 0.025),
  `obs6_N5_nf5.txt` (old gn loop, superseded), `obs7_N5_nf4.txt` (converged, idle iterations), and the first
  instance's queued reruns of N=4 nf=5, 7. Restart by hand:
  `swarm/sw run P2 swarm/P2/obs7.py <in.pkl> <nfp> <nf> <N> <segments> <out.pkl> <f> 1 40`.
## Next steps (for a third instance)
1. Read the eps-scaling files: F_5(eps = 0.025, 0.05, 0.1) at nf=4 should follow a power law (obstruction);
   check each minimum with `resmodes2.py` (residual in resolved harmonics) and that constants stay O(1).
2. Other branches: repeat from different third-order near-solutions (nfp 3, eps 0.03: `sol_b_*`; non-symmetric
   seeds) to see whether the fourth-order floor is generic; minimise the floor over the branch family.
3. Analytic: the third-order bifurcation condition (4 real conditions on the axisymmetric seed) and its
   fourth-order analogue (10 conditions) explicitly; decide whether bifurcation seeds exist (`bif3.py` ran
   away to iota0 -> 0 from one start).
4. A solver that eliminates order by order (pyQSC style) instead of least squares on the DAE, for nf >= 10.
