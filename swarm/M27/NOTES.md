# M27 notes: the finite statements (P_G), (U), (S), (R*) by structure

**Status (16 Nov 10:50):** structural findings so far (all mod-p statements are CLAIMs on slices):
1. (U) and (S) are decided by the normal levels 1 and 3 ALONE (the five explicit ODEs E1, T11, D11 of M25), at nominal
   stage 11 (umbilic: 8 slices x 2 primes; zero strain, non-symmetric sub-branch: 1 slice). Mechanism (umbilic, exact over Q):
   level 3 determines g'', k''' AND g''' algebraically on the phase space (k,k',k'',g,g',a,s), so g''' = X(g'') is a
   compatibility condition C8 (irreducible, 32799 terms, u4_C8.py); M25's remark "levels 1,3 give a flow without condition
   on the umbilic line" is not correct. Same mechanism on the zero-strain branch (h'' and h''' both determined).
2. The complex locus 4h^2+k^2 = 0 is (lambda - 3 lambdabar)(3 lambda - lambdabar) = 0: where the helicoid ODE
   lambda' = lambda^2 (3 lambdabar - lambda)/(lambda + lambdabar) has lambda' = 0 or lambdabar' = 0; it is not exceptional
   for (S) at W != 0 (one slice). Along a real line it would force |c_1| constant, i.e. k = 0.
3. Self-similar line solutions (k, h ~ 1/x, g ~ 1/x^2, a const): none with s a g k != 0 (mod 65521, all four constants as
   unknowns, generators of actual stage <= 7; ss1/ss2).
4. AXIS POINT (a = 0): at nominal stage 10 with s(x0) = 0 the pointwise conditions force ALL tested Taylor coefficients of
   s and U at x0 to vanish (s_1..s_3, U_0..U_3; (h,g) = (3,5), p = 65521; ax1_axis_orders.py). Idea being pursued:
   Fuchsian analysis of the line ODE system at the axis crossing (induction on the x-order), which would replace
   (P_G)+(U)+(S) in Theorem 1 by pointwise statements at the axis point (2-3 parameters).

**RESUME HERE:** (a) finish the axis-point experiments (ax1_run.sh, levels <= 3 vs all levels, stages 9-12);
(b) Fuchsian / indicial analysis at a = 0 of the linearised line system on symmetric backgrounds (variables (pi, a; s, U),
pi = m'/m with m = u_c on l; symmetric iff pi' = -pi^2 and s = 0); (c) exact Q certificate for the self-similar statement;
(d) W = 0 branch ((R*), (S0)). NOTE: run msolve via swarm/M27/msrun.sh from the plain shell (not inside `swarm/sw run`:
rc -11 on larger inputs). Never use pkill with a pattern that can match other lanes (msolve!).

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
