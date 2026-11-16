# M27 notes: the finite statements (P_G), (U), (S), (R*) by structure

**Status (16 Nov 15:45, FINAL for this session):**
- **PROVED (theorem.md Lemma F; exact symbolic identities + hand induction + exact check on the nonlinear equations +
  independent confirmation by M25's engine; regression `lemmaF_check.sh`, log runs/lemmaF_check.txt: all OK):** unique
  continuation at an axis-type point: if (k,h,a,g) solve M25's levels 1 and 3 near x0 with a(x0) = 0, k(x0) g(x0) != 0 and
  s, U vanish to 2nd order at x0, then s = U = 0 identically.
- **Theorem A (proved implication):** M24's Theorem 1 (elliptic axis; more generally W != 0 at the crossing) follows from ONE
  pointwise statement (AX) at the axis crossing; (P_G), (U), (S) are not needed for it.
  (AX) = (i) s(x0) = 0; (ii-a) then U(x0) = 0; (ii-b) then s'(x0) = U'(x0) = 0  (nominal stage 10; adapted variables s_j, n_j, a_j).
- (AX) evidence, all mod p (CLAIM):
  slices: (i) 30 triples x 2 primes + guard locus s0 = -2h0; (ii) 13 pairs + 8 guard points, incl. special values;
  independent (chi,u) model: (ii-a) on 3 second jets.
  PARAMETRIC: **(ii-b) is decided for ALL (h0, g0), g0 != 0, at 65521 and 32009** (generic part at stage 9; loci h0 = 0,
  8h0+g0 = 0, C3 = 0 at stage 9; line 16h0+g0 = 0 at stage 10; guard points on slices).
  (ii-a): NOT decided parametrically: reduced system generated locally (ax9_post.py: 25 conditions, 11 variables, guards
  g0, h0, 8h0+g0); msolve exceeds the lane's 3 GB even on a one-parameter line (g0 = 6: all three targets, also with
  -m 3000 -u 20 -l 44). Cluster job AXP2. (i): cluster, M25's job AX / AXP1.
- Not achieved: a characteristic-zero certificate for any part of (AX) (exact-Q attempts on one slice did not finish:
  runs/xuQ_rab.txt); (P_G), (U), (S), (R*), (S0) as statements about arbitrary lines; the degenerate crossing W = 0.
