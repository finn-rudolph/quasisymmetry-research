# M38: statements

Setting: the vacuum witness system E of the guide (eq. (2.9): Laplace chi = 0, div u = 0, [u, grad chi] = 0,
u . grad chi = 1), stage-L jets as in guide Definition 4.1, F = |grad chi|^2, G = B . grad F, W = det(grad F, grad G, B),
S = sym grad u, H = Hess chi(0). U = {G != 0, W != 0}. Statements about jets are not statements about fields.
Evidence levels are stated with each item. Nothing here is a FOUND; no real stage-10 jet with strain at a point of U
was found, and none was excluded beyond what is listed.

## 1. Normal form and kernel coordinates at a generic point (proved; elementary)

**Lemma 1 (normal form).** Every real stage-L jet (L >= 2) with u(0) not parallel to B(0) and S(0) != 0 is equivalent
under the gauge group (rotations about the point, dilations, (chi, u) -> (chi/mu, mu u)) to a jet, unique up to the
reflection y -> -y, with

    B(0) = e_z,  u(0) = (a, 0, 1), a > 0,  |S(0)| = 1  (S(0) = [[s, t, 0], [t, -s, 0], [0, 0, 0]], s^2 + t^2 = 1),

and its level-2 part is given by seven numbers p2 = (a, H11, H12, H13, H23, theta, omega):

    H33 = -a H13,  H22 = -H11 + a H13,  grad u(0) = [[s, t - omega, v1], [t + omega, -s, v2], [-v1, -v2, 0]],
    (s, t) = (cos theta, sin theta),  (v1, v2, 0) = H u(0).

Proof. Rotations and mu bring B(0) to e_z; the rotation about e_z brings the part of u(0) orthogonal to B(0) to the
positive x-axis; u(0).B(0) = 1 gives u_z(0) = 1. The level-2 equations are: constant part of [u, grad chi]:
H u(0) = (grad u(0)) e_z; linear part of u . grad chi: (grad u(0))^T e_z = -H u(0); tr grad u(0) = 0; tr H = 0. The third
component of the first and the second give (H u(0))_z = 0, i.e. H33 = -a H13. So S(0) e_z = 0 and S(0) is trace-free:
two numbers (s, t), and the skew part of grad u(0) is fixed except for omega. A dilation x -> lambda x multiplies the
level-n coefficients by lambda^(n-1), so it scales (H, S(0), omega) by lambda and fixes a: it is used for |S(0)| = 1.  QED

Consequences: G(0) = 2 H33 = -2 a H13, and W(0) = F_x G_y - F_y G_x at 0 with grad F(0) = 2 H e_z,
grad G(0) = 4 H^2 e_z + 2 (chi_xzz, chi_yzz, chi_zzz)(0).

**Lemma 2 (structural row basis).** For n >= 3 let A_n be the matrix of the level-n equations in the level-n unknowns
(chi_n: all monomial coefficients, u_(n-1)) for B(0) = e_z, u(0) = (a, 0, 1). The rows other than
(i) the z-component of the bracket at monomials with z-exponent >= 1, and (ii) the equation u . grad chi = 1 at
monomials with z-exponent >= 3, are a basis of the row space of A_n: their number is
5 C(n,2) + C(n+1,2) - C(n-1,2) - C(n-2,2) = dim(unknowns) - (n + 5) = rank A_n.

Status: the count is an identity; "the listed rows are independent and span" is verified numerically for n = 3..10
(`v1_engine_check.py`: rank A_n = number of listed rows = rank of the listed rows) and follows from the two facts used
in M18 Lemma 1: the divergence syzygy div[u, B] = -B . grad(div u) (it gives the dropped rows (i) once the others and
the lower levels hold) and the injectivity of p -> Laplace d_z (z^3 p) on polynomials (it shows that, given the other
rows, the dropped rows (ii) vanish iff [Laplace(u . grad F)]_(n-4) = 0).

**Engine (`gen.py`).** Parameters p = (p2; c_3; ...; c_L), c_n = n + 5 free coefficients of level n (chosen by a
pivoted QR of the kernel of A_n at a reference value of a; for a < 1.5 the structural choice u_x[x^i y^(n-1-i)],
u_y[x^(n-1)], chi[x^n], chi[x^(n-1) y], chi[x^(n-1) z], chi[x^(n-2) y z]). The other coefficients of level n are obtained
by solving the row basis of Lemma 2 (a square system). Conditions q_n = C_n R_n(X), n = 4..L, C_n = Laplace(d_z e_dot +
e_br,z) (M18 Lemma 1); on a stage-(n-1) jet q_n = [Laplace(u . grad F)]_(n-4).

