# M27 notes: the finite statements (P_G), (U), (S), (R*) by structure

**Status (16 Nov 11:40):**
- **PROVED (theorem.md Lemma F; exact symbolic identities + hand argument + check on the nonlinear equations):** unique
  continuation at an axis-type point. If (k,h,a,g) solve M25's levels 1 and 3 (R1, T11, D11) near x0 with a(x0) = 0,
  k(x0) g(x0) != 0, and s, U vanish to 2nd order at x0, then s = U = 0 identically. Indicial factors are universal
  ((j-2)(j-1)j(j+1)(j+2)), no parameter resonances, no condition on h(x0), a'(x0).
- **Theorem A (proved implication):** Theorem 1 of M24 (elliptic axis) follows from ONE pointwise statement at the axis
  crossing: (AX) = "at an axis-type second jet with W != 0, nominal stage 10 forces s = s' = 0, U = U' = 0 at the point".
  (P_G), (U), (S) are not needed for Theorem 1. (AX): 3 parameters (h,g,s) for s = 0, then 2 parameters (h,g).
- (AX) evidence (CLAIM, mod p): s = 0 forced (M25: slices, one s-line); given s = 0 all of s_1..s_6, U_0..U_5 in the radical
  at stage 10 on 5 slices (4 at two primes). Parametric runs: in progress (ax2_par.py; h symbolic generated).
- Other findings (CLAIMs unless said): (U), (S) decided by levels 1, 3 alone at nominal stage 11 (slices); umbilic hidden
  condition C8 exact (32799 terms; corrects M25's remark); no self-similar solution with s != 0; complex locus explained.

**RESUME HERE:** (1) run msolve (msrun.sh, plain shell) on runs/ax2h_L10_*.ms (h symbolic, g0 = 5, s0 = 0; targets s1, Ure0,
Uim0, Ure1, Uim1 expected UNIT); then g symbolic, then both ((h,g)-plane), then s symbolic (AX first assertion), cluster
job if too big; (2) result.md; (3) Theorem 2 side: W = 0 at the crossing ((R*), (S0)) not covered by Theorem A;
(4) exact Q certificate for (AX) if feasible. NOTE: ax2_par.py with h symbolic took 40 min (stage 9): run it in the
background. msolve only via swarm/M27/msrun.sh from the plain shell. Never pkill by a pattern that matches other lanes.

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
  8, 9, 10 and EMPTY at stage 11 (8 slices x {65521, 32009}: runs/sweep_ml3.txt). u4_C8.py (exact over Q, 1 s): Delta (96 terms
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
