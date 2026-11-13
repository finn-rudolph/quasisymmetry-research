# C2 notes (zero parallel current, B = g grad h)

## SUMMARY (kept current; last update 11-12 23:45)
Lane result: NEGATIVE. No non-symmetric equilibrium with J.B = 0 found; the solid-torus case is closed
in the analytic class, the shell/local case is closed only numerically and near symmetric solutions.
1. PROVED (`proof_axis_rigidity.md`; exact checks `check_strain_form.py`, `check_induction.py`):
   QS equilibrium (any C, D; in particular J.B = 0) with a nondegenerate elliptic zero-field axis =>
   axis is a round circle, u~ - d/dphi flat on the axis, analytic => axisymmetric. Regular axis with
   J.B = 0: impossible (appendix A). Needs C^2 for the circle. Not refereed yet (steps 2-4).
2. EXACT structure (`check_structure.py`, `check_surface_identity.py`): frame structure equations; on each
   flux surface an overdetermined system for (U, M): (A) P_s = M_l, (B), (C) M M_l = c M^2 + a[U];
   torsion variable M algebraic in U-jets; first compatibility condition is a 4th-order ODE (phase space
   R^5). U_s = 0 from the tower: NOT proved (K_2.. not computed). With C6's lemma 2b, U_s = 0 would give
   Killing locally, i.e. close the lane completely.
3. NUMERICAL (`jb_search_N9.txt`, `jb_far_N8_*.txt`, `jb_far_N9_a15.txt`, `jb_far_N10_a15.txt`): LM on 3D
   jets of MHS + J.B=0, near and far (150 % perturbation of the 3-jet) from a poloidal seed: every
   converged jet is Killing once N >= 9 (N=8 candidates with 3-jet defect 2e-3..3e-2 slide to <= 1.2e-6
   at N=9 and N=10, the others are at 1e-11..1e-14); the secular "+1" direction is obstructed at 2nd
   order (|F| ~ defect^2) and is multivalued around closed poloidal lines (also P1). Caveat (P1): jets
   below order ~10 in B under-prolong; N=10 is the highest that fits in memory (SW_MEM_GB=5).
   N=10 run finished (all 6 starts): 3-jet Killing defects 7.4e-7, 9.3e-7, 2.7e-13, 3.5e-11, 3.3e-14,
   7.9e-7 at |F| <= 1e-13; no background job of C2 is running any more.
4. OPEN: (i) explicit tower / differential elimination for U_s = 0; (ii) smooth non-analytic solutions
   (only flatness on the axis); (iii) degenerate axis (C1 claims circle too); (iv) thin exceptional
   families cannot be excluded by random jet searches.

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

### Results of round 3
- `check_structure.py` part 1: the nine curvature equations of the frame re-derived mechanically; they
  equal the hand-derived R1..R9 (exact). Part 2: single-flux-surface system, see below.
- `jb_search_N9.txt` (numerical, N=9): LM on jets of MHS + J.B=0 from the poloidal seed. Random 3-jet
  perturbations (0.05, 0.2): |F| -> 1e-13, Killing defect 1.7e-2 -> 9e-7 and 5.5e-2 -> 1e-6. Starts along
  the secular direction (0.05, 0.2): slow, |F| 1.5e-9 / 3.7e-8 with defect 1e-4 / 5e-4 after 120 its.
  Everywhere |F| ~ defect^2: the secular tangent direction is obstructed at second order (not integrable);
  no non-symmetric local solution found. d_JB(K) at converged jets [13,16,19,21,24] vs [14,17,20,23,26]
  at the seed: the "+1" exists only at exactly axisymmetric poloidal jets. Evidence level: numerical.
