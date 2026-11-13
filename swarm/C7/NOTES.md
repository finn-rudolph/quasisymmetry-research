# C7 NOTES (vacuum and force-free fields)

## Final summary (C7 stopped on request, 2026-11-12 late evening)

No quasisymmetric non-symmetric vacuum or force-free field was found. Four sub-cases are closed; three stay open.
"Weak QS" below = the |B| profile along the field lines of one flux surface is the same up to a shift of the
potential; it is implied by the triple-product, two-term, Boozer and symmetry-field forms, and it allows profile
functions that differ from line to line (C1's caveat for closed lines with rational iota).

### Results (with evidence level and hypotheses)

1. **LEMMA, resonant vacuum fields.** chi in C^2 on a connected open set of R^3, Laplace chi = 0 and
   grad chi . grad|grad chi|^2 = 0  =>  chi = a x3 + b or a(phi + lam x3) + b after a rigid motion. So a vacuum field
   with B.grad|B| = 0 is uniform or a(e_phi/rho + lam e_z): Euclidean-symmetric. Hypotheses: vacuum, |B| constant
   along every field line; NO closed-line, nested-surface or compactness hypothesis.
   Evidence: proof by hand + exact computer algebra (sympy over Q; 25 checks, ALL PASS). The planar case and the
   final uniqueness step are by hand. Not refereed by P1/P2.
   Files: `resonant_vacuum_lemma.md` (proof), `ph_proof.py` (certificate, 50 s); exploration `ph_frame.py`,
   `ph_chain.py`, `ph_elim.py`, `ph_full.py`, `ph_cases.py`, `ph_caseA.py`, `ph_W3.py`.
2. **LEMMA, formal rigidity of grad(phi).** A formal family chi = phi + sum eps^j chi_j of harmonic functions on an
   axisymmetric solid torus, with flux functions psi(eps) -> psi0(R,Z) (nested closed contours, d_Z psi0 not
   identically 0) and the triple-product form of QS to all orders, is a rigid motion of grad(phi) to all orders.
   Hypotheses: vacuum, solid torus, family smooth in eps with a first non-rigid Taylor term (families singular
   at eps = 0 are not covered). Evidence: proved by hand (elementary); first order = Plunk-Helander 2018.
   Not refereed. File: `toroidal_seed_rigidity.md`.
3. **LEMMA, Weierstrass / harmonic-morphism vacuum class.** zeta(x) from N(zeta).x = g(zeta), B = grad Im F(zeta),
   F and g arbitrary holomorphic (Lopez arXiv:2610.29921 = log zeta with a cubic g, and his configurations A-D).
   On a region filled by compact invariant tori (then all lines are closed), weak QS for ANY choice of flux
   function psi(lambda, beta) forces g = translation and B = c grad(phi).
   Evidence: proof by hand; every formula of the set-up checked to 1e-40 (mpmath, random Laurent polynomials g),
   the final algebraic step exact (sympy). Not refereed.
   Files: `harmonic_morphism_class.md` (proof), `hm_class.py` (PASS).
4. **DEAD (numerical), Sengupta et al. vacuum families** (arXiv:2610.28466, `refs/vacuum_nested_surfaces.tex`):
   not QS off the axis. Normalised triple product (n x grad F).grad G/(norms), F=|B|^2, G=B.grad F, with the exact
   label direction n: rms 0.17-0.48 on 3000 points for the paraboloidal (iota = 1/sqrt5) and ellipsoidal reference
   members, plain and Gardner-deformed (eps = 0.05, 0.1); div B, B.grad psi ~ 1e-13. Parameter scan
   (m, m_g, u0, v0, delta, N = 1, 2, eps): 2400 random members, rms >= 0.10; Nelder-Mead minima 0.02-0.18, all at
   degenerate-modulus edges (near-symmetric limits). Hypotheses: non-resonant weak QS, float64, local test.
   NUMERICAL ONLY. Files: `vns_jax.py`, `vns_test2.py`, `vns_scan.py`, `vns_scan.txt`, `vns_scan.json`.

By-products: along the field lines of a resonant vacuum field N + 4k^2 is conserved; the published label of the
Sengupta fields has a label-free normal n = (bA, -eA, e^2 - b^2) valid for any profiles (used for Gardner members).

### Still numerical or unrefereed
- Item 4 above is numerical. Items 1-3 have written proofs but no referee has read them.
- `vqs_jets.py` / `vqs_search.py` (ansatz-free jet search, see below): validated (`vqs_validate2.py`: exact symmetric
  polynomial jet gives |T3| = 4e-14, Killing defect 1e-16; non-symmetric 29 / 0.30). The first search run
  (N = 13) was stopped after ONE random start: it converged (|T3| 1.6e4 -> 9e-25, 105 evaluations) to a JUNK jet:
  coefficients ran to norm 7e5, rank defect |grad F x grad G| = 3.5e-8, |G|/|F| = 1e-4, Jacobian nullity 175,
  Killing defect 0.06-0.29 (meaningless on a degenerate jet). So the plain search is attracted by the degenerate
  branches; it needs a normalisation that keeps grad F x grad G away from 0 (e.g. fix a second-order coefficient
  and add a bound on |y|, or deflate G = k(F)). No claim rests on this run.

### Open cases in this lane, and the first step for each
1. **Non-resonant vacuum fields far from grad(phi), outside the harmonic-morphism class.** psi-free formulation
   (derived here, not yet used): for any field, weak QS with grad F x grad G != 0 is equivalent to
   T3 := det(grad F, grad G, grad H) = 0, F = |B|^2, G = B.grad F, H = B.grad G (then any first integral psi(F,G)
   of dF/dtau = G, dG/dtau = h(F,G) is a flux function). For vacuum this is ONE fourth-order equation for a
   harmonic function chi. First step: run `SW_MEM_GB=5 swarm/sw run C7 swarm/C7/vqs_search.py 13 8 0.5 1.0`
   (Levenberg-Marquardt on harmonic jets of degree N, 192 unknowns against 220 equations at N = 13), read the
   Killing defect of each converged jet, discard the junk branches (rank defect grad F x grad G = 0, where G = k(F)
   and |B| is monotonic along lines; resonant G = 0), and confirm survivors at N + 2. The one start evaluated so
   far went to the junk branch, so first add a normalisation against it (see above).
   Also: vacuum needs a regular axis (a zero-field axis would need a non-zero circulation on small poloidal
   loops), so the Garren-Boozer overdetermination applies; P2's near-axis tower specialised to vacuum
   (Laplace's equation in Mercier coordinates) is the route to a proof.
2. **R-separable coordinates / Whittaker integrals.** Only the Sengupta paired construction (two Whittaker-Bergman
   blocks on confocal quadrics) was tested, numerically. First step: write the potential as Im[F1(u + i zeta) +
   F2(v + i zeta)] with general profiles on the ellipsoidal/paraboloidal webs (formulas in `vns_jax.py`), impose
   T3 = 0 as an ODE condition on the profiles instead of scanning the elliptic-function family; then cyclidic
   (R-separable) webs. The harmonic-morphism lemma covers single blocks only.
3. **Constant-lambda force-free fields** (curl B = lam B, superpositions with different symmetry axes): not
   started. First step: T3 test (file `vqs_jets.py` gives the psi-free condition; replace the harmonic jet by a
   Beltrami jet) on sums of two Lundquist / Chandrasekhar-Kendall modes with different axes, and the
   prolongation count for {curl B = lam B, T3 = 0} at such a sum. C3's Theorem B already covers force-free fields
   with B.grad|B| = 0.

---- (history below) ----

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
