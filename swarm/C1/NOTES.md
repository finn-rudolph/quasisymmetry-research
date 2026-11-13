# C1 notes (zero-field axis, closed poloidal field lines)

## Final summary (11-12 23:55, lane closed: negative)

No candidate. The zero-field-axis lane is excluded for analytic fields; what follows is the list of results.

| # | Result | Evidence | File |
|---|---|---|---|
| R1 | Resonant QS with closed lines is isodynamic: MHS, p' != 0, all lines closed, B constant on each line => B^2 = I(psi)/T(psi), I = oint B.dl, T = oint dl/B = -dI/dp. (C3 proved the same independently.) | proved by hand (item 1 below) | NOTES.md item 1 |
| R2 | With all lines closed and the symmetry transverse to B the QS notions split: (W) symmetry-field triple = triple product = "same B profile on every loop" (C, D only constant along lines); (B) Boozer form = (W) + C = C(p); (S) one-system = (B) + D = D(p). | by hand | zero_axis_rigidity.md sec. 0 |
| R3 | Example of (W) only: Salat-Kaiser straight ellipses with constant eccentricity and arbitrary twist alpha(z): exact, no continuous Euclidean symmetry, B varies on surfaces, C = -2 alpha'(p0-p), D = 2 alpha'. Periodic cylinder, NOT a torus, NOT Boozer-QS. | symbolic identity (with a control case) | sk_weak_qs.py |
| R4 | Zero-field-axis lemma (below). | symbolic + by hand | zero_axis_rigidity.md, nae.py, run3.py, run4sym.txt, run4_r5.txt, run_circ.py |
| R5 | Kernel lemma: the order-n operator A_n is injective for every n >= 2 and every eccentricity a != 1 (a = 1: kernel = theta-shift, removed by the gauge). | proved by hand | zero_axis_rigidity.md sec. 4 |
| R6 | Degenerate axis (B = O(r^m), m >= 2): m odd, leading cross-section circular; QS forces constant curvature, Boozer form constant torsion. | CLAIM: leading order by hand; first order symbolic in a local axisymmetric model whose validity for a general axis is assumed | NOTES.md item 7, degenerate_axis_check.py |
| R7 | No flat (W)-deformations of an axisymmetric purely poloidal solution at the LINEAR level. | heuristic, by hand, not checked | NOTES.md item 9 |
| R8 | Regular axis, closed toroidal lines, transverse symmetry: (B) dead at first order (kappa = 0); (W) survives first order with curvature ~ dB0/dl. | by hand, not checked by code | NOTES.md item 10 |

Zero-field-axis lemma (R4), exact hypotheses and status.
- Hypotheses: MHS equilibrium near a closed curve Gamma; B = 0 on Gamma with injective normal derivative
  (nondegenerate elliptic axis, p has a nondegenerate transversal maximum); nested pressure tori; all field lines
  closed poloidal loops; quasisymmetry in the WEAKEST sense (W) (hence also (B), (S)); curvature of Gamma not
  identically zero.
- Conclusions: (i) C^6 suffices: Gamma is a round circle and the cross-section ellipse is fixed in its frame.
  (ii) smooth: every Taylor jet of (B,p) on Gamma is axisymmetric. (iii) analytic: (B,p) is axisymmetric.
- What is exact: orders 2, 3 symbolic for all eccentricities; order 4 symbolic in a = A1/A2 for a != 1 with
  a^2 = 5 rerun separately (a^2 = 1/5 follows by exchanging the two axes of the ellipse, not rerun); a = 1 symbolic.
  Kernel lemma by hand. Bookkeeping cross-checked (check_series.py; order4_post.py for five numeric ellipses;
  m = 1 of degenerate_axis_check.py reproduces E3c1 = -K1/2 from the Grad-Shafranov equation).
- What is quoted, not re-proved: existence of the closed-line coordinates as a formal power series in
  (r cos theta, r sin theta) (Poincare-Dulac normal form about a curve of zeros with linear part (0, +-i omega)).
- Posted as LEMMA; a referee should treat it as "computer-algebra proof with one quoted normal-form step".
  For (B)/(S) and lines not closed (B.t = O(r^2), ergodic surfaces) the conclusion follows already at order 2 by
  the same equations (by hand, code check abandoned) and is C2's lemma (swarm/C2/proof_axis_rigidity.md).

