# M28: proved statements (Newton form; symmetry orbits on planes or spheres; trigonometric symmetry orbits)

Evidence: every statement below has a complete hand proof here; the algebraic reductions of Section 4 are in addition
machine-checked (`k2_check.py`, `k2_caseA.py`, `modes.py`; exact symbolic). Nothing here is numerical. Everything
concerns actual fields (no jets), but all four results are about RESTRICTED classes of fields: the general
non-symmetric case stays open.

## 0. Setting and standing hypotheses

Normal form NF (C6 `normal_form.md`, P2 `identities.md`; accepted): a quasisymmetric equilibrium on a region foliated
by flux tori T_psi, with the flux label normalised so that the symmetry field u has 2 pi-periodic flow (minimal period
2 pi) and L_u B^flat = 0. Coordinates (psi, theta, t), X_theta = u, X_t = B, and

    (E1) X_t.X_t = b(psi,t)   (E2) X_t.X_theta = c(psi)   (E3) X_t.X_psi = W(psi,t)   (E4) det(X_psi, X_theta, X_t) = 1,

with force balance (B.grad)B = grad P, P := p(psi) + b(psi,t)/2 (vacuum and force-free fields included: p' = 0; then
"u" is the witness of the class-(b) system, c constant). Standing hypotheses:

- (H1) the equilibrium is real-analytic; c != 0 (C = u.B != 0);
- (H2) |B| is not constant along the field lines (P_t = b_t/2 is not identically zero);
- (H3) the flux tori are compact embedded surfaces in R^3, so X is 2 pi-periodic in theta as a map into R^3 (in a
  periodic cylinder the u-orbits of a helical equilibrium are not closed and the statements below change: Corollary
  Q1 would then allow screw motions);
- (D)  (only where stated) a dense set of flux tori carries a dense field line.

"Axisymmetric" means: u is the rotation field about a fixed line (then B, p are invariant under these rotations).
Lemma R (P2 `lemma_ellipse.md`, accepted) is used: if u coincides on every T_psi with a Euclidean Killing field xi_psi
(C^1 in psi), then xi_psi does not depend on psi and u is a rotation field.

Notation. D := P_t d_psi - P_psi d_t, a derivation on functions of (psi, theta, t); DP = 0 (D is the derivative along
the level curves of P in the orbit space of u, coordinates (psi, t)).

## 1. Lemma N (Newton form of the normal form)

