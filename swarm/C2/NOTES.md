# C2 notes (zero parallel current, B = g grad h)

Status (round 2, 11-12 22:40): MAIN RESULT written and checked: `proof_axis_rigidity.md` (hand proof),
`check_strain_form.py`, `check_induction.py` (+ `check_induction_output.txt`), all exact sympy, pass.

## MAIN RESULT (LEMMA, proof file complete)
Quasisymmetric MHS equilibrium (any C, D; J.B = 0 is C = D = 0, u = -J) near a closed zero-field axis Gamma
with nondegenerate elliptic normal linearisation B = M x_perp, |B| not constant on surfaces, u smooth at
the axis (automatic if the ellipse is not a circle, or if J.B = 0):
1. Gamma is a round circle; 2. u~ - d/dphi is flat on Gamma (u~ = T(p) u / 2pi), so all Taylor
coefficients of (B,p) on Gamma are axisymmetric; 3. analytic => axisymmetric.
Mechanism: closed u-orbits => circle action u~ with strain S, S B = 0, tr S = 0 (period argument kills
L_u~ B^flat). B/|B| takes all normal directions at the axis => S = 0 on Gamma. First normal derivative of S
is q (gradP (x) t + t (x) gradP) => kappa' = 0, w' = 0, U0 tau = w (helix; closed => circle). Induction:
delta = u~ - xi = O(r^n) => delta_n = c(phi) P^{n/2} e_phi; next order + polynomiality => c' = k c;
period normalisation => mean c = 0 => c = 0.
Also: regular axis impossible for J.B = 0 (appendix of the proof file).

## Structure facts used (hand, in proof file Step 1)
- [J,B] = 0, L_J B^flat = 0; J.B = 0 => B-lines are geodesics of flux surfaces, J-lines their geodesic
  parallels, |u~| the Jacobi field; field-line normal curvature = (basic function) * |u~|.
- Symmetric iff S = 0. S has the form diag-free 2x2 block in the plane perpendicular to B.
- Quotient form: coords (chi,s,tau), u~ = d_s, B = d_tau, unit Jacobian; x_s.x_tau = 0, |x_tau|^2 and
  x_tau.x_chi independent of s, d_tau(x_tau.x_chi) - d_chi |x_tau|^2 = lambda(chi).
- Leaf picture: surfaces h = const move with normal speed v(p,h); p is dragged along normals; mean
  curvature of each leaf must be a function of (p,h). Leaves = spheres => axisymmetric; planes => not toroidal;
  straight B-lines => theta-pinch only.

## Open in my lane (next rounds, in this order)
1. Smooth non-analytic case: is "delta flat on Gamma" enough? Need unique continuation. Idea: s-Fourier
   modes of (U^2, V) in the flatness equations; or Aronszajn on a quotient elliptic equation.
2. Toroidal shell without axis (no axis in the domain): the circle action exists, S B = 0, but no place
   where S must vanish. Local theory says: tangent space at axisymmetric poloidal seed = symmetric + 1
   secular (phi^2). Decide whether a non-symmetric shell solution exists (Cartan-Kuranishi on the small
   system, or mode analysis).
3. Degenerate axis (B = O(r^2) or M of rank < 2).
4. Understand the secular phi^2 mode as an exact family (src/jet2d_secular.py).

## Round 3 (22:50-): shell / local theory
- Running `jb_search.py` (LM on jets of MHS + J.B=0 from a poloidal Solov'ev seed, starts along the secular
  direction and random; output `jb_search_N9.txt`). Question: is the secular "+1" direction integrable to
  genuine non-symmetric local solutions? If yes, study them; if all converge to symmetric, the lane is
  locally rigid.
- Frame structure equations of a J.B=0 equilibrium derived by hand (frame e1=B/|B|, e2=J/|J|, e3=e1xe2;
  a1=0, a3=b2=c1=w; unknowns w,a2,b1,b3,c2,c3,beta,j). Flux-surface content = Gauss-Codazzi =
  **binormal flow**: the B-lines on a flux surface move in s by x_s = (kappa/Lambda(l)) b (inhomogeneous
  vortex-filament equation, Lambda = basic function), and across surfaces by a normal flow with speed
  Lambda/(beta kappa). Killing iff c3 = 0 and c2 + D3 ln U = 0.  C6's lemma (U_s = 0 => symmetric) is the
  case c3 = 0.
- Leaf picture: g = nu(chi,h)^2 dh^2 + gamma_AB(chi,s,h), det gamma = a(chi,h)^2; tower of conditions
  "d^k H / dh^k is a function of chi" on each leaf; first one: Delta_gamma nu - 2 nu K_G = Theta(chi).
- The transport identity for X with S(X)B = 0:  [B,X] + J x X = -grad(X.B).

## Dead ends / trivial cases checked by hand
- B-lines straight: only theta-pinch. Leaves spheres: axisymmetric. Leaves planes: ruled, not toroidal.
