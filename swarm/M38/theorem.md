# M38: statements

Setting: the vacuum witness system E of the guide (eq. (2.9): Laplace chi = 0, div u = 0, [u, grad chi] = 0,
u . grad chi = 1), stage-L jets as in guide Definition 4.1, F = |grad chi|^2, G = B . grad F, W = det(grad F, grad G, B),
S = sym grad u, H = Hess chi(0). U = {G != 0, W != 0}. Statements about jets are not statements about fields.
Evidence levels are stated with each item. Nothing here is a FOUND; no real stage-10 jet with strain at a point of U
was found, and none was excluded beyond what is listed.

## 1. Normal form and kernel coordinates at a generic point (proved; elementary, given X12's symbol lemma and M18 Lemma 1)

**Lemma 1 (normal form).** Every real stage-L jet (L >= 2) with u(0) not parallel to B(0) and S(0) != 0 is equivalent
under the gauge group (isometries fixing the point, dilations, (chi, u) -> (chi/mu, mu u), mu != 0) to a jet, unique up
to the group Z2 x Z2 described after the proof, with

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

Stabiliser of the normal form (correction after the referee report; the first version named the mirror only). The
elements (g, mu), g in O(3), with g B(0) / mu = e_z and mu g u(0) = (a, 0, 1) are: mu = 1 with g = id or the mirror
m: y -> -y; mu = -1 with g = the half-turn about e_y or g = -id. So the normal form is unique up to Z2 x Z2 =
{id, m, tau, m tau}, tau = (half-turn about e_y) composed with (chi, u) -> (-chi, -u):

    m:   (H12, H23, theta, omega) -> (-H12, -H23, -theta, -omega),   G0 -> G0,   W0 -> -W0;
    tau: (H11, H13, theta) -> (-H11, -H13, pi - theta),              G0 -> -G0,  W0 -> W0;
    on coefficients: m multiplies the coefficient of x^i y^j z^k by (-1)^j (chi, u_x, u_z) or (-1)^(j+1) (u_y);
                     tau by (-1)^(i+k+1) (chi, u_y) or (-1)^(i+k) (u_x, u_z).

On U (G0, W0 != 0) the orbit is free and "G0 > 0, W0 > 0" picks one representative (`cover.py`). The fixed points of
tau are the jets with H11 = H13 = 0, s = 0 and the half-turn parity: M18's stellarator-symmetric jets (Claim A (c)).

Consequences: G(0) = 2 H33 = -2 a H13, and W(0) = F_x G_y - F_y G_x at 0 with grad F(0) = 2 H e_z,
grad G(0) = 4 H^2 e_z + 2 (chi_xzz, chi_yzz, chi_zzz)(0).

**Lemma 2 (structural row basis).** For n >= 3 let A_n be the matrix of the level-n equations in the level-n unknowns
(chi_n: all monomial coefficients, u_(n-1)) for B(0) = e_z, u(0) = (a, 0, 1). The rows other than
(i) the z-component of the bracket at monomials with z-exponent >= 1, and (ii) the equation u . grad chi = 1 at
monomials with z-exponent >= 3, are a basis of the row space of A_n: their number is
5 C(n,2) + C(n+1,2) - C(n-1,2) - C(n-2,2) = dim(unknowns) - (n + 5) = rank A_n.