For every solution of NF:   X_tt = grad P = DX x X_theta.   Conversely (E4) and X_tt = DX x X_theta, with
P = P(psi,t), imply (E1)-(E3) up to functions of psi (b = 2(P - p(psi)), c = c(psi), W_t = b_psi + p').

Proof. X_tt = (B.grad)B = grad P. In unit-Jacobian coordinates the gradients of the coordinate functions are
grad psi = X_theta x X_t, grad t = X_psi x X_theta (they pair to 1 with X_psi, X_t by (E4) and to 0 with the other frame
vectors). P depends on (psi, t) only, so grad P = P_psi X_theta x X_t + P_t X_psi x X_theta = (P_t X_psi - P_psi X_t) x
X_theta. Converse: dot X_tt = DX x X_theta with X_t, X_theta, X_psi: X_tt.X_t = P_t det = P_t, X_tt.X_theta = 0,
X_tt.X_psi = P_psi; integrate in t (d_t(X_t.X_theta) = X_tt.X_theta + d_theta |X_t|^2/2).  QED

In words: the field lines are the trajectories of a Newtonian particle in the potential -P, and quasisymmetry says
that P along the trajectories of one flux surface is one and the same function of (psi, t). grad P is the normal of
the level surface of P, written with the two tangent fields X_theta = u and DX.

Null coordinates. For a fixed orthonormal frame (e1, e2, e3) put nu0 = e1 + i e2, zeta = X.nu0, zetabar = X.conj(nu0),
z = X.e3, w = e^{i theta}, D_w = w d/dw (so d_theta = i D_w). Then (`k2_check.py`, last block)

    zeta_tt = [zeta, z],   zetabar_tt = [z, zetabar],   z_tt = (1/2) [zetabar, zeta],     [a, b] := Da D_w b - D_w a Db.

## 2. Theorem Q (symmetry orbits on parallel planes or on concentric spheres)

**Theorem Q.** Assume (H1)-(H3). Let Q be either (P) Q(x) = e.x for a fixed unit vector e, or (S) Q(x) = |x - x0| for
a fixed point x0 (in case (S) assume also (D)). If u.grad Q = 0 everywhere, i.e. every symmetry orbit lies in a plane
perpendicular to e, respectively on a sphere centred at x0, then the equilibrium is axisymmetric, about a line
parallel to e, respectively through x0.

Equivalent hypothesis without u: det(grad p, grad |B|, grad Q) = 0 (u is parallel to grad p x grad|B| where that
is non-zero; for vacuum fields read grad psi for grad p).

**Corollary Q1.** Assume (H1)-(H3) and (D). If B.e is constant along the symmetry orbits for a fixed unit vector e
(u.grad(B.e) = 0), then the equilibrium is axisymmetric about a line parallel to e.
Proof. u(B.e) = e.(u.grad)B = e.(B.grad)u = B(u.e) since [u, B] = 0. So u.e is constant along field lines, hence a
function k(psi) on the tori with a dense line; its integral over a closed u-orbit is zero (the orbit closes), so
k = 0 there, and u.e = 0 everywhere by continuity. Theorem Q (P).  QED

Proof of Theorem Q. nu := grad Q is a unit vector field (e, or the radial unit vector), and Hess Q = k (1 - nu nu^T)
with k = 0 in case (P), k = 1/Q in case (S). The leaves S_q = {Q = q} are planes or spheres.

Step 1 (invariants). u(Q) = 0 means Q o X = Q(psi, t). Hence B.nu = Q_t, and with B_T := B - Q_t nu (the part of B
tangent to the leaf): |B_T|^2 = b - Q_t^2 =: beta^2(psi, t) and u.B_T = u.B = c, both independent of theta.

Step 2 (the tangential force). nu.DX = D(Q o X) = DQ, so DX = (DQ) nu + (tangent to the leaf), and X_theta = u is
tangent; by Lemma N the part of grad P tangent to the leaf is (grad P)_T = (DQ) nu x u.

Step 3. d_t nu = Hess Q B = k B_T, so d_t B_T = X_tt - Q_tt nu - k Q_t B_T and
(1/2) d_t beta^2 = B_T.d_t B_T = (DQ) B_T.(nu x u) - k Q_t beta^2. Where DQ != 0:
B_T.(nu x u) = [(beta^2)_t / 2 + k Q_t beta^2] / DQ =: gamma(psi, t), independent of theta.

Step 4. B_T and nu x B_T are an orthogonal basis of the tangent plane of the leaf (lengths beta), so where beta != 0

    u = lambda1 B_T + lambda2 nu x B_T,    lambda1 = c / beta^2,   lambda2 = -gamma / beta^2    (functions of (psi,t)).

Step 5 (a holomorphic function). Let pi be the projection along nu onto the reference leaf S (the plane e.x = 0, or
the unit sphere about x0): on each leaf pi is an orientation-preserving similarity with ratio 1/m, m = 1 or m = Q,
constant on the leaf, and d pi(nu) = 0. Put N := pi o X and let zeta_s be an oriented conformal coordinate on S (the
complex coordinate of the plane, or a stereographic coordinate). Then N_t = d pi(B_T), N_theta = d pi(u), and Step 4
gives d_theta zeta_s = lambda d_t zeta_s with lambda := lambda1 + i lambda2 (Re lambda = c/beta^2 != 0), while the
length of N_t in the metric of S is beta / m, independent of theta.
Fix psi and an interval of t on which beta DQ lambda2 != 0, and put Lambda := int dt / lambda, sigma := theta +
Lambda(psi, t). Since Im(1/lambda) != 0, (theta, t) -> sigma is a local diffeomorphism onto a horizontal strip, and
the equation says d zeta_s / d conj(sigma) = 0: zeta_s = F(sigma), F holomorphic (meromorphic in case (S)) and
2 pi-periodic. The length of N_t is (conformal factor of S at F) |F'(sigma)| / |lambda| = beta/m. So the pull-back
F^* g_S = h(sigma)^2 |d sigma|^2 has h depending only on t, i.e. only on Im sigma.

Step 6 (classification). h > 0 (a zero would be a whole horizontal line of zeros of F'). For real s the maps F and
F(. + s) are orientation-preserving local isometries of the same metric h(Im sigma)^2 |d sigma|^2 into the space form
S, so F(sigma + s) = R_s F(sigma) for a unique orientation-preserving isometry R_s of S; uniqueness makes s -> R_s a
one-parameter group. If R_s are rotations about a point (of the plane) or an axis (of the sphere) by the angle a s,
choose the conformal coordinate centred there: F(sigma + s) = e^{i a s} F(sigma), so F e^{-i a sigma} is invariant
under real translations, hence constant: F = C e^{i a sigma} (+ centre F0 in the plane case), a != 0 real, and
periodicity gives a in Z. If (plane) R_s are translations, F(sigma) - v sigma is constant, which is 2 pi-periodic only
for v = 0: F constant, impossible because u != 0. So for fixed (psi, t) the curve theta -> N is a circle about a
centre / axis that does not depend on t, traversed at the uniform rate a; applying the similarity pi^-1 on the leaf
Q = Q(psi, t): the u-orbit is a round circle about the line l_psi (through F0(psi) parallel to e, or through x0),
traversed uniformly, a = +-1 by minimality of the period. So u = +-xi_psi on these orbits, xi_psi the unit rotation
field about l_psi.

Step 7 (the exceptional sets). All functions are analytic in (psi, t), so each of beta, DQ, lambda2 either vanishes
identically or is non-zero on an open dense set.
- beta == 0: B is parallel to nu, the field lines are straight (vertical or radial): impossible on a compact torus.
- DQ == 0: then (grad P)_T = 0, so X_tt is parallel to nu. Case (P): the part of B perpendicular to e is constant
  along each field line, so it vanishes (the line is bounded): B parallel to e, straight lines, impossible. Case (S):
  the angular momentum (X - x0) x X_t is constant along each field line, so every field line lies in a plane through
  x0 (or on a ray); a dense line on a torus would put the torus in a plane: impossible by (D).
- lambda2 == 0: u = lambda1 B_T, so grad psi = B x u = lambda1 Q_t nu x B_T is perpendicular to nu: nu is tangent to
  every flux torus. But Q restricted to a compact torus has a maximum, where nu = grad Q is normal to it.
So Step 6 applies on an open dense set of each torus (the centre and the plane of a circular orbit depend
analytically on (psi, t), and are constant in t on intervals, hence for all t), and by continuity u = +-xi_psi on
T_psi. Lemma R: xi_psi is one rotation field and u = +-xi.  QED

Remarks. (a) The method needs a u-invariant family of surfaces on which |B_T| and the angle between u and B_T are
constant along u, and which are mapped conformally onto each other along their normals; parallel planes and
concentric spheres are the totally umbilic parallel families. For a general solution the natural invariant surfaces
are the level sets of P and the flux tori; on the flux tori the same argument works iff |grad psi| is u-invariant,
which is C6's Lemma 2. (b) In case (P) there is a second proof by Fourier series: zeta_tt = i (Dz) zeta_theta is
linear with theta-independent coefficients, Step 4 gives zeta_theta = lambda zeta_t, and two different non-zero
Fourier modes are incompatible. (c) Theorem Q (P) does not need (D).

## 3. Lemma F (symmetry orbits of finite trigonometric degree: a fixed leading frame)

Assume (H1), (H2) and that the u-orbits are trigonometric curves of degree K >= 1 in the u-time:
X = sum_{|k| <= K} X_k(psi,t) e^{i k theta}, X_{-k} = conj X_k, a := X_K not identically zero (by analyticity this is
the statement that the modes |k| > K vanish on an open set). "." is the bilinear product on C^3. Then:

(i) d := max{k : d_t X_k not identically 0} satisfies 1 <= d <= K, and l := d_t X_d is a null vector, l.l = 0, l.a = 0.
(ii) There is a CONSTANT orthonormal frame (e1, e2, e3) with l parallel to nu0 := e1 + i e2 and a in span(nu0, e3),
     for all (psi, t).
(iii) In the null coordinates of this frame (Section 1; zeta = sum Z_k w^k, zetabar = sum Y_k w^k, Y_k = conj Z_{-k},
     z = sum H_k w^k): Z_K = 0; zeta_t has modes in [-d, d-2], zetabar_t in [-d+2, d], z_t in [-(d-1), d-1].

Proof. (i) If d_t X_k = 0 for all k != 0, the mode 0 of (E2) is X_{0,t}.(sum of i k X_k over k = 0) = 0 = c,
contradicting c != 0; so d >= 1. Mode 2d of (E1): l.l = 0. Mode d + K >= 2 of (E2): i K l.a = 0.
(ii) Where l != 0 write l = lam nu, nu = e1 + i e2 with e1, e2 real orthonormal, e3 := e1 x e2 (e3 and the line C nu
depend only on the direction of l). The bilinear orthogonal complement of nu is span(nu, e3), so a = A nu + beta e3,
and nu_t = p nu + q e3 (because nu.nu_t = 0), e3_t = -(q/2) conj(nu) - (conj(q)/2) nu.
t-dependence. If d = K then a_t = l, and the components of a_t = (A_t + A p - beta conj(q)/2) nu + (A q + beta_t) e3
- (beta q/2) conj(nu) along conj(nu) and e3 must vanish: beta q = 0 and A q + beta_t = 0; q != 0 on an open set would
give beta = 0, then A = 0, i.e. a = 0. If d < K then a_t = 0 and differentiating l.a = 0 gives l_t.a = lam q beta = 0;
if beta = 0 on an open set then a = A nu, and a_t = 0 gives A q = 0. In all cases q = 0: the line C nu and e3 do not
depend on t, and then beta_t = 0.
psi-dependence. Choose nu = nu0(psi). By Lemma N the mode 2K of DX x X_theta equals the mode 2K of X_tt, which is zero
(X_tt has modes <= d <= K < 2K): Da x a = 0. With nu0' = p' nu0 + q' e3, e3' = -(q'/2) conj(nu0) - (conj(q')/2) nu0:
Da = P_t a_psi - P_psi a_t has the component -P_t beta q'/2 along conj(nu0), so beta q' = 0 (P_t != 0 on an open dense
set by (H2)); if q' != 0 on an open set then beta = 0, a = A nu0, and the e3-component P_t A q' of Da must vanish:
contradiction. So q' = 0: C nu0 and e3 are constant on an open set, hence everywhere (analyticity).
(iii) a.nu0 = 0 is Z_K = 0. The top mode of X_t is l = lam nu0 at degree d, whose zeta- and z-components vanish; so
zeta_t and z_t have degree <= d - 1 and zetabar_t has degree d. The mode 2d - 1 >= 1 of (E1) zeta_t zetabar_t + z_t^2 = b
is (zeta_t)_{d-1} (zetabar_t)_d, so (zeta_t)_{d-1} = 0. The lower bounds follow by conjugation.  QED

Geometric meaning: the complexified u-orbits w -> X(w), w in C^*, are rational curves; the direction of B along them
tends, as w -> infinity, to ONE point [nu0] of the absolute conic {x.x = 0} of the plane at infinity, the same for all
orbits. For a rotation field this point is the circular point of the planes perpendicular to the axis.

## 4. Theorem K2 (trigonometric symmetry orbits of degree at most two)

**Theorem K2.** Assume (H1)-(H3) and (D). If the u-orbits are trigonometric curves of degree K <= 2 in the u-time,
the equilibrium is axisymmetric (and K = 1). In particular no quasisymmetric equilibrium has symmetry orbits of exact
degree 2.

K = 1 is P2's Lemma E; the proof below is independent of it (it uses (D) and analyticity instead of P2's covering
argument).