Open, and the first step for someone resuming.
1. Smooth non-analytic zero-field axis: flat deviations from axisymmetry are not excluded. First step: show the
   nonlinear (W) system is of finite type in r (item 9 does the linearisation by hand); or, off the axis where
   C != 0, apply P1's Theorem A.
2. Zero shear without a zero-field axis (all lines closed, D or C varying from line to line; shell or regular
   axis): handed to C3; my first-order statement is R8.
3. Can the cylinder examples (R3 and twisted stacks of homogeneous planar Euler flows) close into a torus?
   Not with a nondegenerate zero-field axis (order-4 obstruction is local, C^6). Open only for a degenerate axis
   beyond first order (R6) and for shells whose axis is not in the domain. First step: Eulerian series about a
   degenerate circular axis (the closed-line coordinates are not power series there).

Reusable: nae.py (order-by-order solver in closed-line coordinates, exact), run4.py A1 A2 (numeric ellipse, 8 s).

---

Status (11-12 23:50): near-axis expansion done to order 4: generic elliptical zero-field axis + weak QS forces
circular axis and axisymmetric series. Checking loopholes (circular cross-section, resonances).

## Framework (closed-line flux coordinates; generalises GLT's B = X_theta)
X(rho,theta,zeta), theta = 2pi-periodic field-line time angle, B = lam * X_theta, p = p(rho),
E = |X_theta|^2, g_ij = X_i.X_j, Jac = det(X_rho,X_theta,X_zeta).
- div B = 0  <=>  d_theta(lam*Jac) = 0.
- force, zeta-comp (J.grad rho = 0):  d_zeta(lam E) = d_theta(lam g_{theta zeta}).  Theta-average:
  I := lam * oint E dtheta = oint B.dl depends on rho only (also by Stokes: J tangent to flux surface).
- force, rho-comp:  -lam (d_rho(lam E) - d_theta(lam g_{rho theta})) = p'(rho).  Theta-average: lam = -2 pi p'/I'.
  So lam = lam(rho): period T = oint dl/B = 2pi/lam is a flux function, T = -dI/dp. (GLT take T = 2pi, I = 2pi(psi_a-psi).)