- Other: (U), (S) decided by levels 1, 3 alone at nominal stage 11 (slices); umbilic hidden condition C8 exact (32799 terms;
  corrects M25's remark); no self-similar line solution with s != 0; complex locus 4h^2+k^2 = 0 explained; (L13) alone does
  NOT give (AX) (non-symmetric formal jets of the level<=3 system exist at the axis point through stage 13).

**RESUME HERE:** (1) read the bulletin for the cluster answers: AXP2 (three targets, expected [1]; nr2 first; then add nr2
to the systems of the other two targets), M25's AX or AXP1 (part (i)); AXPA is obsolete (decided locally); AXA / AXL1 / AXL2
are superseded. Record the answers in result.md Sec. 4 and theorem.md Sec. 4. If all are [1] at two primes, (AX) holds mod p
off the guards; then run the guard loci of (ii-a) (h0 = 0: `ax9_post.py --h0 0`; 8h0+g0 = 0: `--g0 '*-8'`) and of (i)
(h0 = 0, s0 = -2h0, see cluster/README.md); a one-parameter line needs more than 3 GB in msolve, so these are cluster jobs
too. (2) Characteristic zero for (AX): plan in result.md Sec. 4 (evaluate M25's exact generators at the adapted jets over
Q(i); (ii-b) is small); for a single slice a multi-modular lift as in swarm/X29/modular_bezout.py (2 min, 1 GB per prime in
the (chi,u) model at stage 10). (3) Not covered by Theorem A: a crossing with W = 0 (degenerate axis), the local theorem
without an axis point, (R*), (S0).
Tools: ax9_post.py (best parametric generator), ax8_lazy.py (sub-cases at stage 9), ax1_run.sh / ax_sweep.sh (slices),
fx*.py + lemmaF_check.sh (Lemma F). msolve only via msrun.sh from the plain shell, Singular via sgrun.sh (both with an RSS
watchdog); kill processes by PID or with a bracket pattern (pgrep -f "nam[e]"), never by a pattern that matches other lanes
or the calling shell. Trick that saved a cluster job: once a target is known to be in the radical, add it to the ideal
before running the next target.

## Plan / ideas
- Flat-metric form (hand, not machine-checked here; cf. M20 Lemma 1): coordinates (psi, t, chi) with u = d_t + d_chi, B = F d_chi,
  g = dchi^2/F + nu dt^2 + 2P dpsi dt + E dpsi^2, E nu - P^2 = 1/F, F = F(psi, chi - t); E is equivalent to flatness of g.
  Strain = (1/2) u(q) for the leaf metric q. On l (t = chi = 0): dpsi/dx = -a, nu = a^2/b^2, E = 1/a^2, P = 0.
  W = 0 on l <=> F_tautau(psi, 0) = 0.
- Orbit-space form: on W != 0 the system is: (G dG - H dF)/W is closed (= d psi); H, W functions of (F, G^2);
  psi(F, G^2) = psi_0(F) + psi_1(F) G^2 + ..., W = 1/(2 psi_1) on l, psi_0'(F) = -a/(2 k b^2). At an elliptic axis psi has a
  non-degenerate minimum at (F_0, 0) in the (F, G)-plane.
- Zero strain on l: osculating Killing fields K_x (anti-invariant, 4-dim space), dK_x/dx = omega'(x) x (q - p_x);
  (S) <=> K_x constant. In complex form: m := u_c on l, c_1 = (1 - i a)/m, U = c_1 m''; zero-strain line data = (m(x), a(x));
  symmetric <=> m affine, with a(x) a FREE function. pi := m'/m: symmetric <=> pi' = -pi^2.
- Complex exceptional locus: see Status 2.
- Level-set form (M20 Lemmas 3, 4): on {chi = 0} the strain k (trace-free) satisfies Codazzi div k = A, Gauss (quadratic),
  and N divdiv h + div(h grad N) = 0 (h = 2Nk); k is sigma-odd, so zero strain on l means k = 0 on the curve l of the surface.
- An exceptional solution of a branch is an orbit of the reduced (dilation-quotient) flow X inside the variety Z of all
  conditions; if dim Z_L <= 0 at some stage the only candidates are fixed points = self-similar solutions (Status 3).

## Log
- 09:30 start; reading.
- 10:00 m27lib.py (drivers on M25's engine, outputs in M27/runs). e1_s0_complex.py: zero-strain slice at the COMPLEX locus
  h0 = +-i/2 (4h^2+k^2 = 0), a0 = 20, g0 = 29, p = 65521: U_re, U_im still in the radical at nominal stage 9.
- 10:05 Hand: G_10 (coefficient of w in G) = -(1/4) conj(Q) c_1^2 conj(c_1), Q := lambda^2 - 4 lambda lambdabar - 2 lambdabar^2
  + lambda' + 2 lambdabar' - 24 gammabar_3 = 2g(a+i). Helicoid ODE (M24 Lemma ODE) in complex form:
  lambda' = lambda^2 (3 lambdabar - lambda)/(lambda + lambdabar); (lambda - 3 lambdabar)(3 lambda - lambdabar) = -4(k^2 + 4h^2).
- 10:10 u2_umb_slice.py: umbilic slice reproduces M25 (3 conds at nominal stage 7, 8 at 8, 22 at 9; unit at 9).
- 10:15 u3_umb_dim.py: umbilic slice with LEVELS <= 3 ONLY: solution set in (k1,k2,g1) of dimension 2, 1, 0 at nominal stages
  8, 9, 10 and EMPTY at stage 11 (4 slices x {65521, 32009}: runs/sweep_ml3.txt). u4_C8.py (exact over Q, 1 s): Delta (96 terms
  times a^2 k^2), k3 = Nk/Delta (806 terms), g2 = Ng/Delta (483), g3 = N3r/(s g a^2 k^3 Delta) (1850); C8 := numerator of
  g3 - X(g2) = Delta_core * (irreducible, 32799 terms, degree 46; degrees k1 13, k2 5, g0 17, g1 8, a0 29, s0 8). runs/umb_C8.pkl.
- 10:20 s2_s0a.py (M25's slice_s0a with levels <= 3): zero strain, U_re != 0: conditions on (k1,u1,k2): 1 at stage 8 (252 terms),
  3 at 9, 8 at 10, 13 at 11; UNIT at nominal stage 11 (slice (6,20,29), 65521). Guards met: k1 + c, a quartic, k1 u1 + c u1 + c'.
  The unreduced levels<=3 system at stage 11 (10 variables) needs > 2.6 GB in msolve (no answer in 100 s).
- 10:25 Self-similar ansatz (ss1_selfsimilar.py, ss2_solve.py): lambda = Lam/x, gamma_m = Gam_m/x^(m-1); the 18 generators of
  actual stage <= 9 become polynomials in the constants. With guard k g a (1+a^2) s != 0: UNIT mod 65521 already with the
  generators of actual stage <= 7 (16 equations); with stage <= 6 (levels 1, 3) not unit (fixed points of the generic flow
  exist); without the strain guard: not unit (symmetric self-similar solutions).
- 10:30 msolve under `swarm/sw run` dies with rc -11 on larger inputs (hard ulimit -v); msrun.sh runs it from the shell.
- 10:40 ax1_axis_orders.py / ax1_run.sh: axis-type point a0 = 0, s0 = 0, (h0,g0) = (3,5), p = 65521, all levels, nominal stage 10:
  conditions consistent (3-element basis) and s_1, s_2, s_3, U_re,0..3, U_im,0..3 ALL in the radical. With levels <= 3 only at
  stage 9: none of them in the radical (stages 10-12 running).
- 10:50 IDEA: Fuchsian analysis at the axis crossing. fx1_fuchs.py (rational background, j symbolic), fx2_fuchs_sym.py
  (h0, g0, j and all a_i symbolic), fx3_check.py (exact check on the nonlinear equations, j = 2,3,4,6,7), fx4_remainder.py
  (orders of the nonlinear remainder), fx5_h0zero.py (case h(x0) = 0), fx6_symmetric_identity.py (the symmetric family
  (a(x) free, m affine, s = 0) satisfies R1, T11, D11 identically: exact). Result: Lemma F, Theorem A (theorem.md).
- 11:00 ax1 slices: (AX) second part on (1,6), (-1,-6), (2,10), (5,-3) at 65521 and 32009 and (3,5) at 65521, nominal
  stage 10: s_1..s_6, U_0..U_5 all in the radical; at stage 9 none (runs/ax_slices_L10.txt). Levels <= 3 alone force
  nothing at stages 9, 10 (the start needs level 5).
- 11:35 ax2_par.py --h0 sym --g0 5 --s0 0: generated in 40 min (stage 9 slow): 26 conditions (<= 3038 terms), variables
  (h0,k1,h1,k2,h3,g1,g2,g4,g5,gd), only guard h0; inputs runs/ax2h_L10_*.ms.
- 11:50 Lemma F confirmed by M25's pointwise engine (independent code path), adapted variables, LEVELS <= 3 only, start (H_2)
  imposed (ax3_adapted.py --maxlevel 3 --start2 1): (h0,g0) = (1,6): the ideal at nominal stage L = 9, 10, 11 is the linear
  ideal (s_2..s_(L-4), n_4..n_(L-3)); (0,5) [h(x0) = 0]: (s_2..s_(L-5), nr_4..nr_(L-3), ni_4..ni_(L-4), s_(L-4) + (L-3) ni_(L-3)),
  exactly the relation 2 sig_1 = -(j+2) n_i of the proof before its last step.
- 11:55 Parametric (AX) attempts, local: M25's variables with h symbolic (ax2_par.py; generation 40 min): msolve > 3 GB after
  177 s (killed). Adapted variables (ax4_adapted_par.py): (h0,g0) symbolic generated in 40 s (55 conditions <= 9030 terms,
  degree <= 15, 26 variables, 4.1 MB): cluster job AXA (cluster/README.md, ASK posted 11:50). s symbolic at (1,6): msolve
  2.4 GB after 217 s, stopped (M25 has this line in its variables). Linear elimination with parameter-only pivots
  (--elim 1; guards 8h0+g0, h0, ...) reduces a slice to 8 variables (a2..a6; s1, nr2, nr3), 24 conditions (<= 384 terms),
  but with (h0,g0) symbolic the substitutions exceed 2 GB at stage 8 (stopped).
- 12:00 ax_sweep.sh running: both parts of (AX) on 10 slices incl. special values (h0 = 0, 16h0+g0 = 0, 8h0+g0 = 0, g0 = 4h0),
  two primes -> runs/ax_sweep.txt.
- 12:10 ax8_lazy.py (lean adapted engine: jets built lazily per stage, linear elimination of s_j, n_j with parameter-only
  pivots = guards). Numeric slice (1,6): general part (ii): 8 variables (a2..a6; s1, nr2, nr3), 24 conditions, all targets [1]
  in 2 s. SUB-CASE (ii-b) [s(x0) = 0 AND U(x0) = 0, i.e. n2 = 0]: after elimination ONE unknown s2 (sigma_2; n_3 = c s2,
  s1 = 0), every condition = s2 * (cofactor): stage 8: s2 (a2 - alpha - beta s2).
- 12:15 (ii-b) with (h0, g0) BOTH SYMBOLIC, nominal stage 9, p = 65521: Rabinowitsch s2: UNIT (22 s) on the complement of the
  guards g0, h0, 16 h0 + g0, 8 h0 + g0, C3 := 192 h0^3 - 72 h0^2 g0 - 17 h0 g0^2 - g0 (coefficients reconstructed from F_p).
  Stage 10 with two symbolic parameters: FLINT out of memory at 3 GB. Guard loci at stage 9 (one parameter each):
  h0 = 0 (g0 symbolic): all targets identically 0 after elimination: OK. 8 h0 + g0 = 0: all targets UNIT (sub-guards h0 = +-24920).
  16 h0 + g0 = 0: NOT decided at stage 9 (unknowns s1, s2 left; non-unit): needs stage 10 on that line (slice (1,-16): OK at 10).
  C3 = 0: to do (--keep nr3 --on C).
  So mod p: s(x0) = 0 and U(x0) = 0 force (H_2) of Lemma F for generic (h0, g0) already at nominal stage 9.
- 12:20 Cluster ASK: AXL2 / AXL1 (ax8_lazy.py with 64-128 GB) replace AXA. ORCH (11:54): AXA submitted at both primes; M25's AX
  guards: g0, 2h0+s0, h0, s0. Slices on the guard locus s0 = -2 h0: 4 x 2 primes unit (runs/ax_sweep.txt).
- 12:25 (ii-b) cubic locus C3 = 0 ((h0,g0) symbolic + equation, `ax8_lazy.py --L 9 --n2zero 1 --keep nr3 --on C`): all targets
  UNIT. The lazy engine at stage 10 dies at 3 GB even with ONE symbolic parameter (s0-line at (1,6); line g0 = -16 h0).
- 12:30 ax9_post.py (generate without elimination, then eliminate inside the conditions, fraction-free): numeric slice OK
  (targets [1]); (h0,g0) symbolic at stage 10: running, < 0.6 GB, max terms ~33k, decreasing (runs/ax9hg_L10_gen.txt).
  ORCH 12:20: AXL2 / AXL1 submitted (160G generators) at both primes, AXA kept.
- 12:40 ax9_post.py with (h0,g0) symbolic, stage 10, part (ii): done in 633 s (< 0.6 GB): 25 conditions (402 - 23198 terms,
  degree <= 30) in (h0,g0,a2..a6,s1,nr2,nr3), guards g0, h0, 8h0+g0; 6.3 MB inputs (not committed: > 2 MB; regenerate).
  msolve not attempted locally at this size (the 9-variable locus system below already needs > 2 GB). ASK posted: AXP2, AXP1.
- 12:45 (ii-b) on the line 16h0+g0 = 0 at stage 10 (ax9_post.py --n2zero 1 --g0 '*-16': 14 s; 28 conditions <= 1142 terms,
  unknowns s1, s2; guards h0, h0 = +-31174): msolve > 2 GB after 136 s; retry with 3 GB running (runs/ax9A_L10_msolve.txt);
  cluster job AXPA.
- 12:50 (ii-b) generic part also at p = 32009: [1] (8 s), same guards. Cross-check: X29's exact-Q exclusion (0,1,1,2,1) =
  (h,g,s) = (1,-2,3/2): the engine gives unit at stage 10, non-unit at stage 9.
- 12:55 (ii-b) on the line 16h0+g0 = 0, stage 10, p = 65521 (ax9_post.py --n2zero 1 --g0 '*-16'): target s1: [1] (149 s, 2.3 GB);
  target s2: msolve killed at 3.1 GB after 2 h 8 min (no answer): cluster job AXPA. (A blocking wait on this run cost two hours.)
- 13:00 axb_loci.sh 32009 (runs/axb_loci.txt): generic [1]; h0 = 0: all targets identically zero; 8h0+g0 = 0: [1]; C3 = 0: [1].
- 14:50 After the two-hour gap: axb_loci.sh was stuck on an msolve that ignored SIGTERM (msrun.sh now uses timeout -k 10);
  killed. Guard points of (ii-b) on the lines 8h0+g0 = 0 and 16h0+g0 = 0 (h0 = +-24920, +-31174 mod 65521): (ii) decided on
  the four slices (ax_sweep.txt). xu_point_s0.py (copy of M22's point_s0.py, (chi,u) jet model, no line conditions):
  alpha_y, alpha_z in the radical at stage 10 on three axis-type zero-strain second jets (two primes), not at stage 9
  (runs/xu_point_s0.txt): independent confirmation of (AX)(ii-a) on slices. Bulletin: no cluster answers yet (14:47).
- 14:55 ORCH (14:49): AXP2 / AXP1 / AXPA submitted at both primes, AXA cancelled, AXL kept as fallback; none of the axis-point
  jobs had started (cluster busy; limits 8.5 h; maintenance 17 Nov 00:00-21:00). Lemma F table asserted by machine
  (fx7_assert.py: ALL OK; lemmaF_check.sh runs every check). One-parameter line g0 = 6 of part (ii) (ax9_post.py --g0 6: 93 s,
  28 conditions <= 3300 terms, 10 variables, guards h0, 8h0+6, 16h0+6): msolve on the target nr2 exceeds 3 GB after 244 s:
  parametric (ii-a) is a cluster matter. s-line (1,6,s0) of part (i) with ax9_post.py --s0 sym: generated (124 s; guards
  s0 and four values of s0), msolve running with the 3 GB cap (runs/ax9s_L10_msolve.txt).
- 14:55 xu_exactQ.py: exact-Q check of (AX)(ii-a) in the (chi,u) jet model at the second jet (0,1,1,-2,2), stage 10
  (39 equations, 9 variables; Singular std over Q, then powers of alpha in the ideal and lifts; verify mode checks the
  identities with python-flint): Singular running since 14:50 (runs/xuQ.sing -> runs/xuQ.out).
- 15:05 s-line (1,6,s0) of part (i) in the reduced adapted form: msolve killed at 3.1 GB after 311 s (M25 did the s-line at
  (3,5) in its own variables in 191 s / 650 MB: for part (i) M25's job AX is the better formulation; AXP1 may need much memory).
  So locally: parametric (ii-b) done; parametric (ii-a) and (i) only through the cluster.
- 15:10 (ii-b) on the line 16h0+g0 = 0, stage 10, p = 65521: with the proved relation s1 = 0 added, target s2: [1] in 2 s.
  Same at 32009 and the guard points at 32009: running (runs/ax9Aq_L10_msolve.txt, runs/ax_sweep.txt).
- 15:10 Line 16h0+g0 = 0 at 32009: s1 [1] (150 s), s2 [1] with s1 = 0; guard points at 32009 (h0 = +-2299 on that line,
  +-3293 on 8h0+g0 = 0): slices decided. (ii-b) is complete at BOTH primes for all (h0, g0), g0 != 0.
- 15:20 lemmaF_check.sh (all machine checks of Lemma F) rerun as a regression: log runs/lemmaF_check.txt. fx3_check.py now
  skips the void entry (negative power of X) at j = 2.
- 15:25 lemmaF_check.sh: complete regression, every line OK (runs/lemmaF_check.txt). Sub-guard points of (ii-b) identified:
  they are the points where the lines 8h0+g0 = 0, 16h0+g0 = 0 meet C3 = 0 (h0^2 = 1/40, h0^2 = 1/188).
- 15:30 Exact-Q attempt on one slice of (ii-a) in the (chi,u) model, second jet (0,1,1,-2,2), stage 10: Singular std over Q
  of the ideal: nothing after 38 min / 1.6 GB (stopped); Rabinowitsch form (xu_exactQ.py rab; sgrun.sh): std over Q nothing
  after 397 s, slimgb above 0.45 - 0.7 GB after 2 - 3 min. Mod p the Rabinowitsch system is 1 in 2 s (Singular, 32003) and
  lift(J, 1) at p = 2147483629 takes 117 s / 1 GB (74850 terms, identity confirmed). NOT certified over Q (runs/xuQ_rab.txt).
- 15:45 One-parameter line g0 = 6 of part (ii) again (ax9_post.py --g0 6: 97 s; guards h0, 8h0+6, 16h0+6), msolve with a
  2.8 GB cap: target s1 first: killed after 196 s; target nr2 with -m 3000 -u 20 -l 44: killed after 160 s; target nr3
  first: killed after 112 s (runs/ax9g6_L10_msolve.txt). So no order of the targets fits in 3 GB: cluster.
  Structure seen on the slice (1,6) at stage 10 (24 conditions in a2..a6, s1, nr2, nr3): the conditions are genuinely
  nonlinear in nr2 (degrees 6 - 12), linear in the top a_j of their stage (a3 at stage 8; a4, a5 at stage 9; a4, a5, a6
  at stage 10), so on a non-symmetric branch the a_j would be determined (as for the level <= 3 system).
  cluster/README.md: "Update 15:30" (AXPA obsolete; order of the wanted jobs). Scratch inputs removed (regenerable).
- 15:50 Privacy fix: seven committed generator logs in runs/ contained the absolute path of the repository (a home path);
  stripped to repository-relative paths, and the generators now print relative paths (m27lib.relp). Earlier commits of this
  lane still contain those lines (history is the orchestrator's); the cluster jobs submitted at 14:49 will print absolute
  cluster paths in their logs (note in cluster/README.md).
