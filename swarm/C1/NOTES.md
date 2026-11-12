# C1 notes (zero-field axis, closed poloidal field lines)

Status (11-12 ~19:10): near-axis expansion done to order 4: generic elliptical zero-field axis + weak QS forces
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
2. Weak vs strong QS for closed lines (non-resonant case a). In gauge-free form: QS in Boozer sense (some choice
   of the non-unique Boozer angles) <=> symmetry-field triple (u.grad B = 0, B x u = grad p, div u = 0)
   <=> triple product <=> every loop on a flux surface carries the same profile B(theta) up to a shift,
   E = E(rho, theta + H(rho,zeta)). Then u = p'/(lam Jac) d_zeta in the gauge H = 0.
   But C = u.B and D (J = -u - D B) are only constant along field lines: C = C(rho,zeta), D = D(rho,zeta).
   The "current form" / "one system" with C(p), D(p) is STRONGER when lines are closed (it needs ergodic surfaces
   to turn B.grad C = 0 into C = C(p)).
   Example (symbolic, sk_weak_qs.py): Salat-Kaiser straight ellipses with constant eccentricity and ARBITRARY
   twist alpha(z): exact, no continuous Euclidean symmetry, weakly QS with C = -2 alpha'(z)(p0-p), D = 2 alpha'(z).
   Domain is a periodic cylinder, not a torus. So formal rigidity (one-system form) does not cover this class.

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

## Dead ends
- Purely poloidal B (B_phi = 0) in meridional planes with scaling family B0(x/mu(phi)): needs total pressure
  Q = p + B^2/2 homogeneous of degree 0 in (R,Z); virial d^2(|x|^2/2)/dt^2 = B^2 + x.grad Q > 0 forbids closed
  lines. Also Z-translation family: Q = Q(R) => B_Z const along lines, no closed loops.
  (General fact: B_phi = 0 => Q = p + B^2/2 axisymmetric, each meridional plane carries a weighted 2D Euler flow
  with the same pressure Q(R,Z).)

## Next
- Near-axis expansion in adapted coordinates, X_n(theta,zeta) trig polynomials: equations (weak QS gauge)
  d_theta Jac = 0, d_zeta E = 0, d_theta g_{theta zeta} = 0, d_theta g_{r theta} = d_r E + (lam_r/lam) E + p_r/lam^2.
  At each order linear algebraic in X_n; solvability conditions constrain axis data (curvatures, alpha(zeta)).
  Script: nae.py (to write).
