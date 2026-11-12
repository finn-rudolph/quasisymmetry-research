# C1 notes (zero-field axis, closed poloidal field lines)

Status (11-12 ~18:45): framework derived; lemma (b) proved; weak-QS loophole for closed lines identified;
near-axis count in adapted coordinates in progress.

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
