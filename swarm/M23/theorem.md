# M23: the vacuum near-axis conditions as a dynamical system for the axis

All statements concern **formal** near-axis (Boozer) expansions in the sense of X28's Theorem A
(`swarm/X28/theorem.md`): a smooth regular axis arc with curvature kappa > 0, B0 = 1, psi = r^2/2, eta != 0, helical
on-axis transform nu != 0, prescribed quasisymmetric strength coefficients. They are not statements about convergent
fields; an obstruction to the formal expansion is an obstruction to a smooth field with a regular axis.

Evidence labels: **exact** = identity of polynomials with rational coefficients, checked by the cited script
(python-flint, `fmpq_mpoly`), the scripts being part of the proof; hand steps are written out.

## 0. Normalisation and notation

X28's hierarchy is used with two normalisations, both without loss of generality.

* g = 1: the Boozer angle phi is replaced by arclength s = g phi along the axis. Then nu is the helical transform per
  unit length, nu = (iota_0 - N) 2 pi / L for a closed axis of length L, and the higher shear constants scale likewise.
* eta = 1: under the scaling x -> x/eta one has (kappa, tau, nu) -> (kappa, tau, nu)/eta, r -> eta r, B_n -> B_n/eta^n.
  The sign of eta is the gauge theta -> theta + pi. All formulas below are for eta = 1; "a = 1/kappa, d = kappa,
  b = kappa sigma".

Frame (n, b, t), Frenet equations t' = kappa n, n' = -kappa t + tau b, b' = -tau n. First order (X28):
x1 = a u n + (b u + d v) b, u = cos theta, v = sin theta, and the Riccati equation
sigma' + nu (1 + sigma^2 + a^4) + 2 tau a^2 = 0. Prescribed constants: b2 = b20 u^2 + b11 u v + b02 v^2,
b3 = c30 u^3 + c21 u^2 v + c12 u v^2 + c03 v^3, shear j2 = iota_2. Level-n conditions (X28 (H6)): with
R_(n+1)^* = sum c_k u^(n-1-k) v^k, f_n = (n+1) c1/[n(n-1) nu d], c_2 = ... = c_(n-1) = 0 and
(n-1) nu c0 + c1' + 2(a'/a + nu sigma) c1 = 0. Names: Q2 (the level-2 equation), C3 := c_2 at level 3, Q3 (the level-3
equation).

`engine.py` implements X28's recurrence (RZ), (RX), (RY), (H3)-(H6) with kappa, tau, sigma as jet variables and
reproduces X28's exact helical control (V2, R3 = 0, the R4 baseline) (`engine.py`, self-test).

## 1. First order in quadrupole variables (exact, by hand)

Define

    P := kappa'/kappa - nu sigma,        T := tau + nu/kappa^2,        Theta := (P^2 + T^2)/2.

**Lemma 1.** (i) With D1 = (d/ds + nu d/dtheta) x1, the normal part of D1 is G x1 with the symmetric traceless matrix
G = [[-P, -T], [-T, P]] in the basis (n, b), and D1 . t = -u. In a vacuum field B = grad Phi with |B| = 1 on the axis,
D1 is the first-order part of B/|B|^2, so G is the normal block of the Hessian of the potential on the axis:
in the frame (n, b, t), Hess Phi = [[-P, -T, kappa], [-T, P, 0], [kappa, 0, 0]], |Hess Phi|^2 = 4 Theta + 2 kappa^2.

(ii) The map (kappa, tau, sigma) -> (kappa, P, T) is invertible, sigma = (kappa'/kappa - P)/nu, tau = T - nu/kappa^2,
and the Riccati equation is equivalent to

    kappa'' = 2 P kappa' - (P^2 - P' + nu^2) kappa + nu^2/kappa^3 - 2 nu T/kappa.                      (K)

(iii) In a parallel (Bishop) normal frame, with the complex notation K = k1 + i k2 for the curvature vector (Hasimoto
variable), M for x1c = a n + b b, and Gamma for G (G v = Gamma conj(v)), first order is the linear system

    K' = -Gamma conj(K) - i nu M,     M' = Gamma conj(M) - i nu K,     Re(K conj(M)) = 1,