Proof. Use the frame and the notation of Lemma F; e := the degree of z_t, 0 <= e <= d - 1.
(a) If e = 0 (in particular if d = 1), then B.e3 = z_t is independent of theta, and Corollary Q1 gives axisymmetry.
The u-orbits are then uniformly traversed circles, so K = 1.
(b) It remains to exclude K = 2, d = 2, e = 1. By Lemma F (iii), Z_1 and H_2 are static (independent of t), and
d_t Y_2, d_t H_1 are not identically zero. The modes of (E1) and (E2) used are (`k2_check.py`, exact):

    (1) Z_{0,t} Y_{2,t} + H_{1,t}^2 = 0                             (2) Z_{0,t} Y_{1,t} + Z_{-1,t} Y_{2,t} + 2 H_{0,t} H_{1,t} = 0
    (3) Y_{2,t} Z_1 + 4 H_{1,t} H_2 = 0                             (4) Y_{1,t} Z_1 + 2 Z_{0,t} Y_2 + 2 H_{1,t} H_1 + 4 H_{0,t} H_2 = 0

and the mode 1 of (E2), used in case A only. By (1), Z_{0,t} is not identically zero. Work on the open dense set
where Y_{2,t} H_{1,t} Z_{0,t} != 0.

Case B: Z_1 != 0. By (3), H_2 != 0 and Y_{2,t} = mu H_{1,t} with mu := -4 H_2/Z_1 static. By (1), H_{1,t} = -mu Z_{0,t},
Y_{2,t} = -mu^2 Z_{0,t}; so Y_2 = -mu^2 Z_0 + s2, H_1 = -mu Z_0 + s1 with s1, s2 static, and (4) becomes
Y_{1,t} = alpha Z_{0,t} + mu H_{0,t}, alpha := -2 (s2 - mu s1)/Z_1 static. Hence every mode of X_t is a real-linear
function, with static coefficients, of v(t) := (Z_{0,t}, H_{0,t}) in C x R. Equation (2) becomes Z_{0,t} (Y_{1,t} -
mu^2 conj(Y_{1,t}) - 2 mu H_{0,t}) = 0, i.e.

    alpha Z_{0,t} - mu^2 conj(alpha) conj(Z_{0,t}) - mu (1 + |mu|^2) H_{0,t} = 0,

