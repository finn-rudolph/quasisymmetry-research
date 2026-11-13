# C1 notes (zero-field axis, closed poloidal field lines)

Status (11-12 22:35, after restart): near-axis expansion done to order 4: generic elliptical zero-field axis + weak QS forces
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

## Dead ends
- Purely poloidal B (B_phi = 0) in meridional planes with scaling family B0(x/mu(phi)): needs total pressure
  Q = p + B^2/2 homogeneous of degree 0 in (R,Z); virial d^2(|x|^2/2)/dt^2 = B^2 + x.grad Q > 0 forbids closed
  lines. Also Z-translation family: Q = Q(R) => B_Z const along lines, no closed loops.
  (General fact: B_phi = 0 => Q = p + B^2/2 axisymmetric, each meridional plane carries a weighted 2D Euler flow
  with the same pressure Q(R,Z).)

## Next
- (running) nae_nu.py: code check of item 5 (ergodic class nu != 0), orders 2-3. First version too slow
  (full polynomial products); rewrite with index sums as in nae.py if it does not finish.
- write zero_axis_rigidity.md: theorem + hypotheses + proof (analytic category; Bochner/Birkhoff normal forms cited).
- run4sym.py (symbolic eccentricity a, order 4, weak class W) crashed in sp.solve at order 3; make robust.
  Needed only for the weakest definition (W); Boozer/one-system classes are rigid at order 2.
- Lane variants: isolated zeros of B on axis: dead (QS => B const on axis; QP needs kappa=0 where B!=0).
  Degenerate axis (B = O(r^m), m>=2; leading order 2D Euler with homogeneous stream function,
  h'' + (m+1)^2 h = c h^((m-1)/(m+1))): open, non-analytic in action-angle form.
- Idea outside the lane: (W)-QS with closed TOROIDAL lines around a regular axis (u poloidal, C,D per line):
  first order needs kappa_signed = -c (ln B0)' in the frame carried by the lines; not excluded by Garren-Boozer.
