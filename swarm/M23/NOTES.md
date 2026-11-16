# M23 working memory

**Status: FINISHED 15 Nov (result.md, theorem.md Sections 0-9).** Structure theorem for the vacuum conditions (flow on 7 numbers + one constraint); explicit zero-quadrupole axes: closed ones pass order 2 (vacuum) and order 3 (MHS), open arcs order 4, none order 5; the class is isolated; no global sign argument; vacuum third order on general axes open.
X8 result, reference Sec. 2). Building an exact jet-variable engine for X28's recurrence (Q2, Q3 as differential
polynomials in kappa, tau, sigma). No result yet.

## Plan
1. `engine.py`: X28's recurrence (RZ, RX, RY, terminal R_N) with kappa, tau, sigma as jet variables (g = 1, i.e.
   arclength as the independent variable; eta kept or scaled to 1), exact over Q (python-flint). Validate against X28's
   helical control (vacuum_constant_control.py) and X28's circular pressure control.
2. Explicit Q2 (second order), then C3 = 0 and Q3 (third order): differential orders, leading coefficients,
   structure; linearisation about helices (dispersion relation) and about general solutions.
3. Global argument: weights, period integrals, closure of the Frenet frame.
4. Pressure; secondary: flux-torus identity from M21's strain form.

## Conventions (X28's)
Frame (n, b, t), t' = g kappa n, n' = -g kappa t + g tau b, b' = -g tau n; V1 = (a u, b u + d v, 0), a = eta/kappa,
d = 1/a, b = d sigma; Riccati sigma' + nu(1 + sigma^2 + a^4) + 2 g tau a^2 = 0.

