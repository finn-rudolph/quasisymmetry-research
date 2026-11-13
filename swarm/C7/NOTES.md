# C7 NOTES (vacuum and force-free fields)

Status: round 6 (after 2nd restart, 23:25). Items 1, 2, 3, 6 done. Next: item 4 (Whittaker / separable, psi unknown), item 5 (force-free superpositions). Item 3 DONE (LEMMA, `resonant_vacuum_lemma.md`, certificate `ph_proof.py` ALL PASS). (old status: round 3.) Item 1 done for reference members (not QS). Item 3 (resonant vacuum classification) in
progress by moving-frame prolongation (`ph_frame.py`), going well. Parameter scan of item 1 running.

## Done

### Item 1: Sengupta et al. vacuum families (refs/vacuum_nested_surfaces.tex) are not QS off the axis
- Files: `vns_jax.py` (JAX implementation in web coordinates (u,v,zeta); Jacobi functions by AGM),
  `vns_test2.py` (test), `vns_scan.py` (parameter scan, output `vns_scan.txt/json`).
  `vns_fields.py`/`vns_test.py` = sympy version, too slow (expression swell), abandoned.
- Label-free trick: the label is conserved for any web metric, so grad psi || n = (bA, -eA, e^2-b^2) in
  covariant (u,v,zeta) components (b = Im p1, e = Im p2, A = Re(p1+p2)); verified n || grad psi to 1e-12 for
  undeformed profiles and Frobenius-integrable for Gardner-deformed ones.
- Result (numerical, float64, 3000 random points within r<0.02,0.1,0.3 of the axis in (u,v), all zeta):
  normalised triple product Tnorm = (n x grad F).grad G/(|n||grad F||grad G|), F=|B|^2, G=B.grad F:
  rms 0.26-0.32 (paraboloidal reference, iota=1/sqrt5), 0.48 (ellipsoidal reference); Gardner eps=0.05, 0.1:
  0.17-0.26 (parab), 0.43 (ellip). div B ~1e-13, B.grad psi ~1e-13. => NOT quasisymmetric.
- Scan over (m, m_g, u0, v0, delta, N=1,2, eps in [-.25,.25]) finished (`vns_scan.txt`, `vns_scan.json`):
  300 random members per (geometry, N, plain/Gardner): rms Tnorm min 0.10-0.22, median 0.33-0.36. Nelder-Mead
  from the 4 best of each: minima 0.024-0.18, all at the edge of the parameter box (m -> 0.002 or
  m_g -> 0.998/0.002, i.e. degenerate moduli); smallest 0.024 at ellip m_g=0.996 with Bvar 0.05 (near-symmetric,
  spheroidal limit). No interior zero: the residual only falls towards degenerate limits.

