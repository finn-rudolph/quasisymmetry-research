# M37: statements and proofs

Evidence levels are stated with each item. "Proved" = complete hand proof below, resting only on statements that the
referee has accepted (M32's Lemmas 1, 2, 5; M26's Lemmas 10, 17, 19; guide eq. (2.9)); the identities are also
machine-checked where a script is named. Statements about jets are not statements about fields; where the difference
matters it is said.

Setting and notation (M32 `theorem.md`): a vacuum field B = grad chi with a normalised witness u (div u = 0,
[u, B] = 0, u.B = 1); F = |B|^2, G = B.grad F, H = B.grad G, W = det(grad F, grad G, B), grad psi = B x u,
(grad u)_ij = d_j u_i = S_ij + A_ij. An *axis* is a curve Gamma with B != 0 tangent to it and u x B = 0 on it; then
F = F0 is constant on Gamma and grad F = 2 F0 kappa n, with (t, n, b) the Frenet frame (t = B/|B|, n x b = t), kappa > 0
the curvature, tau the torsion, ' = d/dl (arclength). In the frame (n, b) of the normal plane

    Hess_perp chi = B0 [[-P, -T], [-T, P]],     S_perp = [[s1, s2], [s2, -s1]],     B0 = sqrt(F0).

**Normalisation F0 = 1** (by (chi, u) -> (chi/mu, mu u)) is used throughout; Remark H.4 gives the general formulas.
M32's Lemma 2 then reads: (b) kappa' = -kappa s1; (c) (tau + s2)' = 2 (P s2 - T s1); (e) (P + s1)' = -2 s2 (T - tau);
(f) (T + s2)' = 2 (P s2 - tau s1); (d) W = -4 kappa^2 (T - tau),
Q := Hess_perp psi = [[-T - tau - 2 s2, P + s1], [P + s1, T - tau]].

## 1. Lemma H: the axis lemma is a curve in the hyperbolic plane and two constants (proved; check `a3_check_axis.py`)

On an axis put

    x := P + s1,     y := T - tau,     z := x + i y,     d := det Q = -x^2 - y (T + tau + 2 s2).

