# Theorem B (C3): |B| constant along closed field lines implies a Euclidean symmetry

Continues `lemma_resonant_isodynamic.md` (Lemma 1: closed lines and B.grad|B| = 0 give b = b(P)).
Notation: B = b t, kappa n = (t.grad)t, binormal bn = t x n, torsion tau, P = p + b^2/2,
omega = curl t, Omega = t.omega. LIE = localized induction (vortex filament) equation r_T = r_s x r_ss.
"Sympy" = exact symbolic identity checked by the named script; "40 digits" = mpmath evaluation.

## Statement

Let (B, p) be a smooth solution of (curl B) x B = grad p, div B = 0 (grad p = 0 allowed: force-free, vacuum)
on a connected open set U such that
 (H1) B.grad|B| = 0;
 (H2) U is a union of closed field lines forming smooth two-parameter families (as in Lemma 1);
 (H3) the curvature kappa of the field lines is not identically zero.
Then:
 (a) each regular surface P = const (leaf) is, together with t on it, invariant under a one-parameter group of
     Euclidean motions; its Killing field is xi = omega + lambda t restricted to the leaf, lambda constant on the leaf;
 (b) on each open set of leaves of one type (see step 6; in particular on all of U if B is real-analytic)
     there is one Killing field xi_0 != 0 of R^3 with [xi_0, B] = 0, xi_0.grad p = 0, xi_0.grad|B| = 0.
So resonant quasisymmetry (iota = N/M, B = B(psi, M theta - N phi)), for any choice of the surfaces psi and
with or without pressure, never gives a field without Euclidean symmetry. With Lemma 1/Theorem 3: if
grad p != 0 the field is moreover isodynamic.

Applies verbatim to every isodynamic equilibrium with closed lines, and (step 7) to isodynamic equilibria whose
leaves are compact with kappa >= kmin > 0 and ergodic lines: these are Euclidean symmetric (Palumbo's theorem).

## Proof

Step 0 (normalisation). By (H1), kappa n = grad P/b^2 and b, P, p are constant on lines. By Lemma 1 and (H2),
b = b(P) locally where dP != 0. Define phi by dphi = dP/b(P)^2. Then (t.grad)t = grad phi and div t = 0:
t is a steady Euler flow of unit speed with Bernoulli surfaces phi = const, omega x t = grad phi,
[omega, t] = 0 (curl of the Euler equation, both fields divergence-free), hence t.grad Omega = 0.
By Sard, for almost every value of phi the leaf contains no zero of grad phi, so kappa > 0 on it; work on
these leaves (an open dense set by (H3); the conclusions extend by continuity).

Step 1 (Schief's reduction). Since t.grad phi = 0 and div t = 0, t = grad T x grad phi for a function T.
In coordinates (s, T, phi), s = arclength along the lines: r_s = t, Jacobian r_s.(r_T x r_phi) = -/+1,
grad phi = +/- r_s x r_T. The origin of s can be chosen on each line so that r_T is orthogonal to t
(d_s(r_T.t) = r_T.kappa n = 0 because r_T is tangent to the leaf). Then grad phi = kappa n gives
r_T = kappa bn (orientation of T), i.e.

    r_T = r_s x r_ss  on each leaf,        r_ss . r_phi = kappa n . r_phi = 1.            (1)

Each leaf is swept by a curve moving by LIE; s is L-periodic, L = L(phi) the common length of the lines.

Step 2 (leaf constraint). Write r_phi = alpha t + beta n + gamma bn. By (1) beta = 1/kappa; |r_s| = 1 gives
alpha_s = kappa beta = 1, alpha = s + alpha0(T, phi); computing curl t in the coordinates gives Omega = -d_T alpha0.
r_phi solves the linearised LIE, which in the Frenet frame reads (40 digits on the Hasimoto soliton family,
`check_linearised_lie.py`)
    alpha_T = -2 kappa tau beta - kappa gamma_s + kappa_s gamma,
    beta_T  = -gamma_ss - 2 tau beta_s - tau_s beta + (kappa_ss/kappa) gamma,
    gamma_T = beta_ss + kappa^2 beta - (kappa_ss/kappa) beta - 2 tau gamma_s - tau_s gamma.
With gamma = kappa h this is equivalent to (sympy, `verify_theoremB.py` (i))
    h_s = (Omega - 2 tau)/kappa^2,   h_T + 2 tau h_s = 1 - 2 kappa_ss/kappa^3 + 2 kappa_s^2/kappa^4,
and h_sT = h_Ts is, using the Da Rios equations kappa_T = -2 kappa_s tau - kappa tau_s,
tau_T = (kappa_ss/kappa - tau^2 + kappa^2/2)_s  (sympy, `check_linearised_lie.py` (3)):

    d_s [ G - 2 Omega tau ] = Omega_T / 2,     G := kappa^2/2 + 2 tau^2 + 2 (kappa_s/kappa)^2.      (2)

Step 3 (closed lines). The bracket in (2) is L-periodic in s, so Omega_T = 0: Omega = Omega(phi). Put
y = tau - Omega/2, x = kappa_s/kappa and s' = s - Omega T. Then (kappa, y) solve the Da Rios equations in (s', T)
(Galilean invariance) and (2) says

    kappa^2/2 + 2 y^2 + 2 x^2 = c(T)   for all s.                                            (3)

Identity for any solution of Da Rios (sympy, `verify_theoremB.py` (ii)): with Gt = kappa^2/2 + 2y^2 + 2x^2,
    d_T Gt = d_s W + 4 y d_s Gt,   W = -2 Gt y - 4 y (x^2 + y^2) + 4 (y x_s - x y_s).
On (3): c'(T) = d_s W with W periodic, so c' = 0.

Step 4 (travelling wave). (3), its s-derivative and its T-derivative with c' = 0 give (sympy,
`leaf_prolong.py`, `verify_theoremB.py` (iii)): x_ss = X2(x, x_s, y; c), y_s = Ys(x, x_s, y; c), and
    v := 2 y + y_s/x   and   x_s + x^2 - y^2 + kappa^2/2 + v y = c/2   are constant in s,
    kappa_T = -v kappa_s,   y_T = -v y_s.
