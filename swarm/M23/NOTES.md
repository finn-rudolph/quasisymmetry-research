# M23 working memory

**Status (15 Nov, start):** reading done (X28 theorem/vacuum/higher/pressure/audit, referee M1 M3 M4 M10 X8 X28 X30,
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