**Lemma H.** Let Gamma be an axis arc of a vacuum field with a normalised C^2 witness, F0 = 1.

 (i) On Gamma: grad F = 2 kappa n, grad G = -2 kappa (x n + y b), W = -4 kappa^2 y. If W != 0, the functions
     (f, G) := (F - 1, G) restrict to linear coordinates on each normal plane (to first order), in which the Euclidean
     metric of the normal plane is |dG + z df|^2 / (4 kappa^2 y^2) and its area form is df ^ dG / W. So z, a point of
     the half-plane {Im z . W < 0}, is the conformal structure of the normal plane in the coordinates (f, G).
 (ii) Along Gamma:

         z' = 2 i y (s1 + i s2),        W' = 0,        d' = 0.

     These three statements (four real equations) are equivalent to (b), (c), (e), (f) of M32's Lemma 2.
 (iii) The map (kappa, tau, P, T, s1, s2) -> (W, d; z, z') is a bijection from {kappa > 0, y != 0} onto
     {(W, d, z, z') : W Im z < 0}, with inverse

         kappa^2 = -W/(4 y),   s1 = y'/(2y),   s2 = -x'/(2y),   P = x - s1,   T = (y - (d + x^2)/y)/2 - s2,   tau = T - y.

     Hence: **the second jet at an axis point is a tangent vector (z, z') of the half-plane together with the two
     numbers (W, d); along an axis (W, d) are constant and (z, z') is the tangent lift of the curve z(l); conversely
     every curve z(l) and every pair of constants (W, d) with W Im z < 0 give functions satisfying (b), (c), (e), (f).**
 (iv) In the hyperbolic metric |dz|^2 / y^2 the speed of z(l) is 2 |S_perp| = 2 sqrt(s1^2 + s2^2): the strain on the
     axis is half the hyperbolic velocity of the conformal structure.
 (v) The second jets of stellarator-symmetric type (P = 0, s1 = 0) are {Re z = 0, Im z' = 0}: z on the geodesic
     Re z = 0, velocity orthogonal to it. The half-turn about n acts by (z(l), z'(l)) -> (-conj z(-l), conj z'(-l)),
     the reflection b -> -b by z -> conj z, W -> -W.
 (vi) tau = (x' - d - |z|^2)/(2y). If d = omega^2 > 0 (elliptic), z_* := i omega sgn(y) and rho := dist_hyp(z, z_*),
     then tau = x'/(2y) - sgn(y) omega cosh rho, i.e. **tau + s2 = -sgn(y) omega cosh rho**: the axial vorticity of the
     witness ((curl u).t / 2 = tau + s2 by M32's Lemma 2 (a)) has a fixed sign on an elliptic axis and
     |tau + s2| >= omega, with equality exactly where the cross-section is circular in the chart (z = z_*). On a closed axis

         oint tau dl = (1/2) A - sgn(y) omega oint cosh rho dl,

     where A = oint dx/y is the signed hyperbolic area enclosed by the closed curve z(l).

 (vii) (shear = strain + rotation.) With R_d(z) := z^2 + d, the Killing field of the hyperbolic plane that generates the
     rotations about z_* if d > 0 (the translations along the geodesic between +-sqrt(-d) if d < 0):

         P + i T = i (z' - R_d(z)) / (2 y),        i.e.        z' = R_d(z) + 2 y (T - i P).

     So the on-axis quadrupole Hess_perp chi (the shear of the field lines, the trace-free second fundamental form of
     the level surfaces of chi; hyperbolic length of the forcing 2 sqrt(P^2 + T^2)) is the deviation of the motion of z from
     the uniform rotation R_d: S = 0 iff z' = 0; P = T = 0 iff z' = R_d(z) (M23's zero-quadrupole class: z runs
     uniformly on a hyperbolic circle about z_*); P = 0 iff z' - R_d(z) is real.

Proof. (i) grad F = 2 kappa n is M26 Lemma 17. grad G = h grad F + (Hess F) B with h = Hess chi. On Gamma,
h n = -P n - T b + kappa t (as h t = kappa n) and (Hess F) B = (grad F)' = 2 kappa' n + 2 kappa (-kappa t + tau b), so
grad G = 2 (kappa' - kappa P) n + 2 kappa (tau - T) b = -2 kappa (x n + y b) by (b). W = det(2 kappa n, -2 kappa (x n + y b), t)
= -4 kappa^2 y. For a normal vector xi = xi_n n + xi_b b: f = 2 kappa xi_n, G = -2 kappa (x xi_n + y xi_b), hence
xi_n = f/(2 kappa), xi_b = -(G + x f)/(2 kappa y), |xi|^2 = [(G + x f)^2 + y^2 f^2]/(4 kappa^2 y^2) = |G + z f|^2/(4 kappa^2 y^2),
and d xi_n ^ d xi_b = -df ^ dG/(4 kappa^2 y) = df ^ dG / W.
(ii) x' = -2 s2 y is (e). (f) - (c): y' = 2 (P s2 - tau s1) - 2 (P s2 - T s1) = 2 s1 y. So z' = -2 s2 y + 2 i s1 y.
W' = -4 kappa^2 y (2 kappa'/kappa + y'/y) = -4 kappa^2 y (-2 s1 + 2 s1) = 0. (f) + (c): (T + tau + 2 s2)' = 4 P s2 - 2 s1 (T + tau),
so d' = -2 x x' - y' (T + tau + 2 s2) - y (T + tau + 2 s2)' = 4 x s2 y - 2 s1 y (T + tau + 2 s2) - 4 P s2 y + 2 s1 y (T + tau)
= 4 s2 y (x - s1 - P) = 0. Conversely, given the three statements: (e) is Re z'; W' = 0 with Im z' gives (b);
Im z' = (f) - (c); d' = 0 with the others gives (f) + (c) (the computation is reversible because y != 0).
(iii) From the definitions T - tau = y and T + tau + 2 s2 = -(d + x^2)/y; s1, s2 from (ii); kappa from (i).
(iv), (v): immediate; the half-turn reverses B, hence the orientation of Gamma, and maps (P, T, s1, s2, tau) at l to
(-P, T, -s1, s2, tau) at -l.
(vii) By (iii), P = x - y'/(2y) and T = (y^2 - d - x^2 + x')/(2y), so 2y (P + i T) = 2xy - y' + i (y^2 - x^2 - d) + i x'
= i z' - i (z^2 + d). The flow of z' = z^2 + d is z -> (z cos(omega l) + omega sin(omega l))/(cos(omega l) - (z/omega) sin(omega l)),
omega^2 = d, which fixes i omega. Geometrically: u = (B - V)/F with V = G d_F + H d_G (Lemma C), so on the axis
S_perp = Hess_perp chi - sym(grad V)_perp, and sym(grad V)_perp is half the derivative of the metric
|dG + z df|^2/(4 kappa^2 y^2) along the linear field (G, -d f), which is the action of R_d on z.
(vi) tau = T - y with T from (iii) and s2 = -x'/(2y). cosh dist_hyp(x + i y, i omega) = (x^2 + y^2 + omega^2)/(2 omega y) for
y > 0. Green's formula: oint dx/y = integral of dx dy / y^2 over the enclosed region (with multiplicity).  QED

Remarks. H.1. Corollary 4 of M32 (P = s1 = 0 on an arc with W != 0 implies S = 0) is "a curve whose velocity is
normal to a geodesic cannot stay on it". H.2. d = omega^2 is the square of the rotation rate of the field lines about
the axis per unit length (omega = |nu| in M23's notation: there z = nu (-sigma + i/kappa^2) for eta = 1, and the Riccati
equation for sigma is the formula for tau in (vi)); for a circular cross-section (rho = 0) (vi) is Mercier's formula
omega L = -+ oint tau dl. H.3. Geometric meaning of (ii): u = d_chi in the chart (F, G, chi) of Lemma C, so the flow
of u preserves (f, G) and moves along the axis with unit speed; L_u g = 2 S says that the Euclidean metric of the normal
planes, read in the fixed coordinates (f, G), changes at the rate 2 S_perp, which is trace-free because the area form
df ^ dG / W is preserved. H.4. Without the normalisation: grad F = 2 F0 kappa n, grad G = -2 F0 B0 kappa (x n + y b) with
x = P + B0 s1, y = T - tau, W = -4 F0^3 kappa^2 y, z' = 2 i B0 y (s1 + i s2), d = -x^2 - y (T + tau + 2 B0 s2) = det Q.
H.5. In M32's normal form (kappa = 1 at the point) the re-centred and re-normalised second jet moves with
x~' = -2 s2 y + s1 x, y~' = 3 s1 y (x~ = x/kappa, y~ = y/kappa), W~ = W/kappa^3 = -4 y~, d~ = d/kappa^2; the
dilation-invariant constant is c := d^3 / W^2.

Machine check (`a3_check_axis.py`, float64 on M36's 70-digit real stage-9 jet, with the invariants computed from their
definitions by power series, `axis.py`): D^k F, D^k W, D^k det Q vanish for k = 1, 2, 3 (<= 1.3e-14), det Q computed
from the Hessian of psi (grad psi = B x u) equals the formula, W = -4 kappa^2 (T - tau), tau = -u12, and the three
relations of (ii) with their first derivative along the axis hold to 2e-15.

## 2. Lemma C: first integrals of all orders (proved; check `a5_integrals.py`)

**Lemma C.** Let (chi, u) solve E near an axis arc Gamma on which W != 0 (F0 = 1). Then near Gamma:

 (i) (F, G, chi) is a chart, u = d_chi, B = G d_F + H d_G + F d_chi, and H, W, psi are functions of (F, G) alone;
     the Euclidean volume form is dF ^ dG ^ dchi / W.
 (ii) d psi = (H dF - G dG)/W, and d_F(G/W) + d_G(H/W) = 0 (this is d d psi = 0, and also Delta chi = 0).
 (iii) Gamma is the coordinate line {F = 1, G = 0}, and H(1, 0) = 0: the axis is a zero of the planar vector field
     V = G d_F + H(F, G) d_G on the orbit space of u, which is the projection of B.
 (iv) **Every partial derivative d_F^j d_G^k of H, W and psi at (1, 0) is constant along Gamma.** In x-space, for a
     function Phi with u(Phi) = 0: Phi_F = det(grad Phi, grad G, B)/W, Phi_G = det(grad F, grad Phi, B)/W.
 (v) At (1, 0): H_G = 0, H_F = -det Q (= -omega^2), psi_FF = H_F/W, psi_FG = 0, psi_GG = -1/W, and
     d_F^j d_G psi = 0 for all j. So the independent first integrals are the Taylor coefficients of psi(F, G) at (1, 0)
     of degree n >= 2 other than that of (F-1)^(n-1) G: n numbers in each degree n; (W, d) of Lemma H are the two of
     degree 2. The linearisation of V at the axis is f'' = H_F f (time t with dx/dt = B): a rotation of angular
     velocity omega if d > 0, a saddle if d < 0.

Proof. (i) dF ^ dG ^ dchi = W vol and W != 0 near Gamma. u(F) = 0 (guide (2.9)); u(G) = B(u(F)) + [u, B](F) = 0 and in
the same way u(H) = 0; u(chi) = u.B = 1. So u = d_chi and B = B(F) d_F + B(G) d_G + B(chi) d_chi. H = H(F, G) because
u(H) = 0. The volume form is dF ^ dG ^ dchi / W, so div u = W d_chi(1/W) and div u = 0 gives W = W(F, G).
(ii) (B x u).w = vol(B, u, w) = (1/W) det[(G, H, F), (0, 0, 1), (w_F, w_G, w_chi)] = (H w_F - G w_G)/W. The
divergence of B in the chart is W [d_F(G/W) + d_G(H/W) + d_chi(F/W)], whose last term vanishes.
(iii) On Gamma, grad psi = B x u = 0, so by (ii) G = H = 0 there; F = 1 on Gamma. The set {F = 1, G = 0} is one
coordinate line. (iv) A function of (F, G) is constant on a coordinate line of chi. grad Phi = Phi_F grad F + Phi_G grad G
gives the determinant formulas. (v) Evaluate (ii) at (1, 0): d_F(G/W) = -G W_F/W^2 = 0 and d_G(H/W) = H_G/W - H W_G/W^2
= H_G/W, so H_G = 0. psi_F = H/W, psi_G = -G/W give the second derivatives at (1, 0) (where G = H = 0); and
d_G psi = -G/W vanishes identically on {G = 0}, so all its F-derivatives vanish there. At an axis point Hess psi = psi_FF dF^2 + psi_GG dG^2 restricted to the normal plane, so
det Q = psi_FF psi_GG det(grad F, grad G, t)^2 = (H_F/W)(-1/W) W^2 = -H_F. Along a field line near the axis
f' = G, G' = H = H_F f + O(2).  QED

Remarks. C.1. "W is constant on every axis" (referee's remark on M32) is the first of an infinite list. C.2. The data
(H, W) of a solution are one function psi(F, G) of two variables with a critical point at the axis (M20, Lemma 1');
the solution itself is a map X(F, G, chi) into R^3 with

    G X_F + H X_G + F X_chi = W X_F x X_G,        det(X_F, X_G, X_chi) = 1/W            (*)

(the first says that the push-forward of G d_F + H d_G + F d_chi is the gradient of chi up to a factor, the second fixes
the factor to 1). This chart is REGULAR at the axis (unlike (psi, chi, t) or Boozer coordinates), u = X_chi, and u is
Killing iff X(F, G, chi) = exp(chi K) X(F, G, 0) for a Euclidean Killing field K. Expanding (*) in powers of (f, G) with
coefficients X_jk(chi) gives the near-axis hierarchy in a form with CONSTANT coefficients (the Taylor coefficients of
H, W). Naive count (not a proof of independence): at order n >= 2 the equations of order n-1 determine the n+1
components of X_n along the axis and impose n algebraic relations on the 2(n+1) transverse components (n+2 functions
remain), and the equations of order n impose 2n+1 ordinary differential conditions on them; at order 1 two functions
are free (the curve z(l) of Lemma H). Cumulative balance 2 + sum_(n=2..N) (1 - n) = +1, -1, -4, -8 for N = 2, 3, 4, 5:
exactly the balance measured by P2 for the Garren-Boozer expansion (guide Sec. 2.3 (b)).
C.3. As functions of jets: the degree-2 integrals (W, d) are polynomials in the second jet at an axis-type point; the
derivatives of H, W of total order m are rational functions of the jet of order m + 3 (through grad^m of grad W, grad H).

Machine check (`a5_integrals.py`, float64, same jet): u(F), u(G), u(H), u(W) and their first derivative along the axis
vanish (<= 1.5e-14); H = 0, H_G = 8e-16, H_F + det Q = -1.5e-15 on the axis; the identity -G W_F + W H_G - H W_G = 0 holds
through degree 2 (5e-14); W_F, W_G, H_F, H_FF, H_FG, H_GG are constant along the axis (D and D^2 <= 5e-13), H_FG = H_GF.

## 3. Proposition T: the generalised (TR) principle in terms of the second jet (proved; numerical use is a CLAIM)

Let N_L be the scheme of stage-L jets (chi, u) in axis-type normal form: the stage-L equations (guide Def. 4.1) and
the linear conditions B(0) = u(0) = e_z, chi_yz(0) = 0, chi_xz(0) = 1 (then kappa = 1, n = e_x, b = e_y, and the level-2
equations give M32's form of the second jet q = (P, T, u11, u12, u21)). Let pi_2 : N_L -> R^5 be the second jet and
T_y N_L the Zariski tangent space at y (the kernel of the Jacobian of all these equations). For y in N_L, L >= 3, let

    v(y) := d/d eps at 0 of [(P, T, u11, u12, u21)/kappa] (Gamma_y(eps))      in R^5,

where the invariants are computed from the polynomials (chi, u) of y by their definitions (Frenet frame of the field
line Gamma_y through the origin, etc.). v(y) is a polynomial in the coefficients of levels <= 3 of y, affine in those of
level 3. By Lemma H and Remark H.5, with a = P + s1, b = tau + s2, c = T + s2:

    a' = -2 s2 (T - tau) + s1 a,     b' = 2 (P s2 - T s1) + s1 b,     c' = 2 (P s2 - tau s1) + s1 c

are functions of q alone; only (s1', s2') (the hyperbolic acceleration of z) depend on the level-3 coefficients.

**Proposition T.** If y in N_L is the truncation of a jet in N_(L+1), then v(y) lies in pi_2(T_y N_L).

Proof. Let J in N_(L+1) truncate to y and let J_eps be the Taylor polynomials of (chi - chi(eps e_z), u) at eps e_z,
truncated to stage L. By M32's Lemma 5 the stage-L equations evaluated on J_eps are O(eps^2). The group
SO(3) x R_+ x R_+ (rotations, dilations x -> lambda x with chi -> chi(lambda x)/lambda, and (chi, u) -> (chi/mu, mu u)) acts on
stage-L jets and preserves the equations. The base point of J_eps is of axis type to first order:
d_z(u x B)(0) = (grad u) e_z x e_z + e_z x (Hess chi) e_z = e_x x e_z + e_z x e_x = 0 in normal form. F = 1 + O(eps^2) at
the base point (d_z F(0) = 2 chi_zz(0) = 0). Choose a curve g_eps in the group, g_0 = 1, that restores to first order
the remaining normal-form conditions (the direction of B to e_z, the direction of the normal part of grad F to e_x,
kappa to 1, |B| to 1): the conditions are a slice for the group action at y, since kappa > 0. Then g_eps J_eps
satisfies all equations of N_L to O(eps^2), so its derivative at eps = 0 is a vector of T_y N_L. The second jet of
g_eps J_eps is, to first order, the list of normalised invariants (P, T, u11, u12, u21)/kappa of J at the point eps e_z
(they are invariant under the group and restrict to the coordinates q on normal-form jets), and to first order the
point eps e_z is the point Gamma_y(eps) of the field line. Their derivative is v(y), which depends only on levels <= 3.  QED

Consequences. T.1. (M32's (TR_9).) At an invariant stage-9 jet where the odd part of T_y N_9 is trivial in the
essential directions, pi_2(T_y N_9) lies in {dP = du11 = 0}, while a'(y) = -2 s2 (T - tau) != 0. T.2. For any set Y of
stage-L jets and any real-analytic axis arc whose normalised stage-L jets lie in Y, the curve l -> q(l) of second jets
satisfies q' = v; in particular q(l) is the lift of a curve z(l) at constant c (Lemma H). So what Theorem G needs is not
"E_L inside the symmetric type" but: **no curve in the stage-L variety is tangent to the velocity field v.**
T.3. The orchestrator's direction 1 as stated (no proper subvariety of second-jet space invariant under the known
velocities outside {P = u11 = 0}) cannot hold for dimensional reasons: a 3-fold in the 5-space that is a graph
z' = V_c(z) over the base (c, z) (c the invariant constant, z in H^2) is the union of the lifts of the integral curves
of the vector fields V_c, and through each of its points the three known velocity components select exactly one
tangent vector. M36's component Y' is of this kind (its image V' is 3-dimensional and Y' -> V' is finite): it is a
multivalued vector field on H^2 depending on c. The obstruction is the remaining pair: the acceleration (s1', s2')
read from the 3-jet of y must equal the acceleration of the integral curve.

T.4. (Iteration: the invariant core.) Let Y be a real-analytic submanifold of N_L(R) with T_y Y = T_y N_L (for
instance the part of Y' seen numerically, modulo the 23 affine directions of levels 7-9, which do not move the 6-jet).
Put C_1 := {y in Y : v(y) in pi_2(T_y Y)}. If the normal-form stage-L jets y(l) of an axis arc with strain lie in Y, then
they lie in C_1 (Proposition T at every point of the arc: the arc belongs to an actual solution, so every jet
extends), hence the curve y(l) is tangent to C_1 wherever C_1 is a manifold, and pi_2(y') = v(y). So with
C_2 := {y in C_1 : v(y) in pi_2(T_y C_1)} the jets lie in C_2, and so on. On Y' (a 3-fold) C_1 is cut out by the two
components of the acceleration defect: a curve; the lifted velocity preserves the invariant constant c = d^3/W^2
(Lemma H), so C_2 is empty near any point of C_1 where c restricted to C_1 has non-zero derivative. All of this uses
stage-L data only. (Numerical result for L = 9 at the end of this section.)

Numerical evidence (CLAIM; `a4_tr.py`, `runs/a4_tr_seed2.txt`; float64, tangent spaces from M36's `jetlib.Solver.tangent`):
at the 16 real stage-9 jets of Y' in M36's `runs/s9_seed2.npz` (nullity 26, pi_2 of the kernel of rank 3) the relative
distance of v(y) from pi_2(T_y N_9) is between 0.11 and 0.98 (numerical noise about 1e-8), and the acceleration
(s1', s2') of the jet differs from that of the tangent vector by O(1); at 28 further real jets of Y' (17 elliptic;
`b2_rebuild.py`, `runs/a4_tr_ell.txt`) it is between 0.064 and 0.785. So none of these jets extends to stage 10, in
agreement with M36's linear extension test rho_10 > 0; the present test uses stage-9 data only and is scale-free.
The three universal components agree with the 3-jet to 1e-14 (this checks the corrected rates of the referee).
On M36's jets over second jets of symmetric type (`runs/symtype.npz`, `runs/a4_tr_symtype.txt`): at the 8 real
INVARIANT stage-9 jets (nullity 26, det Q of both signs) pi_2(T_y N_9) is orthogonal to v within round-off (relative
distance 1.000; the tangent space has no component along d(P + u11), and D~s2 = 0 by parity): this is M32's (TR_9),
reproduced in floating point by an independent engine at real jets; at the 4 non-invariant jets over symmetric-type
second jets (the curve where Y' meets P = u11 = 0) the relative distance is 0.41 .. 0.88.

Iteration (T.4) on Y' (`c1_trcurve.py`, `runs/c1_ell3.txt`): the curve C_1 exists over elliptic second jets: Newton's
method from the jet with distance 0.064 reaches a jet with acceleration defect 1.5e-10 at
(P, T, u11, u12, u21) = (0.2652, -0.1493, -0.8229, 0.5310, -1.0823) (det Q = 0.159, W0 = -1.53); so the second-jet
tangency alone does not empty Y'. At 6 consecutive points of C_1 the angle between the lifted velocity and C_1 is
76.8, 72.3, 70.2, 68.0, 63.2, 45.1 degrees, c = d^3/W^2 is not constant along C_1, and M36's stage-10 defect is
1.1e-4 .. 1.5e-4: C_2 is empty there, and none of these jets extends.

## 3a. Proposition F: a jet that is determined by its first integrals cannot lie on an axis with strain (proved; numerical use is a CLAIM)

Let I = (I_1, ..., I_m) be functions on N_L that are (a) first integrals in the sense of Lemma C (functions of the
(F, G)-derivatives of H and W at the base point) and (b) invariant under the dilations, for instance

    I = ( d / |W|^(2/3),   W_G / |W|^(2/3),   H_FF / |W|^(2/3),   H_GG )        (jet order <= 5; weights 2, 2, 2, 0 against 3 for W)

(by Lemma C (ii) at first order, W_F = W H_GG and W H_FG = H_F W_G, so these four generate the invariants of the
derivatives of order <= 1 of W and <= 2 of H).

**Proposition F.** Let Gamma be an axis arc of a vacuum field with normalised witness, W != 0, and let y in N_L be
the normal-form stage-L jet at a point of Gamma where S != 0 (L at least the jet order of I). Then T_y N_L contains
a vector r with dI(r) = 0 and pi_2(r) = v(y) != 0. Consequently: **if every vector of T_y N_L annihilated by dI has
zero second-jet part, then y is not the jet of an axis point with strain of any solution.**

Proof. Near Gamma the witness is real-analytic, so l -> y(l) (normal-form stage-L jets along Gamma) is a
differentiable curve in N_L(R); its velocity r lies in T_y N_L. I(y(l)) is constant by Lemma C (iv) and (b), so
dI(r) = 0. pi_2(r) = v(y), and v = 0 would give x~' = -2 s2 y + s1 x = 0 and y~' = 3 s1 y = 0 (Remark H.5), i.e.
s1 = s2 = 0 because y != 0.  QED

**Corollary F' (first-integral form of Theorem G; local).** Suppose that at every real normal-form stage-L jet y with
W != 0 and S != 0 the vectors of T_y N_L annihilated by the differentials of the dilation-invariant first integrals
of jet order <= L have zero second-jet part. Then every axis arc with W != 0 of a vacuum field with a normalised
witness has S = 0 (it is a helix arc), and there is no closed elliptic axis. For closed axes it suffices to assume
this at the jets with A = 0 (Section 4), for elliptic axes at those with det Q > 0.
Proof. Proposition F at the points of the arc where S != 0; then M32's Corollary 3; for closed axes the point of
maximal normalised strain (proof of Theorem G*).  QED

Remarks. F.1. Proposition F uses stage L only: neither a stage-(L+1) jet nor the velocity field v has to be computed;
only the tangent space of the stage-L variety and the differential of an explicit map. It is the axis form of M20's
Lemma 6 ("if the solutions with given invariant data are isolated modulo rigid motions, they are symmetric"): along an
axis with strain the normal-form jets at different points are different but have the same constants.
F.2. Relation to Proposition T: the vector r is the re-centring vector. If the criterion of Proposition F holds at y
there is no solution through y, in particular (for convergent data) no formal one; Proposition T is the finer
necessary condition for the next stage.

Numerical evidence (CLAIM; `a7_fi.py`, `runs/a7_fi_seed2.txt`, float64, central differences): at the 16 real jets of Y'
of M36's `s9_seed2.npz` the differential of the four invariants above on the kernel of the stage-9 Jacobian
(dimension 26 = 3 + 23 directions of levels 7-9, which do not move the invariants) has rank 3 (third singular value
1e-5 .. 5e-3 against 1e-9 .. 1e-6 for the fourth). So at these jets the four lowest first integrals determine the
6-jet locally, and none of them is the jet of an axis point with strain. The same holds at the 28 further jets
(`runs/a7_fi_ell.txt`), at the 4 jets where Y' crosses P = u11 = 0, and at the 8 real invariant stage-9 jets of M36's
`symtype.npz` (`runs/a7_fi_symtype.txt`: there W_G = 0 and the three even integrals have rank 3).

## 4. Theorem G*: on a closed axis one pointwise statement at the maximum of the strain suffices (proved implication)

For a stage-L jet at an axis-type point (L >= 3) let E := S:S = 2 (s1^2 + s2^2) and

    A(y) := kappa^2 D(E / kappa^2)(0) = 2 S : d_z S + 2 s1 E        (normal form: d_z S the z-derivative of the strain at 0, s1 = S_xx(0)),

a polynomial in the coefficients of levels <= 3, affine in level 3 (E = S:S is a scalar function, D = d_z at the base
point, and D kappa = -kappa s1 by M32's Lemma 2 (b)). F0 = 1 is assumed; in general the invariant function is F0 E/kappa^2.

**(A*_L)** There is no real stage-L jet at an axis-type point with W(0) != 0, S(0) != 0 and A = 0.
**(A*_L, ell)** The same for jets with det Q > 0 (elliptic second jets).

(AXG_L) implies (A*_L); (A*_L) concerns a subvariety of codimension one of the jets that (AXG_L) concerns. For a
4-jet the further necessary condition D^2(E/kappa^2)(0) <= 0 may be added to the hypothesis.

**Theorem G*.** Assume (A*_L) for some L. Let Gamma be an embedded CLOSED curve, B a vacuum field near Gamma with
B != 0 tangent to Gamma, and u a normalised witness of class C^2 near Gamma with u x B = 0 on Gamma. If W is not
identically zero on Gamma, then S_u = 0 on Gamma, Gamma is a round circle and Hess_perp psi is indefinite on Gamma.
In particular no vacuum field with a normalised C^2 witness has a closed elliptic axis; for this last statement
(A*_L, ell) suffices.

Proof. W is constant on Gamma (Lemma H), hence nowhere zero, and near Gamma the witness is grad F x grad G / W,
real-analytic (M26 Lemma 10); kappa > 0 on Gamma (M26 Lemma 17). So phi(l) := (E/kappa^2)(Gamma(l)) is a real-analytic
function on the compact curve Gamma, phi >= 0. If S is not identically zero on Gamma, phi attains a positive maximum at
some l*; there S != 0, phi' = 0 and phi'' <= 0. (F0 = 1 on Gamma is arranged once and for all by the scaling
(chi, u) -> (chi/mu, mu u).) The Taylor polynomials of (chi, u) at Gamma(l*), brought to normal form by a rotation and
a dilation (which do not change phi, and multiply its arclength derivative by a positive factor), form a real stage-L jet at an axis-type point with W(0) != 0, S(0) != 0 and A = 0: this contradicts (A*_L).
Hence S = 0 on Gamma, and M32's Corollary 3 gives the circle and det Q = -(P^2 + T^2) <= 0, < 0 because W != 0.
For an elliptic axis det Q > 0 at every point of Gamma (M26 Lemma 19 gives W != 0), so only jets with det Q > 0 occur.  QED

Remarks. G*.1. The weight is free: for any positive function w of the second jet that is invariant under the two
scalings, the maximum of w E gives the condition D(w E) = 0 instead of A = 0; if w depends only on the first
integrals (the constant c) the condition is the same. So Theorem G holds as soon as, for ONE such weight, no real
stage-L jet with strain satisfies D(w E) = 0: a Lyapunov-type statement on the real stage-L variety.
G*.2. What does not work: prescribing a condition on the second jet alone. At the maximum over Gamma of a function
Phi(z; c) one gets dPhi(z') = 0, a condition on the second jet (4 parameters instead of 5), but z' may vanish there
(a closed curve can lie in the convex hull of its cusps, or run back and forth along one line), and then a statement
about jets with S(0) = 0 and a unique-continuation lemma along the axis would be needed. If S != 0 on all of Gamma and
z(l) is a regular closed curve, every direction of z' occurs, e.g. s2 = 0 with s1 != 0 (never of symmetric type).
G*.3. Theorem G* uses that the axis is closed; M32's Theorem G is local (arcs) but needs the pointwise statement at
all points of an arc. With Proposition T the local form reads: an axis arc with W != 0 is a helix arc provided no real
curve in N_L (S != 0, W != 0) is tangent to v (T.2).

## 5. What is not proved

(AXG_L), (A*_L) for any L. M36 has shown that (AXG'_9) is false (a certified real stage-9 jet off the symmetric type);
the evidence that stage 10 removes the new component is numerical (M36's rho_10; Proposition T on 16 jets).
