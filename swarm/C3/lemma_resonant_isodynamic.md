# Lemma (C3): |B| constant along closed field lines implies isodynamic

Notation: B = b t (|t| = 1, b = |B| > 0), kappa n = (t.grad)t the curvature vector of the field lines,
P = p + b^2/2 the total pressure. "Equilibrium" = C^2 solution of (curl B) x B = grad p, div B = 0.

## Lemma 1 (length identity)

Let (B, p) be an equilibrium with B.grad b = 0 on an open set U that is a union of closed field lines forming
a smooth family: locally there are labels y = (y1, y2) and a smooth map r(sigma, y), 1-periodic in sigma,
a local diffeomorphism, with sigma -> r(sigma, y) a field line for each y. Let L(y) be the length of the
line y, and b(y), P(y), p(y) the (constant) values of b, P, p on it. Then, as 1-forms on the 2D space of lines,

    dL = -(L / b^2) dP.                                                        (1)

Proof.
(a) (curl B) x B = (B.grad)B - grad(b^2/2), so force balance is (B.grad)B = grad P. With B = b t:
    (B.grad)B = b (t.grad b) t + b^2 kappa n. The hypothesis t.grad b = 0 gives

        kappa n = grad P / b^2,                                                 (2)

    hence t.grad P = 0 and t.grad p = 0: b, P, p are constant on each line, i.e. functions of y.
(b) First variation of length. L(y) = int_0^1 |r_sigma| dsigma, so
        dL/dy^i = int_0^1 t . d_sigma(d_i r) dsigma = - int_0^1 (d_sigma t) . d_i r dsigma
                = - oint kappa n . d_i r ds,
    the boundary term vanishing by periodicity (ds = |r_sigma| dsigma).
(c) By (2), kappa n . d_i r = b^-2 grad P . d_i r = b^-2 d_i [P(r(sigma, y))] = b^-2 d_i P(y), which is
    constant along the line. Hence dL/dy^i = -(L/b^2) dP/dy^i.                  QED

Checks: B = e_phi/R (L = 2 pi R, b = 1/R, P = 1/(2R^2)): dL = 2 pi dR, -(L/b^2) dP = 2 pi dR. Z-pinch
B = b(r) e_theta (dP/dr = -b^2/r, L = 2 pi r): same. Numerical check on a non-trivial family: `check_length_identity.py`.

## Corollary 2 (functional dependence)

Taking d of (1)/L: d(b^-2) ^ dP = 0. dP = 0 on an open set of lines would mean kappa = 0 (straight lines,
not closed), so dP != 0 on a dense open set and there b = b(P) locally, with b^2 = -L / (dL/dP), L = L(P).
Since p = P - b^2/2, also dp ^ dP = 0: p and P are functionally dependent. Where dp != 0 on line space, b is
constant on each connected level curve of p, i.e. on each pressure surface: the field is isodynamic there.
The only other possibility is dp = 0 on an open set: constant pressure (force-free), b^2 = 2(P - p0), and
then (1) integrates to b L = const (all lines in the region have the same circulation oint B.dl).

(Second proof of the dependence, from two classical facts: closed geodesics in a continuous family on a
surface P = const have equal length, so L = L(P); and oint dl/B = L/b is a function of p for closed-line
equilibria. Then 2(P - p) = b^2 = L(P)^2/q(p)^2, impossible for independent p, P since
d_p d_P ln(P - p) = (P-p)^-2 != 0.)

## Theorem 3 (toroidal consequence)

Let (B, p) be an equilibrium on a solid torus or toroidal shell whose pressure surfaces are nested tori
(grad p != 0 off the axis), B != 0 on them, and B.grad|B| = 0 (the resonant form of quasisymmetry,
B = B(psi, M theta - N phi) with iota = N/M; also the Schief / Gavrilov class u.grad p_Euler = 0).
Then |B| is constant on every pressure surface (isodynamic). In particular:
 - there is no such equilibrium with |B| varying on the surfaces, with or without Euclidean symmetry;
 - there is none at all around a regular axis (B != 0 on the axis).

Proof. On a torus S_c = {p = c}, B is tangent, nowhere zero and preserves the area form dS/|grad p|, so its
flow is conjugate to a linear flow with rotation number iota(c), continuous in c (Hamada coordinates).
If iota(c) is irrational the lines are dense and b, being constant on lines, is constant on S_c. The set
A of values c for which b is not constant on S_c is open, and iota is rational on A, hence constant N/M on
each interval I of A. In the shell p^-1(I) all lines are closed and form a smooth family (the return map
of a transversal after M turns is the identity), so Lemma 1 and Corollary 2 apply with dp != 0: b is
constant on S_c. Contradiction, so A is empty.
Regular axis: b^2 is C^1 and constant on each small torus around the axis; a transversal segment through an
axis point x0 meets each small torus on both sides of x0, so the transverse derivative of b^2 vanishes at
x0, and so does grad p. By (2), kappa = 0 on the axis: a closed axis cannot be straight.           QED

## What survives

1. Regions with grad p = 0 (force-free, incl. vacuum): b = b(P) there too, but psi is then a free choice and
   can be taken transversal to the P-surfaces when all lines are closed. Writing B = b t, the equations are
   exactly: t is a unit-speed steady Euler flow, div t = 0, (t.grad)t = grad(ln b). Any such t with closed
   lines gives a resonant "quasisymmetric" force-free field with b L = const.
2. Zero-field axis with isodynamic surfaces (Palumbo type): not an answer (|B| constant on surfaces).