- Near axis: X = r0(zeta) + r X1 + ..., X1 = a cos(theta) + b sin(theta); force balance at O(r) forces a,b perp r0'
  (GLT's tau must vanish: F2 at O(r) is L tau.y = 0), |a|^2+|b|^2 = 2/lam0^2 (p = p_a - r^2).
  NB: refs/grad_conjecture_counterexamples.tex contains "AUTHOR QUERY: existence claim depends on unresolved
  gluing and inverse estimates": do not rely on its theorem.

## Results
1. LEMMA (b) [proved, 5 lines]. MHS, p' != 0, all field lines closed (homologous on each flux torus), B constant
   along each line  =>  B^2 = I(psi)/T(psi) on the whole surface: isodynamic. Proof: oint B.dl = I(psi) (Stokes,
   J.grad psi = 0); T = oint dl/B = T(psi) (above); B const on a line => oint B.dl = B^2 T. So resonant QS (case b)
   with closed lines is never "B really varying on the surfaces". Kills case (b) of my mission and constrains C3
   whenever p' != 0.
2. QS hierarchy when all lines are closed and u is transverse to B (CORRECTED 22:30; by hand, in adapted coords).
   (W) symmetry-field triple (u.grad B = 0, B x u = grad p, div u = 0) <=> triple product <=> every loop on a
       flux surface carries the same profile B(theta) up to a shift, E = E(rho, theta + H(rho,zeta)).
       Then u = p'/(lam Jac) d_zeta (gauge H = 0), and C := u.B, D (J = -u - D B) are only constant along
       field lines: C(rho,zeta), D(rho,zeta).
   (B) Boozer form B(psi, M theta_B - N phi_B) <=> (W) + C = C(rho)  (two-term form). Boozer angles are unique here
       (phi_B = f(rho,zeta), f_zeta = lam Jac/chi'), not free as I first wrote.
   (S) one-system/current form <=> (B) + D = D(rho).
   With ergodic surfaces (W)=(B)=(S); with closed lines (W) > (B) > (S) strictly.
   Example of (W) only (sk_weak_qs.py, symbolic): Salat-Kaiser straight ellipses with constant eccentricity and
   ARBITRARY twist alpha(z): exact, no continuous Euclidean symmetry, B varies on surfaces,
   C = -2 alpha'(z)(p0-p), D = 2 alpha'(z). Periodic cylinder, not a torus; not Boozer-QS unless alpha''=0.

3. NEAR-AXIS RIGIDITY (symbolic, nae.py, run3.py, run4.py, check_series.py). Adapted coords, weak QS gauge
   (E indep. of zeta), frame (n1,n2,t) rotating with the leading ellipse X1 = (A1 cos th, A2 sin th, 0),
   n1' = w n2 - k1 t etc. At order n the unknown X_n enters linearly with a CONSTANT matrix A_n(A1,A2);
   solvability conditions = left null vectors applied to lower-order sources.
   - order 2 (general A1,A2): 8 unknowns, 10 eqs, rank 8, 2 conditions: k1 = const, k2 = const
     => axis curvature constant, ellipse locked to the Frenet frame, w = torsion. Resonance (A_2 singular)
     at A1^2 = 5 A2^2 or A2^2 = 5 A1^2. X_2 is constant in the frame, no tangential part.
   - order 3 (general): 12 unknowns, 14 eqs, rank 12, 2 conditions, only among constants; torsion w(zeta) FREE.
     X_3 in-plane part constant, tangential part proportional to w(zeta).
   - order 4 (A1=2, A2=1): 14 unknowns, 18 eqs, rank 14, 4 conditions a_i w^2 + b_i w' = c_i (c_i free consts),
     (a_i,b_i) linear in (K1,K2,E3c3,E3s3) and all zero only if K1=K2=E3c3=E3s3=0. A periodic w solving an
     autonomous first-order ODE is constant => torsion constant => closed axis is a CIRCLE, ellipse fixed in its
     Frenet frame. With ker A_n = 0 at every order all X_n are then constant in the frame: formal solution is
     axisymmetric.
   Loopholes still to check: circular leading cross-section (A1 = A2), resonant eccentricities (A_n singular),
   non-analytic solutions.

4. KERNEL LEMMA (by hand, all orders). For the in-plane part P of X_n (n>=2), X_1 = (a cos, sin):
   homogeneous equations are X_1th.P_th = 0, n det(P,X_1th)+det(X_1,P_th) = c2, n P.X_1th + X_1.P_th = c1.
   First gives P_th = h (cos, a sin), h trig polynomial; the other two give
   P = (h/n)(sin, -a cos) + (1/(n Delta))(-a s c1 + c c2, c c1 + a s c2), Delta = a^2 sin^2 + cos^2.
   a != 1: polynomiality forces c1 = c2 = 0, then P_th = h(cos, a sin) forces (n-1) h = 0. So ker A_n = 0 for
   every n >= 2 and every a != 1: NO resonant eccentricities (the factors (A1^2-5A2^2) seen at order 2 only come
   from the choice of which constant to eliminate; run4sym.txt: gcd of maximal minors is a power of a at order 2
   and a^2 (a^2-1) at order 3).
   a = 1: kernel = span{X_1theta} at odd n (theta-shift r^(n-1) g(zeta)), removed two orders later because
   E_3 has a cos(theta) harmonic proportional to the curvature (E3c1 = -K1/2), so the QS gauge is unique up to g(r).
   Consequence: once k1,k2,w are constants, every X_n is constant in the frame, i.e. the formal solution is
   invariant under the screw motion generated by the frame (closed axis => rotation).

5. ERGODIC CLASS (nu != 0), by hand; code check pending (nae_nu.py). If B = 0 on a nondegenerate axis then
   B_tangential = O(r^2), so field lines wind with 1/iota = nu(r) = nu2 r^2 + ...; coords with
   B = lam(r)(X_theta + nu(r) X_zeta), u ~ X_zeta; X analytic in y = r e^{i theta} (quotient by u-orbits is a
   1-dof centre). Strong QS equations: Jac = j(r); B.X_zeta = G(r); B.X_theta = b(r,theta); radial force.
   Order 2: in-plane equations are unchanged (nu2 terms drop) => k1, k2 const; mean of g_{theta zeta} at r^2 is
   w A1 A2 + nu2 = const => torsion const at ORDER 2. With the kernel lemma: formal solution symmetric.

6. ORDER 4, GENERAL ECCENTRICITY (symbolic in a = A1/A2, run4sym.txt, 2036 s). The four conditions are
   a_i w^2 + b_i w' = c_i with (common nonzero prefactors dropped)
     a_1 = -E3c3 (2a^2+5)(a^2-1) + K1 a (2a^6-2a^4-11a^2+5),  b_1 = E3s3 (6a^2+5)(a^2-1) + K2 (13a^4+10a^2-5)
     a_2 = -E3s3 (5a^2+2)(a^2-1) + K2 (5a^6-11a^4-2a^2+2),    b_2 = -E3c3 (5a^2+6)(a^2-1) + K1 a^3 (5a^4-10a^2-13)
     a_3 = -E3c3 + K1 a (a^2-1),                               b_3 = E3s3 (3a^2+1) - K2 (a^2-1)
     a_4 = -E3s3 + K2 (a^2-1),                                 b_4 = -E3c3 (a^2+3) + K1 a^3 (a^2-1)
   a_3 = b_4 = 0 => -3 K1 a (a^2-1) = 0; a_4 = b_3 = 0 => 3 a^2 K2 (a^2-1) = 0. So for every a != 1 a
   non-constant periodic torsion needs K1 = K2 = 0 (straight axis). a = 1: run_circ.py. The prefactors vanish at
   a^2 = 5, 1/5 only because E3c1/E3s1 were eliminated there; separate run with the other elimination: run4_r5.py.
   Numeric cross-check for A1:A2 = 2:1, 3:2, 1:2, 3:1, 5:4: 8x4 coefficient matrix has rank 4 (order4_post.py).
   Consistency with the report: for the axis (R0 cos phi, R0 sin phi, eps h(phi)) the order-2 condition
   "k1,k2 const" reads h'' = const, i.e. exactly the secular phi^2 deformation found in src/ppoloidal.py.
   C2 proved the strong-QS (C(p),D(p)) version independently by a strain argument (swarm/C2/proof_axis_rigidity.md);
   mine adds the weak class (W) and a second method. Proof note: zero_axis_rigidity.md.

7. DEGENERATE AXIS (B vanishes to order m >= 2 on the axis), by hand, no code.
   (a) Leading order: B_l^(m) = F(psi) homogeneous of degree m must vanish for smooth B (psi^(m/(m+1)) is not a
       polynomial), so the leading field is a planar Euler flow B_perp = Rot grad psi, psi homogeneous polynomial
       of degree m+1, Laplace psi = c psi^((m-1)/(m+1)), c != 0 (c = 0: harmonic, not definite).
       Unique factorisation: psi^(m-1) = (Laplace psi / c)^(m+1) => every irreducible factor has exponent
       multiple of (m+1)/gcd(m-1,m+1) => m odd and psi = Q^((m+1)/2), Q definite quadratic. Then
       s Laplace Q + s(s-1)|grad Q|^2/Q = c with s=(m+1)/2 != 1 => |grad Q|^2 ~ Q => Q ~ x^2+y^2: CIRCULAR.
       (Holds for any MHS equilibrium, no QS used. Non-smooth axes / shells: homogeneous flows r^(m+1) h(theta),
       h'' + (m+1)^2 h = c h^gamma, gamma=(m-1)/(m+1); small-oscillation period 2pi/sqrt(2(m+1)), zero-energy
       period pi for every m; k-fold shapes exist iff 2 < k < sqrt(2(m+1)), e.g. m=5,k=3.)
   (b) First order in curvature (local axisymmetric model with R0 = 1/kappa, chi = c r^(m+1)(1 + s r cos th)/(m+1)):
       Grad-Shafranov gives s = (2m+3) kappa/4, and on a flux surface B^2 ~ 1 + kappa r0 cos(theta)/(m+1).
       m = 1 reproduces the code result E3c1 = -K1/2. Free shaping at this order only if 4m+5 is a square (m=1,5,11).
       => (W): curvature constant, gauge locked to Frenet. (B)/(S): g_{theta zeta} mean ~ w(zeta) r^2 and
       Jac ~ r theta-independent => torsion constant. So a degenerate axis is also a round circle.
   Not done: higher orders for degenerate axes.
8. a^2 = 5 (run4_r5.txt): order-4 coefficient matrix has rank 4; same conclusion. The (W) theorem now holds for
   every eccentricity. Finite smoothness: order-n conditions use the (n+1)-jet only, so C^6 solutions already have
   a circular axis; smooth solutions have axisymmetric jets on the axis (flat deviations not excluded).
   Heuristic for flat deviations: for the linearisation about a purely poloidal axisymmetric solution, neither
   power-law (r^s P(theta), any real s: same algebra as the kernel lemma) nor WKB-flat (exp(-1/r) P) solutions
   exist at leading order. Not a proof.

9. FLAT DEVIATIONS, linear level (by hand). Linearise the (W) system about an axisymmetric purely poloidal solution
   X0 = R_zeta x0(r,theta), deformation R_zeta xi(r,theta) e^{i n zeta}, n != 0:
     (L1) x0_th . xi_pol,th = 0            (L4) d_th(xi_pol,r . x0_th + x0_r . xi_pol,th) = 0
     (L2) d_th[R0^2 d_th(xi_phi/R0) + i n x0_th . xi_pol] = 0      (L3) d_th(delta Jac) = 0.
   (L1): xi_pol,th = f N, N = Rot x0_th. (L4) and d_r(L1) give xi_pol,r . x0_th and xi_pol,r . x0_thth in terms of
   (f, f_th, a(r)); x0_th, x0_thth are independent (convex loops), so xi_pol,r is algebraic in (f, f_th, a).
   Then xi_r,th = xi_th,r splits into an evolution equation for f_r and a second-order ODE in theta at fixed r:
   the in-plane problem is of finite type (finitely many functions of r, ODE in r with a regular singular point at
   r = 0), so flat solutions have f = a = 0, xi_pol = 0, and (L2),(L3) leave only xi = g(r) R0 e_phi e^{i n zeta},
   the reparametrisation of zeta. So there are no flat (W)-deformations at the linear level. The nonlinear
   statement needs the same finite-type structure for the full system: not done. For the ergodic class (C != 0 off
   the axis) P1's Theorem A (local nonlinear rigidity near generic seeds, C^9) should close the smooth case.
10. For C3 (regular axis, all lines closed toroidally, symmetry transverse; coordinates of Section 0 of
   zero_axis_rigidity.md with theta along the lines, zeta the poloidal label, X = r0(theta) + r(a cos zeta + b sin zeta)):
   order r of Q2: sigma a_t = c_a, sigma b_t = c_b (sigma = |r0'| = B0/lam0); order r^0 of Q4: E_1 = 0, i.e.
   kappa.a_perp = -c_a sigma'/sigma^3, kappa.b_perp = -c_b sigma'/sigma^3. Boozer form (B) needs g_{theta zeta}/Jac
   independent of zeta, so c_a = c_b = 0 and kappa = 0: dead (the usual "no quasi-poloidal symmetry on the axis").
   The weak form (W) survives first order with curvature proportional to dB0/dl (inflection points at the extrema of
   B0, as in quasi-isodynamic designs). Hand count at higher order suggests overdetermination from order 2-3.

## Dead ends
- Purely poloidal B (B_phi = 0) in meridional planes with scaling family B0(x/mu(phi)): needs total pressure
  Q = p + B^2/2 homogeneous of degree 0 in (R,Z); virial d^2(|x|^2/2)/dt^2 = B^2 + x.grad Q > 0 forbids closed
  lines. Also Z-translation family: Q = Q(R) => B_Z const along lines, no closed loops.
  (General fact: B_phi = 0 => Q = p + B^2/2 axisymmetric, each meridional plane carries a weighted 2D Euler flow
  with the same pressure Q(R,Z).)

## Next (if resumed)
- Nonlinear unique continuation for flat deviations (item 9): show the full (W) system is of finite type in r.
- Degenerate axis beyond first order (item 7): closed-line coordinates are not power series in y; use Eulerian series.
- Exchange with C3 on zero shear around a regular axis / shell (item 10).
