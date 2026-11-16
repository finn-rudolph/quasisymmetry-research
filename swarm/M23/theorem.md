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
displayed expression; `check_thm2.py` rebuilds the display in the same ring and finds the difference identically zero
(it also checks Lemma 1 (i) inside the engine). QED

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

## 6. Pressure and current: the zero-quadrupole class passes third order (exact; `engine_p.py`, `engine_g0.py`, `g0_pressure_solve.py`, `g0_level4.py`)

Setting: X28's Theorem B on the phi-independent particular beta branch (it solves E5 exactly; at resonances it is one
admissible branch), profiles G = 1 + G2 r^2 + G4 r^4, I = I2 r^2 + I4 r^4, iota = nu + j2 r^2, p_psi = pp + pp2 r^2,
G2 + nu I2 = -pp/2, beta1, beta2, beta3 and the mean conditions as in `swarm/X28/pressure_terminal.md`. With current the
quadrupole variables are P = kappa'/kappa - nu sigma, T = tau - I2 + nu/kappa^2 and (K) is unchanged.
`engine_p.py` reproduces X28's circular pressure control exactly (V2, V3, beta1, beta2, all terminal coefficients) and
reduces to `engine2.py` in vacuum; `engine_g0.py` is its specialisation to P = T = 0, where every function on the axis is
a Laurent polynomial in kappa, at most linear in kappa' (kappa'^2 = 2 nu^2 A - nu^2 kappa^2 - nu^2/kappa^2), and
reproduces X28's beta3 on the control.

**Theorem 6.** Let A > 1, B = sqrt(A^2 - 1), nu != 0 and I2 real, and let the axis satisfy

    kappa^2 = A + B cos(2 nu (s - s0)),      tau = I2 - nu/kappa^2                    (eta = 1)