a real-linear relation with static coefficients which is not trivial (coefficient of H_{0,t}). So v(t) stays in a
fixed real subspace of dimension <= 2, and B(psi, theta, t) = L(psi, theta) v(t) stays, for fixed (psi, theta), in a
fixed linear subspace of R^3 of dimension <= 2: every field line lies in a plane (or on a straight line). A straight
field line is unbounded (|B| is bounded below on a compact torus); a planar field line that is dense in a torus puts
the torus in a plane. Contradiction with (H3), (D).

Case A: Z_1 = 0. By (3), H_2 = 0. Then (4) reads Z_{0,t} Y_2 + H_{1,t} H_1 = 0; eliminating Z_{0,t} with (1):
H_{1,t} (H_{1,t} Y_2 - H_1 Y_{2,t}) = 0, so H_1 = kap Y_2 with kap static, kap != 0, and Z_{0,t} = -kap^2 Y_{2,t}.
Equation (2) becomes Y_{2,t} (Z_{-1,t} - kap^2 Y_{1,t} + 2 kap H_{0,t}) = 0: s := Z_{-1} - kap^2 Y_1 + 2 kap H_0 is
static. The mode 1 of (E2) is -Y_{2,t} (Z_{-1} + kap^2 Y_1) + 2 Y_2 (Z_{-1,t} + kap H_{0,t}) = 0; with q := kap Y_1 - H_0
it reads 2 kap Y_2 q_t - (s + 2 kap q) Y_{2,t} = 0, i.e. (s + 2 kap q)/Y_2 is static: q = st Y_2 - s/(2 kap), st static.
Now Y_1 = (H_0 + st Y_2 - s/(2 kap))/kap and Z_{-1} = s/2 - kap H_0 + kap st Y_2; the reality conditions
Z_{-1} = conj(Y_1), H_0 real give

    (1 + |kap|^2) H_0 = Re(conj(kap) s) (1 + |kap|^-2)/2 + (|kap|^2 - 1) Re(st Y_2),     (1 + |kap|^2) Im(st Y_2) = static.