### Item 3: resonant vacuum (B = grad chi, B.grad|B| = 0), in progress
- Literature: such chi are "perfectly harmonic" (Hoppe-Tkachev arXiv:1708.05397: harmonic + infinity-harmonic
  = p-harmonic for two p). In R^2 classified by Aronsson 1967 (affine or polar angle). In R^3 only the examples
  x3, arctan(x2/x1), x3 - arctan(x2/x1) are listed there; no classification stated. 2D proof (mine, 3 lines):
  chi = Re F, condition is Re((1/F')') = 0, so 1/F' = i c z + d.
- Verified: div(grad chi/|grad chi|) = 0 (level sets minimal), |grad chi| const along field lines, field-line
  curvature vector = grad ln B (tangent to the level sets).
- Lapse w = 1/B is a Jacobi field on each leaf: Delta_M w + |A|^2 w = 0 (C1); and t-independence gives
  (C2): h^{ij} nabla_i nabla_j w^{3/2} = 0  <=>  e3(k) = (b1^2 - b2^2)/4.
- Moving frame: e3 = n, e1,e2 principal directions of the leaf (curvatures k,-k), (b1,b2) = grad ln B,
  w_1^2 = p th1 + q th2 + r th3. Hand-derived structure equations are in the docstring of `ph_frame.py`;
  the script re-derives (C2) from commutators, then
  r1,r2,r3 = e_a(r) explicit; algebraic condition
  (C3): -k(b1^2+b2^2) + 2 b1 b2 r - 4k(b1 q - b2 p) + 4k^3 - 8 k r^2 = 0,
  and r-commutators give a = e1(p), c = e1(q) and one more condition. Next: close the system (Groebner),
  compare with the helicoid family chi = c(phi + lambda z) (expected: 2-dim variety of invariants).

### Item 3 progress (round 3, after restart): classification nearly closed, machine-assisted
Files: `ph_frame.py` (stage A: C2, r-table, C3), `ph_chain.py` (e3-chain C3..C7), `ph_elim.py` (Q from C3, P from
C4 with coefficient 32k^2*coefP, coefP = N r + b1 b2 k, N = b1^2+b2^2), `ph_full.py` (16 compatibility conditions
as rational functions of z=(k,b1,b2,r)), `ph_cases.py`, `ph_caseA.py`, `ph_W3.py` (50-digit check).
Notation: X = b1^2-b2^2, Y = 2 b1 b2. Facts found (all exact sympy unless stated):
- e3 k = X/4; e3 N = -2kX; so I1 = N + 4k^2 is constant along field lines. e3(b1,b2) = (r b2 - k b1, k b2 - r b1).
- Lemma R (hand): if b1/k and b2/k are constant on an open set then X = 0 (b1*e3(b1/k)+b2*e3(b2/k) = -X(1+N/4k^2)).
- If X = 0 on an open set (b1 = s*b2, s=+-1): e3(b1 - s b2) = 2 b1 (s r - k) so r = s k; then P = 0, Q = -k^2,
  p = s k^2/(2b), q = -k^2/(2b): exactly the helicoid values (hand-computed for chi = phi + lambda z:
  k = lambda/(1+lambda^2 rho^2) = r, b1 = b2 = -1/(sqrt2 rho (1+lambda^2 rho^2))). Finite-type uniqueness
  (frame ODE along curves) then gives chi = c*(phi + lambda z) + const.
- So the classification reduces to excluding X != 0. Generic branch (coefP != 0): E_p3 = b1*F4*G9,
  E_q3 = b2*F4*G9 with F4 = 32k^2r^2 - (N+4k^2)^2 - Y^2/2.
  Case B (G9 = 0): Res_r(G9,G11), Res_r(G9,G13) have coprime remaining factors => (b1/k,b2/k) finite => Lemma R.
  Case A (F4 = 0, which is e3-invariant): projection lies in g6 = 9N^3-60N^2-128N+1024-168Y^2 = 0 (k=1);
  e3(g6) = 28 k X T with T = 24krY-3N^2-3Y^2+4k^2N+64k^4; on W3={F4=0,T=0} all 16 conditions and e_a(F4), e3(T)
  vanish (50 digits) but e1(T), e2(T) do not => finite => Lemma R. (to be made exact in ph_proof.py)
  Branch coefP = 0: still to do.
- k = 0 everywhere (planar leaves): by hand, pencil of planes or parallel planes (n''(t) || n(t)).
- beta = 0 on an open set: Bochner, Hess chi = 0.
DONE: `ph_proof.py` (25 exact checks, ALL PASS, 50 s) and `resonant_vacuum_lemma.md` (full proof text).
Branch coefP = 0 closed too (step 6).

### Item 6: formal rigidity of grad(phi) (round 4) -- LEMMA, `toroidal_seed_rigidity.md`
Any formal family chi = phi + sum eps^j chi_j with nested surfaces psi -> psi0(R,Z) and triple-product QS is a
rigid motion to all orders: leading non-rigid term chi_n must satisfy d_phi^2 chi_n = R d_R chi_n (because iota ~
eps^{2n}), and with Laplace only m=+-1, (a+bZ)cos(phi-phi0)/R survive. First order = Plunk-Helander 2018.

### Item 2/4: harmonic-morphism (Weierstrass) vacuum class -- LEMMA, `harmonic_morphism_class.md`, `hm_class.py` PASS
Class: zeta(x) defined by N(zeta).x = g(zeta), N = (1-zeta^2, i(1+zeta^2), 2 zeta) (Baird-Wood; fibres are straight
lines with direction n(zeta)); chi = Im F(zeta) is harmonic for any holomorphic F, g. Lopez = F = log zeta,
g = c2 z^2 + c3 z^3 + c4 z^4. Derived:
- x = x0 + t n, x0 = Re(g conj N)/(1+|zeta|^2)^2, D = dG/dzeta = E + 2t, E = g' - 2 conj(zeta) g/(1+|zeta|^2).
- |B|^2 = |F'|^2 (1+|zeta|^2)^2 / ((2t + Re E)^2 + (Im E)^2). Im E = twist of the line congruence.
- field lines: zeta follows Re F = lambda; t = beta - kappa, d kappa = -2 Re(g d conj(zeta))/(1+|zeta|^2)^2;
  lines closed iff the twist Im E averages to zero over the region between level curves.
- weak QS for any psi(lambda,beta): B^-2 = a (beta + A/2)^2 + c^2/M is quadratic in beta. Fourier analysis in chi
  => a(u,chi) (the conformal factor of the round sphere in the coordinate F = u + i chi) must be
  a0(u) h(chi - chi1(u)); Liouville equation + periodicity => h const => F = log zeta up to rotation; then
  A_n = 0 (n != 0) and c^2 independent of phi => g = real translation => B = grad(phi).
DONE: formulas verified to 1e-40 (5 random Laurent polynomials g), algebra of the last step exact; proof written.
Covers every (F, g) incl. Lopez configurations A-D; handles C1's caveat (per-line profile shifts, any psi(lambda,beta)).

## Dead ends
- sympy symbolic differentiation of the Sengupta fields: too slow (>10 min); use JAX.
- JAX compile of the third-order (psi-free) test det(grad F, grad G, grad H) needs > 3 GB; optional flag
  `with_T3` in `vns_jax.diag`, not used.

## Next
1. (done) resonant vacuum lemma.
2. Item 6: weakly non-axisymmetric vacuum around grad(phi) (second-order averaging; QS count).
3. Item 5: constant-lambda force-free superpositions.
