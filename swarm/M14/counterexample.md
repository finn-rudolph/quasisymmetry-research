# M14: Conjecture T is false as stated (translation-invariant counterexamples)

Conjecture T (C4, `swarm/C4/NOTES.md`; M14 brief): strong quasisymmetry of a unit field n without |B| (u with
div u = 0, [u, n] = 0, S_u n = 0) with twist tau = n.curl n != 0, curvature kappa != 0 and div n != 0 forces u Killing.

**Counterexample (local, analytic).**  There is a finite-dimensional family of pairs (n, u), both independent of z,
with tau, kappa, div n (and C4's extra quantity n(u.n)) all non-zero and S_u != 0.  For each of them
B = Phi(psi) n / j(t) is a divergence-free strong-QS field (Burby's definition) with J.B = |B|^2 tau != 0 and |B| not
constant on the flux surfaces.  Every member has the Killing symmetry d_z of n, its metric-free invariants have rank 1,
and its flux surfaces are graphs z = const + U(s) + V(t) (translates of one surface): nothing toroidal.

## Construction (by hand; verification below)
Write n = (nbar, n3)(x, y), u = (ubar, u3)(x, y).  The equations reduce to (2D, z-independent):
- div ubar = 0;  [ubar, nbar] = 0;  ubar(n3) = nbar(u3) (third component of [u,n]);
- S_u n = 0  <=>  nbar . grad u3 = 0  and  Sbar nbar = -(n3/2) grad u3  (Sbar = 2D strain of ubar).
Hence Sbar(nbar, nbar) = 0, ubar(|nbar|) = 0 (so n3 = sqrt(1 - |nbar|^2) is ubar-invariant), and u3 exists iff the
1-form -(2/n3) (Sbar nbar)^flat is closed.

Chart: ubar = d_s, nbar = d_t (they commute), X(s,t) the planar map.  Then div ubar = 0 <=> j = det(X_s, X_t) = j(t);
Sbar(nbar,nbar) = 0 <=> |X_t|^2 = e(t); and in (s,t) the 1-form is -(1/n3) d_s(X_s.X_t) ds, closed iff
d_s(X_s.X_t) = n3(t) F'(s) for some F.  Put h = e^{-1/2} > 1, g = sqrt(h^2 - 1) (so n3 = g/h), T = (cos th, sin th),
N = (-sin th, cos th), X_t = T/h, X_s = a T + b N with b = b(t) (= -j h).  Then a = F(s) g(t) + G(t), and X_st = X_ts
reads a_t = b th_t, a th_t + b' = th_s / h.  So th_t = (F g' + G')/b, th_s = h (a th_t + b'), and th_st = th_ts is

    F'(s) g'/b = alpha2'(t) F^2 + alpha1'(t) F + alpha0'(t),
    alpha2 = g g' h / b,  alpha1 = (g G)' h / b,  alpha0 = (G G'/b + b') h.

For non-constant F (otherwise S_u = 0) this holds iff F' = c2 F^2 + c1 F + c0 (Riccati, constants c_i) and

    (1) (h^2 h' / b)' = c2 g'/b,   (2) ((g G)' h / b)' = c1 g'/b,   (3) ((G G'/b + b') h)' = c0 g'/b,

a regular second-order ODE system for (h, G, b) (solvable for h'', G'', b''): 6 initial values + 3 constants.
Then u3 = -F(s), n3 = g/h, and in the chart (s, t, z):  u = d_s - F(s) d_z,  n = d_t + n3(t) d_z,
metric = X^*(dx^2 + dy^2) + dz^2.  Checks in the chart: [u, n] = 0; div u = 0 (density j(t)); (L_u g)(n, .) = 0
((L_u g)_st + (L_u g)_sz n3 = F' g/h - F' g/h = 0); L_u g != 0 ((L_u g)_ss = 2 a F' g).

Invariants: n^flat = (a/h) ds + h^-2 dt + n3 dz, n^flat ^ d n^flat = -n3^2 (G/g)' ds^dt^dz, so
tau = -n3^2 (G/g)'/j (twisted iff G/g is not constant; G = 0 gives untwisted members); div n = j'/j;
kappa = (X_tt, n3'); c = u.n = G/h, so n(c) = (G/h)' (C4's version of T also fails).
QS field: psi = z + int F ds - int n3 dt is u- and n-invariant; B = Phi(psi) n / j(t) has div B = 0, [u, B] = 0,
S_u B = 0, u(|B|) = 0, and |B| = Phi/j varies along the lines when div n != 0.

## Sub-family with an arbitrary function (|nbar| constant)
If g' = 0 (h, n3 constant) the compatibility condition no longer constrains F: it only requires
gG'h/b and (GG'/b + b')h constant, i.e. G' = k1 b, b' = k0 - k1 G:  G = R cos(k1 t + phi) + k0/k1,
b = -R sin(k1 t + phi), theta = k1 t + h int_0^s (k1 g F + k0) ds', and F(s) is ARBITRARY.  Here tau = n3^2 k1 h/g
(constant, non-zero), div n = k1 cot(k1 t + phi), kappa = (k1/h) N.  Verified by `zfam2.py` (F = 1/2 + s + s^3/3 - s^4,
not Riccati): Cartesian residuals zero to level 7 at both primes, twist, kappa, div n, S_u non-zero.
So the counterexamples depend on a function of one variable.

## Verification (exact, two primes)
`zfam.py`: solves (1)-(3) and the Riccati equation as exact series (c = (1/3, -2/5, 1), h(0) = 5/4, h'(0) = 1/2,
G = 1/2 - t/3 + ..., b = 2 + t/7 + ..., F(0) = 1/2), integrates theta and X, inverts the Jacobian of X and checks the
CARTESIAN equations |n|^2 = 1, S_u n = 0, div u = 0, [u, n] = 0: all coefficients zero to degree 7 (mod 67108859) and
degree 8 (mod 33554393); at the base point twist, kappa, div n and S_u are non-zero (both primes).

## Consequences
1. Conjecture T as stated (and with C4's extra condition n(C/|B|) != 0) is false.
2. The counterexamples have a Killing symmetry of n.  For a quasisymmetric field on nested tori with irrational
   surfaces this cannot happen unless B itself is Euclidean-symmetric: a Killing flow preserving n maps each torus
   (closure of any line on it) to a torus of the family enclosing the same volume, hence to itself; then |B|, fixed on
   each torus up to one constant by div B = 0 (n(ln|B|) = -div n), is invariant too.  So the relevant statement for
   class (b) is the refinement
   **T'**: twist, curvature, div n != 0 and n without Killing symmetry (e.g. metric-free invariants of rank 2,
   symmetry algebra of the frame (n, nu, [n,nu]) one-dimensional) => u Killing.
3. Force balance for B = Phi(psi) n/j: J x B = grad p gives B.grad C = -u.(J x B) = 0 for C = u.B = -Phi G/b, i.e.
   G = const * b.  Impossible in the arbitrary-F sub-family (G/b = -(cos A + k0/(k1 R))/sin A is never constant);
   in the Riccati family it adds an algebraic constraint to the ODE system (3 ODEs for 2 functions); not pursued
   further, since the flux surfaces are graphs anyway.