**Proposition 3 (zeros are jets).** If q_4(p) = ... = q_L(p) = 0, then X(p) is a stage-L jet; conversely every stage-L
jet in normal form is X(p) for p = its free coefficients. Hence, in normal form with |S(0)| = 1, stage 10 is: 84
polynomial-rational conditions (1 + 3 + 6 + 10 + 15 + 21 + 28) in 84 parameters (7 + 8 + ... + 14), the 15 parameters
of level 10 being free.

Proof. Induction on n as in M36 theorem.md Prop. 3: if the levels < n form a stage-(n-1) jet, the pivot rows of level n
hold by construction, the rows (i) vanish by the divergence syzygy, and then C_n R_n = Laplace d_z (z^3 p) where
z^3 p is the residual of the rows (ii); so q_n = 0 forces p = 0.  QED

Checks (`v1_engine_check.py`, `t1_staged.py`, `v2_known_jets.py`): derivatives against finite differences (1e-9); at
stage-9 jets found by the engine all 765 equations of M36's independent `JetSys` vanish (1e-10 relative) and the solution
set has dimension 28 = dim Z_9 - 5 (rank of d(q_4..q_9)/dp = 56 of 56); at X12's certified stage-9 centre the engine
reproduces the jet (3e-15) and max |coefficient of [Laplace(u . grad F)]_6| = 3.35573259e-6 (X13: 3.3557324e-6); at
stage-9 jets the 84 x 84 Jacobian of the stage-10 system has exactly 5 zero singular values (the level-9 junk of M16).

## 2. Linear structure used by the search (proved)

**Lemma 4 (M36 Lemma 1 in kernel coordinates).** For fixed (p2, c_3, c_4, c_5) the conditions q_4..q_10 are affine
functions of (c_6, ..., c_9), and q_4, q_5, q_6 do not depend on them.

Proof. A product of two coefficients of levels j, k sits in an equation of level j + k - 1; for j, k >= 6 this is >= 11.
The dependent coefficients of level n >= 6 are obtained from linear solves whose right-hand sides are, by induction,
affine in (c_6..c_n); the matrices depend on a only.  QED

So "stage 10" is a separable least-squares problem: 50 linear parameters, 34 nonlinear ones (the 5-jet). `vp.py`
eliminates the linear ones exactly at every step (variable projection).

## 3. Scaling of the conditions and the degenerate limits (heuristic bookkeeping + numerical confirmation)

In the normal form with |S(0)| = 1 the search space is not compact, and the conditions decay for trivial reasons in
several limits. With eps = |H| / |S(0)|:

- T1 (eps -> 0): the jets tend to the uniform field chi = z with the witness u = (psi_y, -psi_x, 1), psi arbitrary: an
  exact solution family with arbitrary strain. Any jet dilated by eps plus a strain of size one has
  q_n = O(eps^(n-2)): q_n = 2 [S : Hess F]_(n-4) + ..., and Hess F has weight >= 1 in H. Observed: plain minimisation
  of |q| runs to H -> 0 with |q_10| ~ eps^9.
  At leading order the limit object is a class-(a) jet (u . B = 0) at a stagnation point of u; there W = 0.
- T2 (eps -> oo): symmetric jets; the conditions are linear in the strain (M21 Lemma A).
- T3 (W(0) -> 0 at fixed H): the rank-one family of X7 with a non-Killing witness: genuine stage-10 jets with strain.
- T4 (G(0) -> 0): a -> 0 (axis type) or H13 -> 0 (M18's stage-10 jets with strain and W != 0).
- T5 (a -> oo with a |H| fixed): class (a), C = u . B -> 0; there W -> 0 as well (W u = grad F x grad G, W = lambda u . B).

Scale-invariant residual used by the search: q_n / N^(n-2), N = |W0|^(beta/3) |G0|^gamma |H|^(1-beta-gamma) (homogeneous
of degree one in Hess chi; "linear in S, degree n - 2 in H"). For beta = gamma = 0 the limits T1, T2 are neutral; beta > 0
repels T1, T3, T5 and gamma > 0 repels T4. A zero of the normalised residual with W0, G0 != 0 is a zero of q.