If st != 0: Im(st Y_{2,t}) = 0, so Y_{2,t} = r'(t) conj(st) with r real, and H_{0,t}, Y_{1,t}, Z_{0,t}, H_{1,t} are static
multiples of r'(t): X_t = r'(t) (static vector), straight field lines, impossible. If st = 0: H_0, Y_1, Z_{-1} are
static, and the modes of X_t are Z_{-2,t} = conj(Y_{2,t}), Z_{0,t} = -kap^2 Y_{2,t}, H_{1,t} = kap Y_{2,t}, H_{-1,t} =
conj(kap Y_{2,t}): real-linear in Y_{2,t} in C = R^2 with static coefficients. Again every field line is planar:
contradiction with (D).  QED

Checks (`k2_check.py`, log `runs/k2_check.txt`, all OK): the mode formulas (1)-(4); the reductions of cases A and B;
that the final case-A family (static Z_{-1} = -kap^2 Y_1, H_0) satisfies ALL non-zero modes of (E1), (E2) identically,
so that the contradiction really is the planarity of the field lines and not (E1), (E2); the null-coordinate vector
algebra against Cartesian components. `k2_caseA.py` (independent of the planarity argument): the case-A family written
in the coordinates (psi, theta, P) and inserted in the unit-Jacobian and Newton equations; by hand from its output
either |Phi| is constant or (TPhi')_P = 0, and in both cases b is constant along the field lines, against (H2).

## 4b. Lemma T (two-harmonic families; needed from K = 3 on)

For K = 3 the per-torus system (E1), (E2) alone does NOT force planar field lines: `torus_ode.py` finds solution jets
of the form below with (p, q, m) = (3, 1, 2) and (3, -1, 1) (float64, Section 5 of result.md), and for these supports
(E1), (E2) are only 5 real ODEs for 6 real functions of t. They are excluded by Newton's equation:

**Lemma T.** Assume (H1)-(H3) and (D). There is no equilibrium for which, in the null coordinates of some fixed frame,
zeta = Z_{-p} w^{-p} + Z_q w^q (two harmonics, -p != q) and z = H_0 + H_m w^m + conj(H_m) w^{-m} with m >= 1 and H_m
not identically zero (H_0 arbitrary).

Proof. By Lemma N, z_tt = (1/2)[zetabar, zeta], and [zetabar, zeta] has harmonics in {0, +-(p+q)} only (products of the
harmonics p, -q of zetabar with -p, q of zeta). Case m != |p + q|: the harmonic m of z_tt vanishes, H_{m,tt} = 0, so
H_{m,t} = eta(psi) and z(theta, t) - z(theta', t) = z(theta, 0) - z(theta', 0) + 2 t Re(eta (e^{i m theta} - e^{i m theta'}));
z is bounded along field lines, so eta = 0. Case m = |p + q|: the harmonic 2m of (E1) is H_{m,t}^2 (zeta_t zetabar_t has
harmonics 0, +-m only), so again H_{m,t} = 0. In both cases B.e3 = z_t = H_{0,t} is constant along the u-orbits, and
Corollary Q1 gives axisymmetry about a line parallel to e3; then u.e3 = 0, i.e. z does not depend on theta: H_m = 0.  QED

The same computation with (p, q, m) = (2, 0, 1) is a second proof of the sub-case Z_{-1} = 0 of case A of Theorem K2.

## 5. Remarks and limits

1. Theorem K2 for K = 2 uses only (E1), (E2) on one torus, the t-part of Lemma F, Corollary Q1 (for e = 0) and (D):
   apart from the case e = 0 it is a statement about a torus foliated by curves t -> X(theta, t) with |X_t| and
   X_t.X_theta constant along the theta-circles. At fixed psi these are 8K + 1 real ODE conditions on 6K + 1 functions
   of t (leading frame fixed), overdetermined for generic supports (not for special ones: Lemma T). For infinitely
   many modes the count is 2 conditions on 3 functions of 2 variables: no such rigidity. So finite degree is a strong
   restriction, and Theorem K2 says nothing about fields whose symmetry orbits have infinitely many harmonics.
2. General K is open. Known for every K: Lemma F; e = 0 (B.e3 constant on the u-orbits; in particular d = 1) implies
   axisymmetry (Corollary Q1); Lemma T. The mechanism of the K = 2 proof (the modes m > 2e of (E2) are linear relations
   among the harmonics of B with static coefficients, which confine B to a plane) does NOT extend to K = 3: the
   per-torus system has non-planar two-harmonic solutions there (Lemma T's families), and Newton's equation is needed.
   Conjecture (finite degree): for every K, symmetry orbits of trigonometric degree K force axisymmetry; a proof
   would combine a classification of the per-torus solutions with the support (Newton polygon) argument of Lemma T.
3. Theorem Q is a one-condition theorem like C6's Lemmas 2 and 3: a non-symmetric solution must have
   det(grad p, grad|B|, e) != 0 somewhere for every direction e, and det(grad p, grad|B|, x - x0) != 0 somewhere for
   every centre x0 (analytic case). The smooth non-analytic case is not covered (the exceptional sets of Step 7).
4. None of these results uses the integrability conditions of the system (stage 10 / 11): they are restricted-class
   statements obtained from the first integrals and Newton's equation alone.