(If x = 0 on an s-interval then kappa and y are constant on the whole line, a circle: see step 6. Otherwise
the zeros of x are isolated: kappa'^2 = F(kappa) with F a Laurent polynomial fixed by (v, kappa^2(2y - v), c),
and a smooth solution determines F from its jet at a turning point, so the constants agree across zeros of x.)
The profile at time T is a translate of the initial one and v is a function of the profile, so v is constant
in T. Hence kappa and tau are functions of s - V T, V = v + Omega.

Step 5 (leafwise Killing field). In the coordinates (s, T) of a leaf, I = ds^2 + kappa^2 dT^2 and, with
normal n, II_ss = kappa, II_sT = -kappa tau, II_TT = -kappa_ss + kappa tau^2. All coefficients are functions
of s - V T, so the flow of Z = d_T + V d_s preserves I and II. By the uniqueness part of Bonnet's theorem this
flow is induced by a one-parameter group of rigid motions: r_T + V r_s = xi(r) with xi = a + b x r Killing.
[Z, d_s] = 0, so t is invariant as well. On the leaf xi = kappa bn + V t = omega + (V - Omega) t, because
omega = Omega t + kappa bn for any unit field. This is (a), with lambda = v.

Step 6 (stacking). Let X := omega + lambda(phi) t on U. On the leaf phi, X = xi_phi = a(phi) + b(phi) x r,
smooth in phi (a Killing field is determined by its restriction to a surface). div X = 0 (div omega = 0,
div t = 0, t.grad phi = 0), and div X = grad phi . (a'(phi) + b'(phi) x r). So the Killing field
xi'_phi := d xi_phi/d phi is tangent to the leaf phi, as is xi_phi != 0.
 Type A: xi'_phi is proportional to xi_phi (in the Lie algebra) on a phi-interval. Then xi_phi = k(phi) xi_0,
   X = k(phi) xi_0, and [X, t] = [omega, t] + [lambda(phi) t, t] = 0 gives k [xi_0, t] = (t.grad k) xi_0 = 0.
   xi_0 is tangent to the leaves, so it preserves phi, b(phi), p and B = b t.
 Type B: xi_phi, xi'_phi linearly independent. If they are pointwise proportional on a piece of the leaf,
   xi' = f xi with f non-constant, then each level curve of f is the zero set of the Killing field xi' - c xi,
   a straight line, all such combinations are rotations with coplanar axes and the leaf lies in the plane of
   the axes, where rotations are normal to the plane: contradiction with tangency. So they span the tangent
   plane; the Lie algebra they generate is tangent to the leaf, which is therefore a homogeneous surface of
   R^3: a plane (kappa = 0, excluded), a sphere (closed geodesics are great circles, and two great circles
   meet: excluded), or a circular cylinder. On a cylinder the closed geodesics are the circles, kappa = 1/R,
   so |grad phi| = 1/R is constant on the leaf, the leaves are parallel surfaces, hence coaxial cylinders,
   and t = e_theta about a fixed axis: invariant under rotation about and translation along the axis.
In both types the field is Euclidean symmetric, which is (b). For real-analytic B one type holds on U (or the
symmetry of one open set continues to U). For smooth B with both types present: on a type-A interval the
Killing field xi_0 is tangent to the adjacent type-B cylinders by continuity, so it is a screw/rotation/
translation about their common axis and is a symmetry of the type-B region too; a full treatment of
accumulating interfaces is not written out.                                                        QED

Step 7 (remark, ergodic lines). If the leaves are compact with kappa >= kmin > 0 but the lines are not
closed, (2) still holds along each line; the bracket is bounded and Omega_T is constant on the line, so
Omega_T = 0; then c'(T) = d_s W with W bounded gives c' = 0, and steps 4 to 6 apply (type B cannot be compact).
So isodynamic equilibria with compact regular leaves are Euclidean symmetric.

## What was not needed, for the record
For c' != 0 (possible only for open lines) the prolongation continues: x_s = X1(x, y), then a degree-9 relation
R9(x, y) = 0 whose s-derivative has no common factor with it for generic constants (`leaf_prolong3.py`), and
only the factor kappa^2 on c'' = 2c'^2/c (`leaf_prolong4.py`): then x, y are constant. With w = 1/b^2 depending
on T (not isodynamic, open lines) the general constraint is
d_s[w G - 2 Omega tau + 2 w_T s tau + w_TT s^2/4 - Omega_T s/2] = 0; the self-similar LIE solutions
kappa = a/sqrt(T), tau = s/(2T) satisfy its s^2-part with w = 1/T or 1/T^2 (not pursued: open lines).