- **Single-flux-surface system** (exact; kinematics by hand, algebra by sympy). Coordinates (s,l) on a flux
  surface (l = arclength of B-lines), U = |u~|, xi = g_{chi s}/U^2 (shift), M := beta U^4 xi_l (so torsion
  of B-lines w = eta M / 2U^2), Lambda(l) = (normal curvature of B-lines)/U, Lt = Lambda_chi - xi^tau
  Lambda_tau, eta = +-1; beta, Lambda, Lt are basic (s-independent). Strain: S_22 = U_s/U,
  S_23 = eta beta U^3 xi_s / 2. Then
    (1) U_s = eta M_l / (2 Lambda U)                       [Codazzi 1 = curvature eq. of binormal flow]
    (2) xi_s = Xi := [ -2 (ln U)_ll + 2 (ln beta)_l (ln U)_l + M^2/U^4 + Lambda^2 U^2 - eta beta Lt U^2
                      + (ln beta)_l^2 - (ln beta)_ll ] / (eta beta Lambda U^2)   [normal evolution of b1]
        hence M_s = 4 M U_s / U + beta U^4 Xi_l
    (3) Codazzi 2 becomes, after (1),(2), an ODE in l WITHOUT s-derivatives and without U_lll:
        d/dl [ M^2/(beta Lambda^{1/2} U^4) + 4 (L'^2 + L' b')/(beta Lambda^{1/2}) + Lambda^{3/2} U^2/beta ]
            = -2 k1(l) U^2 - 2 k0(l),   L = ln U, b = ln beta, k1, k0 basic.
  So the s-evolution (1),(2) (an inhomogeneous vortex-filament/NLS flow) must preserve the constraint (3);
  d_s(3) is a 4th-order ODE in l for U, d_s^2(3) the next, ...: for given basic data the solution space
  on a surface is at most 5-dimensional, and a non-symmetric flux surface is a periodic orbit (in s) of a
  finite-dimensional system. Not yet decided whether the tower forces U_s = 0. Conservation law:
  d_s(Lambda U^2) = d_l(eta M).

### Round 4 (23:05)
- Appendices B, C added to the proof file: (B) strain on a REGULAR axis of any QS equilibrium is
  E_perp = -U0[(ln kappa)'(NN-bb) + (tau - w/U0)(Nb+bN)] (hand-derived, for P2); (C) degenerate
  zero-field axis: Steps 3-4 survive under extra hypotheses, smoothness of u~ and the induction are open.
- C6 (R6, check_Q_C0.py) and C3 (jb0_leaf.py) derived the same single-surface system independently;
  my reduced form (3) (s-free ODE, no U_lll, coefficient of M_l is M/(Lambda U^5)) is in
  `check_structure.py` part 2.

### Round 5 (23:30-)
- `check_surface_identity.py` (exact): with X := eta beta Lambda U^2 xi_s (the bracket of (2)),
  Y := ln(U sqrt(beta)), the s-free constraint (3) is   M M_l = 2 U^4 Y' X - R0(U, U_l, M; l),
  R0 quadratic in U_l (printed by the script). Using M_l = 2 eta Lambda U U_s, M = beta U^4 xi_l:
     d(U sqrt(beta), xi)/d(s,l) = - eta sqrt(beta) R0 / (2 Lambda beta U^5)        (Jacobian form)
  and, splitting R0 = R00 + M^2 (b'/2 - Lambda'/4Lambda), X = X0 + M^2/U^4:
     c M^2 - 2 eta Lambda U U_s M + a = 0,  c = d_l ln(U^2 beta^{1/2} Lambda^{1/4}),
     a = 2 U^4 Y' X0 - R00   (functions of U, U_l, U_ll, l only).
  So the torsion variable M is ALGEBRAIC in (U, U_l, U_ll, U_s); what remains are two PDEs for the single
  function U(s,l): M_l = 2 eta Lambda U U_s and M_s = 4 M U_s/U + beta U^4 Xi_l. Symmetric case:
  M^2 = -a/c = const (first integral). Not yet decided whether U_s != 0 is possible.
- Heuristic: (3) is a 2nd-order "stationary" constraint on a 3rd-order (NLS-type) flow; for homogeneous
  coefficients such constraints give travelling waves (C3's resonant class, isodynamic); with beta_l != 0
  there is no translation, so only U_s = 0 is expected. Not a proof.
- Running `jb_far.py` (3D jets, MHS + J.B=0, LARGE random perturbations, grad psi(x0) frozen to avoid
  vacuum junk; outputs jb_far_N8_a06.txt, jb_far_N8_a15.txt): looks for local non-symmetric solutions far
  from the poloidal seed. Indicators printed: Killing defect, iso (isodynamic), par (B.grad B).

- Tower structure (by hand from the exact forms above, eta = 1): with P = Lambda U^2,
    (A) P_s = M_l,   (B) (M/P^2)_s = (beta/Lambda^2) d_l Xi,   (C) M M_l = c M^2 + a[U].
  d_s(C) is linear in U_llll with coefficient -(4 M^2 U^2 + 16 U^6 Y'^2)/(Lambda U M) != 0, so the first
  compatibility condition is a 4th-order ODE: phase space (U,U_l,U_ll,U_lll,M) in R^5 at each l; the
  s-flow acts on it; later conditions K_2, K_3, ... cut it down. Counting: on one surface the five
  functions of l (U, M, beta, Lambda, Lt) at fixed s obey the ODEs C_0..C_4, so a NON-symmetric solution
  has its basic data fixed by finitely many constants per surface: non-symmetric J.B=0 equilibria, if any,
  form a thin "exceptional" family (no free function of 2 variables), invisible to random jet searches.
  Deciding existence needs the explicit K_2.. (differential elimination) -- NOT done.
- Cleanest form of the single-surface system (unknowns U, xi; eta = 1):
    (I)   2 Lambda U U_s = d_l (beta U^4 xi_l)
    (II)  beta Lambda U^2 xi_s = X0[U] + beta^2 U^4 xi_l^2          (X0 has U_ll)
    (III) 2 beta U U_s xi_l - (beta U^2)_l xi_s = - R0(U, U_l, M = beta U^4 xi_l; l) / (Lambda U^4)
  (III) is FIRST order (R0 is quadratic in U_l and in xi_l). Consequences: planar B-lines (M = 0) => U_s = 0;
  U_s = 0 iff U^2 * torsion is constant along each B-line. `check_induction.py` also run for n = 6
  (aligned and circular): again c' = 0.
- Hand check of R0 (and so of the chain R5 -> (II) -> (III)) in the translation-symmetric case U = 1,
  M = 0: X = 0 gives beta*Lt = Lambda^2 + b'^2 - b''; substituting, all 14 terms of R0 cancel identically.
- Torus identities tried, none decisive: int int G(beta U^2, xi) R0/(Lambda U^4) ds dl = 0 for all G is
  only the degree-zero statement for the map (beta U^2, xi): T^2 -> R^2; <X0[U]/U^2>_s = -beta^2 <U^2 xi_l^2>_s.
- Homothetic (spiral) symmetry cannot give a counterexample: B perp zeta with B^flat = f pi^*beta has
  J.B = 0 automatically for ANY zeta with 2D orbit space, but for zeta = rotation + dilation force balance
  gives zeta(p) = -+ w B^2, hence p = const * B^2: isodynamic (by hand).
- `jb_far_N8_a06.txt`, `jb_far_N8_a15.txt` (numerical, jets N=8, grad psi(x0) frozen): all 12 starts
  converge to |F| <= 1e-13; 7 have Killing defect of the 3-jet <= 3e-11 (symmetric), 5 have 2e-3..3e-2
  at N=8. N=8 is under-prolonged (report: d(2) needs N>=10), so these need the promotion test
  (same starts at N=9, 10: jb_far_N9_a15.txt, jb_far_N10_a15.txt). NOTE: my "iso" indicator is identically
  zero for J.B=0 (it is u.grad B); use "par" (B.grad B^2, about 0.4 everywhere: not isodynamic).

## State of the lane (for a successor)
- J.B=0 + solid torus + analytic + nondegenerate axis: DEAD (theorem). Regular axis: DEAD (appendix A).
- Still open: (i) smooth non-analytic (only flatness on the axis); (ii) local/shell classification:
  need U_s = 0 from the 3D tower (then C6's local lemma 2b gives Killing); numerics (jb_search) say the
  only extra tangent direction is obstructed at 2nd order; (iii) degenerate axis (appendix C).
- Cheapest next steps: (ii) differential elimination on (1),(2),(3) + the chi-evolution, or P1's
  "d_s solves its own linearisation" rank at a poloidal (C=0) seed with the exactly-axisymmetric locus
  removed; (i) would follow from (ii) because near the axis the solution is C^N-close to symmetric.

## Dead ends / trivial cases checked by hand
- B-lines straight: only theta-pinch. Leaves spheres: axisymmetric. Leaves planes: ruled, not toroidal.