Proof. (X12's symbol lemma: dim ker A_n = n + 5 whenever B(0), u(0) != 0.) The number of listed rows equals
dim(unknowns) - (n + 5) (an identity in n; asserted in `gen.py` for n = 3..10). So it is enough to show that a
homogeneous pair (chi_n, u_(n-1)) annihilated by the listed rows is annihilated by all rows: then the listed rows have
the kernel of A_n, hence rank = rank A_n = their number. Write D = a d_x + d_z and E_lap = Laplace chi,
E_div = div u, E_i = D d_i chi - d_z u_i (i = x, y, z), E_dot = D chi + u_z. Identically
d_x E_x + d_y E_y + d_z E_z = D E_lap - d_z E_div, so if E_lap = E_div = E_x = E_y = 0 then E_z does not depend on z; its
z-free part is a listed row, so E_z = 0: the rows (i) vanish. Next d_z E_dot + E_z = 2 D d_z chi identically, so
Laplace(d_z E_dot) = 2 D d_z E_lap - Laplace E_z = 0. The listed rows of E_dot leave E_dot = z^3 p with p of degree
n - 4, and p = sum_k z^k p_k(x, y) gives [Laplace d_z (z^3 p)]_(z^k) = (k+3)(k+2)(k+1) p_k + (k+1) Laplace_2 p_(k-2):
triangular in k with non-zero diagonal, so p = 0: the rows (ii) vanish.  QED

Numerical check for n = 3..10: `v1_engine_check.py` (rank A_n = number of listed rows; in the QR charts the square
blocks M_n(a) have condition number <= 4e5 for a = 0.05 .. 20; the structural chart is usable for a < 1.5 only,
its condition number is 9e13 at a = 20).

**Engine (`gen.py`).** Parameters p = (p2; c_3; ...; c_L), c_n = n + 5 free coefficients of level n (chosen by a
pivoted QR of the kernel of A_n at a reference value of a; for a < 1.5 the structural choice u_x[x^i y^(n-1-i)],
u_y[x^(n-1)], chi[x^n], chi[x^(n-1) y], chi[x^(n-1) z], chi[x^(n-2) y z]). The other coefficients of level n are obtained
by solving the row basis of Lemma 2 (a square system). Conditions q_n = C_n R_n(X), n = 4..L, C_n = Laplace(d_z e_dot +
e_br,z) (M18 Lemma 1); on a stage-(n-1) jet q_n = [Laplace(u . grad F)]_(n-4).

**Proposition 3 (zeros are jets).** If q_4(p) = ... = q_L(p) = 0, then X(p) is a stage-L jet; conversely every stage-L
jet in normal form is X(p) for p = its free coefficients, in every chart whose blocks M_n(a) are invertible at the
jet's value of a (the QR chart at aref = a always is one). Hence, in normal form with |S(0)| = 1, stage 10 is: 84
polynomial-rational conditions (1 + 3 + 6 + 10 + 15 + 21 + 28) in 84 parameters (7 + 8 + ... + 14), the 15 parameters
of level 10 being free. (Numerically, five combinations of the level-9 parameters do not enter the conditions: the
level-9 junk of M16; this is observed, not proved here.)

Proof. Induction on n as in M36 theorem.md Prop. 3: if the levels < n form a stage-(n-1) jet, the pivot rows of level n
hold by construction, the rows (i) vanish by the divergence syzygy, and then C_n R_n = Laplace d_z (z^3 p) where
z^3 p is the residual of the rows (ii); so q_n = 0 forces p = 0.  QED

Checks (`v1_engine_check.py`, `t1_staged.py`, `v2_known_jets.py`): derivatives against finite differences (dq/dp 1e-9; dX/dp 1.5e-7, the accuracy of the difference quotient); at
stage-9 jets found by the engine all 765 equations of M36's independent `JetSys` vanish (1e-10 relative) and the solution
set has dimension 28 = dim Z_9 - 5 (rank of d(q_4..q_9)/dp = 56 of 56); at X12's certified stage-9 centre the engine
reproduces the jet (3e-15) and max |coefficient of [Laplace(u . grad F)]_6| = 3.35573259e-6 (X13: 3.3557324e-6); at
stage-9 jets the 84 x 84 Jacobian of the stage-10 system has exactly 5 zero singular values (numerically; the level-9
junk of M16).

## 2. Linear structure used by the search (proved)

**Lemma 4 (M36 Lemma 1 in kernel coordinates).** For fixed (p2, c_3, c_4, c_5) the conditions q_4..q_10 are affine
functions of (c_6, ..., c_9), and q_4, q_5, q_6 do not depend on them.

Proof. A product of two coefficients of levels j, k sits in an equation of level j + k - 1; for j, k >= 6 this is >= 11.
The dependent coefficients of level n >= 6 are obtained from linear solves whose right-hand sides are, by induction,
affine in (c_6..c_n); the matrices depend on a only.  QED

So "stage 10" is a separable least-squares problem: 50 linear parameters, 34 nonlinear ones (the 5-jet). `vp.py`
eliminates the linear ones exactly at every step (variable projection).

## 3. Scaling of the conditions and the degenerate limits (bookkeeping, small lemmas, numerical confirmation)

In the normal form with |S(0)| = 1 the search space is not compact, and the conditions decay for trivial reasons in
several limits; a minimisation of |q| without precautions ends there. Write eps = |H| / |S(0)|.

- **T1 (eps -> 0, a fixed): the uniform field.** chi = z with u = (psi_y, -psi_x, 1), psi(x, y) arbitrary, is an exact
  solution of E with arbitrary strain. On jets whose level-n part of chi is O(eps^(n-1)) while S(0) = O(1), the
  conditions are q_n = 2 [S : Hess F]_(n-4) + ... = O(eps^(n-2)) (M21 Lemma A: they are linear in the strain, and Hess F
  has weight >= 1 in Hess chi). Observed: plain minimisation at |S(0)| = 1 runs to H -> 0 with |q_10| ~ eps^9. The limit
  object is a class-(a) jet (u . B = 0) at a zero of u; there W = 0.
- **T2 (eps -> oo): symmetric jets.** The conditions are linear in the strain; near regular symmetric jets there is
  nothing else (X15), exceptional ones are boundary zeros (X17).
- **T3 (W(0) -> 0 at fixed H): rank one.** X7's fields with a non-Killing witness: genuine stage-10 jets with strain;
  the search without walls converges to them (2 of 40 starts).
- **T4 (G(0) -> 0).** Either a -> 0 (axis type; not reachable in this chart) or H13 -> 0: M18's stellarator-symmetric
  stage-10 jets with strain and W != 0; the search with G0 open converges to them (6 of 60 starts, no symmetry imposed).
- **T5 (a -> oo): class (a) with a shear witness.**

**Lemma 5 (shear witnesses; elementary).** Let chi0(y, z) be harmonic, B = grad chi0, psi a harmonic conjugate
(B . grad psi = 0), g a function of one variable. Then u = g(psi) e_x satisfies div u = 0, [u, B] = 0, u . B = 0,
u . grad |B| = 0, B x u = grad(int g d psi), and S_u = (g'(psi)/2)(e_x (x) grad psi + grad psi (x) e_x), which is
non-zero where g' != 0. For the tilted field chi0 + k x the same u has u . B = k g(psi), so u / (k g(psi)) = e_x / k is
its normalised witness: a Killing field with a = |u(0) x B(0)| / (u(0) . B(0)) of order 1/k.
Proof: u has only an x-component, which does not depend on x; B does not depend on x and has no x-component.
[u, B] = (u . grad) B - (B . grad) u = 0 - (B . grad g(psi)) e_x = 0.  QED

So as k -> 0 the normalisation u . B = 1 of E degenerates: jets of E near (chi0 + k x, e_x / k + shear) violate the
equations only at relative order k = 1/a. This is the drift seen in the first production run (28 % of the runs:
a = 6..11, slowly decaying defect). In class (a), W = 0 (W u = grad F x grad G and W = lambda u . B), so this corner is
also outside U, but the wall on W0 alone does not stop the drift.

**Scale-invariant residual used by the search.** q_n / N^(n-2), N = |W0|^(beta/3) |G0|^gamma |H|^(1-beta-gamma)
(homogeneous of degree one in Hess chi: "linear in S, degree n - 2 in H"), times sqrt(1 + (sig_min/sigma)^4)
(sigma = |S(0)| / |grad u(0)|, against T2) and sqrt(1 + (a/a_max)^4) (against T5). For beta = gamma = 0 the limits T1, T2
are neutral; beta > 0 repels T1, T3 and gamma > 0 repels T4. A zero of this residual at a real jet with W0, G0 != 0 is a
zero of q (the factors are positive); every reported zero is cross-checked without normalisation (max |q_n| / max
|X_(n-1)| at round-off) and with M36's `JetSys`. (For COMPLEX jets holomorphic wall factors have zeros of their own;
one such false zero occurred and was caught by the cross-check; the complex runs use no walls.)

## 4. Numerical statements (CLAIM level; details and numbers in result.md)

**Claim A (controls).** With the normalised residual and walls of Sec. 3, variable-projection LM from generic random
starts converges to (a) stage-9 jets in U in 14 of 16 starts; (b) with W0 open, stage-10 jets with strain on W0 = 0
(2 of 40); (c) with G0 open, stage-10 jets with strain, W0 != 0, on G0 = 0, H13 = 0, a != 0 (6 of 60), which are exactly
invariant under the half-turn about e_y through level 8: M18's Proposition 4 family, here of dimension one modulo the
level-9 junk in the normal form; none of them extends to stage 11. The zeros of (c) satisfy all 1045 stage-10 equations
of M36's `JetSys` to 2e-33 after refinement at 40 digits.

**Claim B (main search).** With W0, G0, a and the relative strain walled off, no start out of 449 (direct) + 191 (two-phase) + 123 (weaker walls) + 139 (earlier variant) converges to a stage-10 zero; 336 converged local minima of run A3 are
pairwise different except for one pair. (Chao1 then gives ~5e4 local minima, but with a single doubleton, f2 = 1, this
number is hardly determined; the Good-Turing estimate of the unseen basin mass is f1/n = 334/336: the minima are
essentially unsampled.) The same on the umbilic stratum Q = 0 (257 starts). Of the 763 starts of A3 + A6 + A7, 153 ended
unconverged (maxit / blowup / stall) and count as starts; the two-phase run A6 drops starts whose stage-9 phase fails
without counting them. By the rule of three, 0 hits in 902 (257) starts excludes only zero sets found by more than
0.3 % (1.2 %) of the starts in the sampled, walled region.

**Claim C (the lowest near misses are not regular zeros).** (Weakened after the referee report: the first version
said "positive local minimum in exact arithmetic", which is not shown.) At the two lowest candidates examined
(W0/|H|^3 ~ 5e-3), Levenberg-Marquardt with the conditions in 30-digit arithmetic and a 15-digit Jacobian does not
converge quadratically: the dilation-scaled residual falls 2.4e-11 -> 3.8e-13 (resp. 2.1e-11 -> 1.3e-12) and then creeps
down by <= 0.2 % per iteration, with relative gradient 3e-3..2e-2 at iteration 12 (not stationary; W0 still drifting);
at a control zero the same iteration gives 7e-13 -> 3e-24 in three steps. So these points are not regular zeros
limited by round-off. NOT shown: that a positive local minimum is nearby; where the valleys end (the runs with W0
pinned closer to zero were stopped at the iteration limit while still falling, so their larger residuals are
unconverged upper bounds and say nothing about W0 -> 0).

**What is not claimed.** That no real stage-10 jet with strain exists on U. Only zero sets with large basins are
excluded in the sampled region. The planted isolated zero (the constant F^(p*), |F^(p*)| = 1e-5, subtracted) has about
the basin of ONE local minimum, i.e. ~1/#minima per start, so 0 hits in 86 starts was the expected outcome and
measures nothing yet; the calibration at scale is the cluster job CAL (`cluster/README.md`).