equivalently K = (e^{-i nu s} w+ + e^{i nu s} w-)/2 with w+' = -Gamma conj(w-), w-' = -Gamma conj(w+),
|w+|^2 - |w-|^2 = 4. (x1s = d b is the curvature vector turned by 90 degrees; x1c - i x1s, times e^{i nu s}, solves the
linearised field-line equation zeta' = G zeta.)

*Proof.* x1c = (a, b), x1s = (0, d) in (n, b). D1 = (x1c' + nu x1s) u + (x1s' - nu x1c) v with the Frenet derivative.
Normal components: x1s' - nu x1c = (-(d tau + nu a), d' - nu b) = d (-T, P) = G x1s, using a d = 1 and b = d sigma.
x1c' + nu x1s = (a' - tau b, b' + tau a + nu d). G x1c = (-P a - T b, -T a + P b); -P a - T b = a' + nu sigma a - tau b
- nu a^2 b = a' - tau b (as a^2 b = a sigma); and b' = (kappa'/kappa) b + d sigma' = (kappa'/kappa) b - nu d - nu d
sigma^2 - nu a^3 - 2 tau a by the Riccati equation, so b' + tau a + nu d = (kappa'/kappa) b - nu sigma b - nu a^3 - tau a
= -T a + P b. Tangential: -kappa a u = -u. In vacuum Dx = sqrt(g) B = B/|B|^2 (g = 1), whose first-order part at the
point x0 + r x1 is (x1 . grad) B - 2 (x1 . grad|B|) t = Hess Phi x1 - 2 kappa X1 t, and Hess Phi(t, .) = grad_t B =
kappa n; this gives (i). (ii): substitute sigma = (kappa'/kappa - P)/nu and tau = T - nu a^2 in the Riccati equation.
(iii): k = kappa n, m = x1c; (i) reads m' = G m - nu J k and (J k)' = G J k + nu m for the normal connection, with J
the rotation by 90 degrees and J G = -G J; k . m = 1. QED

Remark (Hill form). With E = exp(nu int sigma): E'' + V E = 0, V = nu^2 (1 + a^4) + 2 nu tau a^2 = nu^2 - tau^2 + T^2;
a periodic sigma is a positive Floquet solution E; X28's weight is M = a^2 E^2 and M'/M = -2P.

## 2. Second order (exact: `engine2.py`)

**Theorem 2.** In the variables (kappa, P, T), with w = kappa'/kappa = P + nu sigma,

    Q2 = (8/3) Theta'' + (4/3) w (Theta' + 2 P Theta) - (20/3) P Theta' - (8/3) P^2 Theta
         + [(16/3) nu^2 a^4 + (4/3) nu^2 - 8 nu a^2 T] Theta + (4/3) nu a^2 (P' T - P T') - 4 nu T
         + (2/3) kappa^2 [P' - 2 P^2 + w P + w^2] - (1/3) nu^2 kappa^2 + (2/3) nu^2 a^2
         + b20 [ -(4/3) nu^2 a^2 + (2/3) nu^2 kappa^2 - (4/3) kappa^2 (w - P)^2 + (16/3) nu T ]
         + b02 [  (2/3) nu^2 a^2 - (4/3) nu^2 kappa^2 + (2/3) kappa^2 (w - P)^2 - (8/3) nu T ]
         + b11 [ -4 nu a^2 P - 4 (w - P) T - 2 nu kappa^2 (w - P) ].

So the second-order condition is a single scalar ODE which is of second order in the quadrupole and determines
Theta'' = (|G|^2/4)'' from (kappa, kappa', P, P', T, T'); it is linear in P'' and T'' with coefficients (8/3)(P, T).
In the original variables Q2 has order 3 in kappa and 2 in tau and is linear in kappa''' and tau'' with coefficients
(8/3) kappa^-2 (kappa' - nu kappa sigma, nu + kappa^2 tau) (`show2.py`, `separants.py`).

*Proof.* `engine2.py` runs X28's recurrence with the derivation defined by (K); its output Q2 (44 terms) is the
displayed expression term by term (the grouping is checked in `NOTES.md`/by expansion). QED

## 3. Third order: a flow on a seven-dimensional state space and one constraint (exact: `engine3.py`, `xi.py`)

Let y = (kappa, kappa', P, P', P'', T, T') (equivalently: kappa, kappa', kappa'', kappa''', tau, tau', sigma).

**Theorem 3.** On an interval where kappa > 0 and T != 0 the vacuum conditions of X28's Theorem A through third order
(Riccati, Q2, C3, Q3) are equivalent to: y is an orbit of the vector field X = X(nu, b2, b3, j2) given by (K) and

    T''  = T2(y)   := -(3/8) (Q2 - (8/3) T T'')/T,
    P''' = P3(y)   := -C_b(y)/S(y),      S = (P^2 + T^2)/T = 2 Theta/T,

and the orbit lies in the hypersurface Xi-hat(y) = 0. Here C3 = S P''' + C_b after elimination of T'', T''', T''''
with Q2 (the terms in P'''' cancel identically), Q3 - 2 sigma (C3)' = Xi_a P''' + Xi_b after the same elimination (the
terms in P^(5) and P'''' cancel identically), and Xi-hat = S Xi_b - Xi_a C_b is a polynomial in y, 1/kappa, 1/T, nu,
1/nu and the constants (1698 terms, degree 2 in P'', affine in (c30, c12, c21 - c03, j2), quadratic in b2). The
polynomials are in `runs/xi_polys.txt`.

Consequently every solution is determined by seven numbers and the constants; the constraint must hold with all its
derivatives along X: xi_k := X^k(Xi-hat) = 0, k = 0, 1, 2, ...

*Proof.* Q2 is linear in T'' with coefficient (8/3) T (Theorem 2), so Q2 = 0 on the interval is T'' = T2(y), and
then all derivatives of Q2 vanish, which justifies replacing T^(k), k >= 2, in C3 and Q3 by the corresponding
functions of lower jets. `engine3.py` runs the recurrence with the derivation T' -> T1, T1' -> T2(y): the reduced Q2
is 0, the reduced C3 has P-order 3 and is linear in P''' with coefficient S = T^-1 P^2 + T, the reduced Q3 has P-order 4
with P''''-coefficient 2 sigma S. `xi.py` forms Xi = Q3 - 2 sigma D(C3) (P-order 3, linear in P''') and Xi-hat. Given
C3 = 0 identically, D(C3) = 0, so Q3 = 0 iff Xi = 0 iff Xi-hat = 0 (S != 0). The constants: `const_coeffs.py`
shows that C3 and Q3 are affine in (c30, c21, c12, c03, j2) and depend on c21, c03 only through c21 - c03
(c21 + c03 is the gauge theta -> theta + const psi, which adds const (u^2 + v^2) v to b3). QED

Remarks. (a) The reason for the cancellations: in the original variables the separants (coefficients of the top jets
kappa^(N), tau^(N-1)) of Q2, C3, Q3 are all proportional to (kappa' - nu kappa sigma, nu + kappa^2 tau)
= kappa^2 (dTheta/dkappa', dTheta/dtau) (`separants.py`): the top jets enter only through derivatives of Theta.
(b) If T vanishes identically on an interval and P does not, the same reduction works with the roles of P and T
exchanged; the case P = T = 0 identically is Lemma 5.
(c) Count. Extended space (y; nu, b20, b11, b02, c30, c12, c21 - c03, j2) has dimension 15; the helices (fixed points
of X, kappa and tau constant) form a 7-parameter family in it (kappa, sigma, nu, b11, b02, c12, c21 - c03 free). Each
xi_k is one more equation.

## 4. Helices are isolated (exact: `helix_rigidity.py`)

**Lemma 4.** Let p be a helix (a fixed point of X for constants c) and A = DX(p), xi = d Xi-hat(p). If the 7 x 7 matrix
with rows xi A^k, k = 0..6, is invertible, then there are neighbourhoods U of p and W of c such that for constants in
W every solution of the third-order system that meets U is a helix. The matrix is invertible at each of 6 random
rational helices (exact rational arithmetic), hence on a non-empty Zariski-open subset of the helix family.

*Proof.* At a fixed point d(X^k f) = df A^k. So xi_0..xi_6 have independent differentials in y at (p, c): by the
implicit function theorem their common zero set near (p, c) is a graph c' -> p(c'). A solution meeting U has its
whole orbit near p in that zero set while it stays in U; a single point p(c') can carry an orbit only if it is a fixed
point. Invertibility is an open algebraic condition on the (irreducible, rationally parametrised) helix family. QED

## 5. The class of vanishing on-axis quadrupole (exact: `g0_class.py`; independent 40-digit check `g0_check.py`)

**Lemma 5.** Suppose P = T = 0 on an interval (G = 0: tau = -nu/kappa^2, sigma = kappa'/(nu kappa)). Then
(i) kappa'' = -nu^2 kappa + nu^2/kappa^3, kappa'^2 + nu^2 kappa^2 + nu^2/kappa^2 = 2 nu^2 A, i.e.
kappa^2 = A + B cos(2 nu (s - s0)), A^2 - B^2 = 1 (eta = 1); equivalently the Bishop curvature vector runs on a centred
ellipse with uniform phase, k = alpha cos(nu s) e1 - (1/alpha) sin(nu s) e2;
(ii) Q2 = (2/3)(1 + b02 - 2 b20)(kappa'^2 + nu^2/kappa^2) - (1/3)(1 + 4 b02 - 2 b20) nu^2 kappa^2 - 2 nu b11 kappa kappa';
for B != 0 this vanishes iff b2 = u^2/2 (b20 = 1/2, b11 = b02 = 0), and then it vanishes identically: every such axis
satisfies the second-order condition exactly, with B = 1 + r cos theta + (r cos theta)^2/2 + O(r^3);
(iii) with b2 = u^2/2, C3 = 0 is equivalent to three relations among the constants, and

    Q3 = nu^2/kappa^2 + kappa^2 (3 nu j2 + 3 nu^2 c30 - 3 nu^2 c12 - nu^2/2) - 3 nu (c21 - c03) kappa kappa' + const,

which cannot vanish identically for B != 0 since 1/kappa^2 is not in the span of 1, kappa^2, kappa kappa'. Hence an
axis with G = 0 satisfies the third-order conditions only if it is a helix.

*Proof.* (i) is (K) with P = T = 0 and its energy integral. (ii), (iii): `g0_class.py` substitutes P = T = 0 in the
level-2 and level-3 outputs of `engine2.py`; kappa'^2 is then eliminated by the energy integral (by hand: the
1/kappa^2 coefficient of C3 vanishes identically, that of Q3 is nu^2). For B != 0 the functions 1, cos, sin of
2 nu s and 1/(A + B cos) are linearly independent. QED