(Bishop curvature K = e^{i I2 s} (alpha cos(nu s) - (i/alpha) sin(nu s)), alpha^2 = A + B; sigma = kappa'/(nu kappa)).
Then Q2 = C3 = Q3 = 0 hold identically along the axis if and only if

    b11 = 0,   b20 = b02 + 1/2,   c21 = c03,
    b02 = -(2A^2 I2^2 nu^2 + 2A I2^2 - A nu^2 - 2 I2^2 nu^2 + 4 I2 nu - 1)/4,
    pp  = nu (2A^2 I2^2 nu - A nu - 2 I2^2 nu + 4 I2)/2 = nu^2 B^2 I2^2 + 2 nu I2 - A nu^2/2,
    j2  = -nu (2A I2^2 - 1)/4,     c30 = c12 + 1/6,
    c12 = (8A^3 I2^4 nu + 6A^3 I2^2 nu^3 - 8A^2 I2^3 nu^2 - 8A^2 I2^2 nu - 3A^2 nu^3 - 8A I2^4 nu - 6A I2^2 nu^3
           + 12A I2 nu^2 + 2A nu + 8 I2^3 nu^2 - 8 I2^2 nu + 8 I2 + 2 nu^3)/(16 A nu),
    I4  = (4A^3 I2^4 nu - 2A^2 I2^3 nu^2 - 4A^2 I2^2 nu - 4A I2^4 nu - 4A I2^3 + A I2 nu^2 + A nu + 2 I2^3 nu^2
           - 4 I2^2 nu + 6 I2)/8.

So on every such axis the formal MHS near-axis expansion is quasisymmetric through third order (P4 complete), with
ln B = r cos theta + b02 r^2 + r^3 [(c12 - b02) cos theta + c03 sin theta] + O(r^4): a flux function plus a first
harmonic. In vacuum (pp = I2 = I4 = 0) the conditions cannot be met (Lemma 5). At I2 = 0 the axes are those of Lemma 5
and pp = -A nu^2/2 < 0.

*Proof.* `g0_pressure.py` / `g0_level4.py`: Q2, C3, Q3 on the class are combinations of kappa^(2m) and
kappa^(2m) kappa kappa' (m integer) with coefficients polynomial in the constants; for B != 0 these functions are
linearly independent, so each coefficient must vanish. The 17 coefficient equations are solved as displayed (b11 = 0
from Q2; then b20, b02; the kappa^-2 coefficient of Q3 is linear in pp; four equations linear in (c30, c12, j2, I4)
with non-zero determinant), and all 17 vanish identically after substitution (sympy, exact). QED

## 7. Fourth order on the class (exact; `g0_level4.py`, `g0_level4_solve.py`, `g0_level4_curve.py`)

**Theorem 7.** In the setting of Theorem 6 with its constants, the level-4 conditions (c2 = c3 = 0 and the ODE) hold
identically along the axis for suitable (B4, pp2) if and only if F4(nu, A, I2) = 0 and D4(nu, A, I2) = 0, where

    F4 = B^2 [12 A I2^4 nu + 4 A I2^2 nu^3 - 8 I2^3 nu^2 + 8 I2^2 nu - 2 nu^3] - 3 A nu + 8 I2,      B^2 = A^2 - 1,
    D4 = 72A^5 I2^6 nu - 72A^4 I2^5 nu^2 - 36A^4 I2^4 nu + 48A^4 I2^2 nu^3 - 144A^3 I2^6 nu - 10A^3 I2^2 nu - 24A^3 nu^3
         + 144A^2 I2^5 nu^2 - 60A^2 I2^4 nu + 144A^2 I2^3 - 6A^2 I2^2 nu^3 + 114A^2 I2 nu^2 + 5A^2 nu + 72A I2^6 nu
         - 72A I2^3 nu^2 + 10A I2^2 nu - 56A I2 - 21A nu^3 - 72 I2^5 nu^2 + 72 I2^4 nu - 72 I2^3 - 18 I2^2 nu^3.

Of the 41 coefficient equations 30 vanish identically; four give e13 = e31 = c03; the kappa^-4 and kappa^-2
coefficients of the ODE are 2 I2^2 nu F4 and nu (2A I2^2 - 5) F4; the remaining five are linear in (e40, e22, e04, pp2)
with coefficient rank 4 and augmented determinant -70778880 A^4 nu^5 D4. At I2 = 0, F4 = -nu (2 nu^2 B^2 + 3A) != 0.
The real variety {F4 = D4 = 0, A > 1} contains (numerically) two curves over 1.2 <= A <= 10, e.g. at A = 3/2:
(I2, nu) = (0.3721432131, 0.7597458817) and (0.6163276825, 3.6476538398) (and their images under (I2, nu) -> -(I2, nu)).

*Proof of Theorem 7.* `g0_level4.py` computes the 41 level-4 coefficient equations on the class and substitutes the
constants of Theorem 6 (sympy, exact); `g0_level4_solve.py` solves the linear ones and factors the rest;
`g0_level4_curve.py` finds the real points (resultant in nu, then root isolation; residuals 1e-13..1e-15 in float64,
1e-48 at 50 digits in `g0_level5.py`). QED

**Independent verification of Sections 6-7 (exact; `g0_direct.py`).** The map x = x0 + V1 + ... + V5 (V5 = V5^*),
beta1..beta3 and the profiles are substituted directly into the five Boozer equations E1..E5 (the recurrence logic
is not used, only its output and the derivation d/ds on the class). With all constants random rationals and nu, A
symbolic: E1 = 0 through degree 5, E3 = 0 through degree 5, E4 = 0 through degree 4, E5 = 0 through degree 3 identically,
[E2]_2 = 0 and [E2]_(n+1) = q {ODE_n/((n-1) nu) u^(n-1) + sum_(k>=2) c_k u^(n-1-k) v^k} for n = 2, 3, 4. So on the class
the level-n conditions (n <= 4) are exactly the obstruction to completing P5. With the constants of Theorem 6 at the
rational point (nu, A, I2) = (3/7, 5/3, 2/5): [E2]_k = 0 for k <= 4 and [E2]_5 != 0 (mode `solved`).

## 8. Closure, and the fifth order (numerical: CLAIMS)

Closure of the class. K(-s) = conj K(s) and K(pi/nu - s) = -e^{i pi I2/nu} conj K(s): the curve has 2-fold rotation
axes l1 (through x(0), along e1(0)) and l2 (through x(pi/2nu), along -sin(c) e1 + cos(c) e2, c = pi I2/(2 nu)); the
half-period motion is the screw motion rho_2 rho_1. The curve is closed iff l1 and l2 intersect and their angle is
pi p/q; then it has q field periods, length q pi/nu, and nu L/2 pi = q/2 (iota_0 - N = q/2).

* (CLAIM, closure to 1e-13, `g0_closed.py`, `g0_closed_I2.py`) Closed non-planar members exist: for I2 = 0 isolated
  ones for each p/q tried (1/3, 1/4, 1/5, 2/5), e.g. q = 3: A = 1.9707331745, nu = 0.8218172004 (eta = 1), i.e. Bishop
  curvatures (0.635267314046 cos s, -2.330735742162 sin s) in units nu = 1; for I2 != 0 a one-parameter family for each
  p/q (q = 3: I2/nu = 0.2: A = 1.9790451859, nu = 0.8087790679; I2/nu = 0.4: A = 1.9547889908, nu = 0.8118502531).
  By Theorem 6 (Lemma 5 in vacuum at second order) these closed axes pass third order in MHS, with
  p_psi(0) = -0.6655, -0.3357, +0.0792 respectively (eta = B0 = 1); the pressure gradient vanishes at one member of
  the family (a force-free case); the vacuum case pp = I2 = 0 is excluded.
* (CLAIM, `g0_level4_closure2.py`, `g0_level4_closure3.py`) On the fourth-order locus the two symmetry axes intersect
  at isolated points; on the branch through (A, I2, nu) = (1.5, 0.3721, 0.7597) these are
  (1.5694991569, 0.3608938253, 0.7200682861) with angle/pi = 0.2858197287 (2/7 = 0.2857142857 is missed by 1.1e-4) and
  (2.8830015231, 0.2740596437, 0.4409837858) with angle/pi = 0.6557252128. No closed fourth-order axis was found in
  the class; one would need a rational angle at such a point.
* (CLAIM, 50 digits, `g0_level5.py`, `runs/g0_level5_scan*.txt`) Fifth order (class engine extended by beta4, S5, I6,
  iota_4; 82 coefficient equations affine in the 8 new constants, rank 7): at every sampled point of the fourth-order
  locus the system is inconsistent; the least-squares residual has a positive minimum 0.0107 (|rhs| = 0.49) near
  A = 2.45 on the first branch and is larger elsewhere (1.15 <= A <= 10, both branches, and the component with I2 < 0
  near A = 1.02). So no member of the class passes fifth order (sampled; not an exact elimination).

## 9. The class is isolated among third-order MHS solutions (exact: `g0_rigidity.py`)

**Lemma 9.** At the point (nu, I2, kappa, kappa') = (3/7, 2/5, 5/4, 1/3) of the class of Theorem 6 (A = 90961/64800)
the linearisation of X28's third-order pressure system (Q2, C3, Q3 with the Riccati equation (K); unknowns: the
perturbations of P, T, kappa, nu and of all constants I2, pp, I4, b2, b3, iota_2) has, together with all its
derivatives along the axis, exactly the 5-dimensional solution space spanned by the tangent to the class
(d kappa, d kappa', d nu, d I2, the constants following) and the gauge d c21 = d c03: the nullity of the prolonged
system on jets of order M is 5 for M = 16, 20, 26 after removing the one unconstrained top jet (exact rational ranks;
the linearised Q2, C3, Q3 have orders (1,0), (3,2), (4,3) in (dP, dT)). Hence there is no first-order deformation
of the class into third-order solutions with P or T non-zero, at this point and, by semicontinuity of the rank, on a
non-empty Zariski-open subset of the class.

*Proof.* `g0_rigidity.py`: derivatives of the three conditions (from `engine_p.py`) with respect to every jet variable
and constant, restricted to the class (polynomials in kappa, 1/kappa, kappa'), prolonged with the derivation of the
class and the linearised (K), evaluated at the base point; ranks with `fmpq_mat`. QED