## Log
- 15 Nov, round 1: `engine.py` (exact jet engine, python-flint; g = eta = 1) reproduces X28's helical control (V2,
  R3 = 0, R4 baseline) in 0.6 s. Explicit Q2: 57 terms, order (3,2) in (kappa, tau), linear in kappa''' and tau''
  (`show2.py`). C3: 326 terms, order (5,4); Q3: 942 terms, order (6,5) (`separants.py`).
- KEY OBSERVATION (exact): the separants of Q2, C3, Q3 are all proportional to (kappa' - nu kappa sigma, nu + kappa^2 tau)
  = kappa^2 (d/dkappa', d/dtau) Theta, Theta := [(kappa'/kappa - nu sigma)^2 + (tau + nu/kappa^2)^2]/2 = |D1s|^2/(2 d^2)
  (D1s = sin-theta part of the field-line derivative of x1). So the top-order parts cancel in pairs and the
  differential elimination collapses to low order. Being explored (`structure.py`).
- Riccati <-> Hill: with E = exp(nu int sigma), E'' + V E = 0, V = nu^2 (1 + a^4) + 2 nu tau a^2
  = nu^2 - tau^2 + (tau + nu a^2)^2; periodic sigma <-> positive Floquet solution; M = a^2 E^2 is X28's weight.
- Linearisation about helices (`helix_lin.py`): for 4 random rational helices the 2x2 minors of the reduced 3x2
  symbol matrix have gcd (lambda + 2 nu sigma) only, which is an artefact of eliminating dsigma (to be redone with
  the 4x3 matrix): no non-trivial exponent, the helix is linearly isolated (exact rational arithmetic, 4 points).
- Round 2 (exact, engine2.py / engine3.py / xi.py): quadrupole variables. P := kappa'/kappa - nu sigma,
  T := tau + nu/kappa^2 are the components of the transverse Hessian of the vacuum potential on the axis in the Frenet
  frame, G = [[-P,-T],[-T,P]] (D1_perp = G x1; checked by hand with the Riccati equation). In (kappa, P, T):
  Riccati <=> kappa'' = 2P kappa' - (P^2 - P' + nu^2) kappa + nu^2/kappa^3 - 2 nu T/kappa;
  Q2 = (8/3)(P P'' + T T'' + P'^2 + T'^2) + R1(kappa, kappa', P, P', T, T'; nu, b2)   (44 terms);
  modulo Q2 (T'' eliminated): C3-hat = (2Theta/T) P''' + ..., Q3-hat = 2 sigma (2Theta/T) P'''' + ...; so
  Xi := Q3-hat - 2 sigma D(C3-hat) has P-order 3 and Xi-hat := prem(Xi, C3-hat) is a polynomial constraint (1698 terms)
  on the 7-dim state (kappa, kappa', P, P', P'', T, T').
  => third-order vacuum QS <=> orbit of an explicit polynomial (rational) flow on a 7-dim state space that stays in
  {Xi-hat = 0}. Polynomials saved in runs/xi_polys.txt (xi_load.py parses them).
- The constants enter linearly: Q2 in (b20,b11,b02); C3, Q3 in (c30, c12, c21 - c03, j2) (c21 + c03 is the gauge
  theta -> theta + const*psi). const_coeffs.py.
- Counting (extended space = 7 state + 8 constants; helix family 7-dim): the tower xi_k = D^k Xi-hat gives one
  condition per order; generic count leaves isolated points only at Taylor order ~ 15-20. Exact classification by
  elimination is out of reach here; plan: (B) rank at helices (local rigidity), (C) numerical search for non-helical
  local solutions, (D) global / sign attempts, (E) pressure.
- Round 3. (B) `helix_rigidity.py` (exact Q): at 6 random rational helices the observability matrix
  [dXi; dXi A; ..; dXi A^6] (A = DX at the fixed point) has rank 7 => generic helices are isolated: near such a helix (in
  state x constants) the only third-order solutions are helices. LEMMA-grade (exact rational arithmetic).
- (G0) `g0_class.py` (exact): the class G = 0 (P = T = 0: no quadrupole; tau = -nu/kappa^2, sigma = kappa'/(nu kappa),
  kappa^2 = A + B cos(2 nu s), A^2 - B^2 = 1 for eta = 1; equivalently the Bishop curvature vector runs on a centred
  ellipse k = alpha cos(nu s) e1 - (1/alpha) sin(nu s) e2) satisfies Q2 IDENTICALLY with b2 = (1/2) u^2
  (b20 = 1/2, b11 = b02 = 0) and for no other b2 unless kappa' = 0; third order: C3 = 0 is solvable by constants, but
  Q3 = nu^2/kappa^2 + c1 kappa^2 + c2 + c3 kappa kappa' cannot vanish unless B = 0 (helix). So G = 0 axes pass second
  order exactly (explicit curves) and never third order.
- Compact first-order form in a parallel (Bishop) frame, complex notation K = k1 + i k2 (Hasimoto), M = x1c, Gamma =
  quadrupole: K' = -Gamma conj(K) - i nu M, M' = Gamma conj(M) - i nu K, Re(K conj M) = eta^2; equivalently
  K = (e^{-i nu s} w+ + e^{i nu s} w-)/2 with w+' = -Gamma conj(w-), w-' = -Gamma conj(w+) (an su(1,1) AKNS system).
- (C) numerical search for non-helical local solutions (flow_np.py, search_local.py) running.
- Round 4. (C) local numerical search (search_local.py, refine_local.py; float64, Xi-hat sampled on an orbit segment of
  length 1): least squares reaches 1e-6..4e-7 at non-helical points (runs/refine_s1_6.txt) but the Jacobian has three
  singular values < 1e-7 and the residual only creeps down: the sampled conditions have numerical rank ~12 < 15
  unknowns, as the count predicts (isolated points need xi_0..xi_14). INCONCLUSIVE by construction; stopped. A decision
  needs Taylor order ~15-20 in exact arithmetic, i.e. an elimination that is out of reach here (see result.md).
- (G0, closed) `g0_closed.py`: closed curves exist in the class G = 0. Bishop curvatures (alpha cos s, -beta sin s)
  (nu = 1, eta^2 = alpha beta): the curve has 2-fold rotation axes at s = 0 and s = pi/2; it closes after q half-periods
  iff the two axes meet at angle pi p/q. Solutions (closure 1e-13, DOP853 rtol 1e-12):
    p/q = 1/3: (alpha, beta) = (0.635267314046, 2.330735742162), L = 3 pi, int tau = -3 pi
    p/q = 1/4: (0.939829371787, 2.237473992682);  2/5: (0.383786595945, 2.378216720325);
    p/q = 1/5: (1.115133847412, 2.163266407287);  further branches with larger alpha (8.548.., 1.2448..), ...
  (p/q = 1/2 degenerates to the planar figure-eight, alpha = 0, beta = j_{0,1} = 2.4048.)
  On these closed non-planar axes the formal vacuum expansion is quasisymmetric through second order
  (B = 1 + eta r cos + (eta r cos)^2/2), with nu L/2 pi = q/2 (iota_0 - N = q/2), elongation ~13 at q = 3.
- `g0_verify.py`: direct substitution (sympy, 50 digits) of x = x0 + r V1 + r^2 V2 + r^3 V3 on a G = 0 axis into the
  Boozer equations: E1 = O(r^3), E2, E3, E4 = O(r^4) for b20 = 1/2; E2 = O(r^3) only for b20 = 3/5. Independent of the
  recurrence logic: validates engine.py/engine2.py on a non-helical axis.
- NEXT: pressure/current engine (X28 (P2)-(P9)); the class G = 0 with current (tau = I2 - nu/kappa^2: Hasimoto function
  with two frequencies I2 +- nu) at third order: can I2, p2, I4 cancel the nu^2/kappa^2 term of Q3?
- Round 5 (pressure and current). `engine_p.py`: X28's pressure recurrence ((P2)-(P9), particular beta branch) in
  quadrupole variables, T := tau - I2 + nu/kappa^2 (same equation (K)); reproduces X28's circular pressure control
  (V2, V3, beta, all level-2/3 terminal coefficients zero) and reduces to engine2 in vacuum (exact).
  `engine_g0.py`: the same recurrence specialised to the class G = 0 (P = T = 0: tau = I2 - nu/kappa^2,
  kappa^2 = A + B cos(2 nu s); Bishop curvature K = e^{i I2 s}(alpha cos nu s - (i/alpha) sin nu s)); everything is a
  Laurent polynomial in kappa, linear in kappa'; levels 2-4 in 2 s (level 4 with beta3 = X28's control value).
- RESULT (exact symbolic, `g0_pressure.py`, `g0_pressure_solve.py`, `g0_level4.py`): on the class G = 0 with B != 0
    * Q2 = 0 identically iff b11 = 0, b20 = b02 + 1/2, b02 = -(2A^2 I2^2 nu^2 + 2A I2^2 - A nu^2 - 2 I2^2 nu^2 + 4 I2 nu - 1)/4
      given pp;
    * C3 = Q3 = 0 identically iff pp = nu (2A^2 I2^2 nu - A nu - 2 I2^2 nu + 4 I2)/2, c21 = c03 and explicit
      (c30, c12, j2 = -nu(2A I2^2 - 1)/4, I4): THE CLASS PASSES THIRD ORDER for every (nu, A, I2) (with pressure; in
      vacuum pp = I2 = 0 the kappa^-2 coefficient nu^2 of Q3 cannot be cancelled: Lemma 5). At I2 = 0 the axes are the
      vacuum G0 curves (closed ones exist) with p_psi(0) = -A nu^2/2 (eta = 1).
    * Level 4: of 41 coefficient equations 30 vanish identically; 4 are solved by e13 = e31 = c03; 5 are linear in
      (e40, e22, e04, pp2) with one compatibility determinant D4(nu, A, I2); 2 are multiples of one polynomial
      F4(nu, A, I2). So the class passes FOURTH order iff F4 = D4 = 0. Real solution curves exist (`g0_level4_curve.py`),
      e.g. A = 3/2: (I2, nu) = (0.3721432131, 0.7597458817) and (0.6163276825, 3.6476538398); F4 != 0 at I2 = 0 and at
      the mode-2 circle point (1, 1, 1) (consistent with X30).
  Direct-substitution checks: third order `g0p_verify.py` (first version ran out of memory in the general engine;
  superseded), fourth order `g0_level4_verify.py` (running).
- Round 6. `g0_direct.py` (exact, flint; independent of the recurrence logic): on the class G = 0 with pressure and
  current, x = x0 + V1 + .. + V5, beta1..beta3 substituted directly into E1..E5 (all constants random rationals, nu and A
  symbolic): E1 = 0 through degree 5, E3 through 5, E4 through 4, E5 through 3 identically, and
  [E2]_(n+1) = q {ODE_n/((n-1) nu) u^(n-1) + sum_(k>=2) c_k u^(n-1-k) v^k} for n = 2, 3, 4. So the level conditions are
  exactly the obstruction to P5 on this class: Theorems 6 and 7 are verified end to end (89 s).
  (The earlier sympy/50-digit version `g0_level4_verify.py` was too slow and had a bug; superseded. `g0p_verify.py`
  ran out of memory in the general engine; superseded.)
- Observation: on the class the solved constants give ln B = r cos(theta) + b02 r^2 + r^3[(c12 - b02) cos + c03 sin] +
  ..., i.e. c30 - c12 = 1/6, e13 = e31 = c03: ln B = f0(psi) + f1(psi) cos(theta - theta0(psi)) through the orders
  computed (to be tested at r^4 for e40, e22, e04 in g0_level5.py). In vacuum Delta(ln|B|) = -2 det(Hess_perp Phi)/|B|^2
  = |G|^2 on the axis, so G = 0 <=> Delta ln B = 0 on the axis.
- Closure scan along F4 = D4 = 0 (`g0_level4_closure.py`): first run diverged (fsolve jumped to nu ~ 0); being fixed.
- Round 7. `g0_direct.py 2 solved`: Theorem 6 constants at the rational point (nu, A, I2) = (3/7, 5/3, 2/5): [E2]_k = 0,
  k <= 4, exactly; [E2]_5 != 0. Closed curves with current: `g0_closed_I2.py` (q = 3: rho = I2/nu = 0, 0.2, 0.4, -0.2).
  Fourth-order locus: real points for A = 1.02 (I2 < 0), none for A = 1.05, 1.1, two branches for A >= 1.15
  (`g0_level4_closure2.py`); dist = 0 at two points of branch 1, angle/pi = 0.28582 and 0.65573 (not rational with
  small denominator): no closed fourth-order axis in the class (CLAIM). Fifth order (`engine_g0_5.py`, `g0_level5.py`):
  inconsistent along the whole sampled locus, residual minimum 0.0107 near A = 2.45 (CLAIM, 50 digits).
  The single-harmonic form of ln B holds through r^3 only (fails at r^4).
- theorem.md now has Sections 6-8 (pressure). NEXT: final result.md; data file for a closed third-order example.
- Round 8. `g0_rigidity.py` (exact): linearised third-order MHS tower about a G = 0 solution at a rational point:
  nullity 6 for all M >= 15, of which one is the unconstrained top jet dT_M; true solution space = class (4) + gauge
  (1). The class is isolated (Lemma 9). `closed_example.py` -> runs/closed_examples.json (three closed 3-period axes
  with all third-order constants). result.md written. theorem.md Sections 0-9.

## Reproduce (all with `SW_MEM_GB=2 swarm/sw run M23 swarm/M23/<script>`; seconds unless noted)
- engine.py (self-test vs X28 helix control); show2.py, separants.py, const_coeffs.py (explicit Q2, separants, constants)
- engine2.py (quadrupole variables), engine3.py + xi.py (reduction mod Q2, Xi-hat -> runs/xi_polys.txt), xi_load.py
- helix_lin.py, helix_rigidity.py [n seed] (Lemma 4)
- g0_class.py, g0_check.py, g0_verify.py (Lemma 5; g0_verify ~1 min), g0_closed.py p q (closed vacuum curves, ~5 min)
- engine_p.py (pressure engine + controls), engine_g0.py, engine_g0_5.py (class engines, levels 2-5, ~1 min)
- g0_pressure.py, g0_pressure_solve.py (Theorem 6), g0_level4.py -> g0_level4_solve.py -> g0_level4_curve.py (Theorem 7)
- g0_direct.py [seed] [solved] (independent exact check through P5, ~90 s)
- g0_closed_I2.py p q [rho..], g0_level4_closure2.py [A..], g0_level4_closure3.py (closure, Section 8)
- g0_level5.py A I2guess nuguess ... (fifth order at points of the locus, ~70 s), outputs in runs/g0_level5_scan*.txt
- g0_rigidity.py [M] (Lemma 9), closed_example.py (runs/closed_examples.json)
- flow_np.py, search_local.py, refine_local.py (float64 search for vacuum third-order solutions; inconclusive)
- superseded / not to be used as evidence: flow_num.py (jax, needs > 2 GB virtual), g0p_verify.py (out of memory),
  g0_level4_verify.py (slow sympy version with a bug), g0_level4_closure.py main (continuation diverges; its
  function lines() is used by the others)

## Status line
FINISHED 15 Nov: see result.md. Not done: vacuum third order on general axes (reduced to the tower of Theorem 3),
exact elimination for the fifth order on the class, the secondary flux-torus item.
