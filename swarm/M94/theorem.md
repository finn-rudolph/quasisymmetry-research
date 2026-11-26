Last updated 2026-11-26 09:29 by M94 (Claude Fable 5.2)

# M94: the shear chain of the stage-9 model and the edge g -> 0

Nothing here has been read by a referee. Evidence words as in `rules/COMMON.md`; "exact" = an identity read off
M56's Q-model (`swarm/M56/runs/qmodel.pkl`, the lift to Q of M40's stage-9 model) or exact rational linear algebra on
it. Jets are not fields. Explanation, numerics and what they say about (AX)(i): `result.md`.

## 0. Setting and notation

- M40's model of invariant stage-9 jets in axis-type normal form over (h, g, s) (`swarm/M40/theorem.md` Sec. 0): 33
  even kernel coordinates e3_0, ..., e8_6 (level n = chi of degree n, u of degree n - 1), 28 even conditions
  (Phi_1, ..., Phi_5 of M18 Lemma 1, stages 5..9; labels (stage, (a, b, c)) = the coefficient of x^a y^b z^c). Frame:
  the symmetry line is the x-axis, B(0) = u(0) = e_z, n = e_x, b = e_y, W(0) = 2 g.
- Reduced model: the five free coordinates e7_4, e8_0, e8_2, e8_5, e8_6 are 0 (K45). y = (y_lo, y_hi): y_lo = the 14
  coordinates of levels 3-5, y_hi = the 14 others of levels 6-8. F(y; h, g, s) in Q^28: the conditions.
- F = |grad chi|^2, Lq := q + 4hs - h^2 + hg with q = 2 [x^2] u_z (M63's Lq).
- (AX0) stage-9 jets: the zeros of F at g = 0 (bounded invariant stage-9 jets with W(0) = 0; M34 Sec. 0).

## 1. Three exact facts about the model

**Fact 1 (affine in the high levels; exact).** Every monomial of F has degree at most 1 in the 19 coordinates of
levels >= 6. So F = F_0(y_lo; h, g, s) + A(y_lo; h, g, s) y_hi with a 28 x 14 matrix A (28 x 19 with the free
coordinates). Evidence: the assertion in `sbchain.py` (`build`). Reason: a term of Phi_(L-4) has factors u_a, chi_b,
chi_c with a + b + c = L + 1 <= 10, so two factors of level >= 6 leave nothing for the third.

**Fact 2 (the shear rows; exact).** For n = 4, 5, 6 let E_n := e5_1, e6_2, e7_1 (the coordinate of level n + 1). E_n
occurs in no condition of stage < n + 3, and in the conditions of stage n + 3 only in the rows x^(n-2) y and x^(n-2) z,
linearly, with the coefficients

    row x^(n-2) y :  n (n-1) . 2 Lq  =  n (n-1) (-4 e3_3 + 2hg - 2h^2),        row x^(n-2) z :  n (n-1) g      (12 g, 20 g, 30 g).

Evidence: `sbrows.py`, `sbrows.txt` (rows (7,(2,1,0)), (7,(2,0,1)), (8,(3,1,0)), (8,(3,0,1)), (9,(4,1,0)),
(9,(4,0,1))). These three are the only eliminated coordinates whose pivot in M70's back-substitution contains g
(pivots g, g^2, g^3 times monomials in h, s: `elimpivots.py`, `elimpivots.txt`). M63 Sec. 4 has the same column one
stage up (SB = s(x^8): -336 g x^5 z, and 336 = 8 . 7 . 6).

**Fact 3 (the kernel at g = 0; exact at 15 random rational points (y_lo, h, s), so CLAIM as an identity).**
`sbchain.py`, `sbchain.txt` (12 points, seed 2026; 3 more with seed 94 in NOTES):
- rank A = 14 at g = 7/3 and rank A = 13 at g = 0 (on the 19 columns: kernel dimension 5 and 6);
- at g = 0 the column of e7_1 lies in the span of the level-8 columns: k_0 := e7_1 + c e8_3 (c from the row x^4 y)
  is in the kernel. With Fact 2 this is an identity: at g = 0 the column of e7_1 is supported on the z-free row
  x^4 y;
- at g = 0 there is k_1 = e6_2 + (a combination of level-7 and level-8 coordinates) with
  A k_1 = kappa_6 e_(x^4 z of stage 9), kappa_6 = kappa_6(y_lo; h, s) not 0 at every point tested; no such
  combination with level-8 coordinates alone.

**Hand derivation of Fact 2** (elementary; the constants agree with the exact reading, so it is a check and a
reading, not an independent proof of the model's rows). Add to u the shear dv = phi(x) e_y, phi = x^n (M63's direction
SB = s(psi), psi = psi(x); in M64's line coordinates the jets ni_n of u_y along the symmetry line, equivalently of
the line function a). Then exactly

    d(div u) = 0,     d(u.B) = phi chi_y,     d[u, B] = phi grad chi_y - chi_x phi' e_y,     d(u.grad F) = phi d_y F.

In normal form chi_y = h x + ..., chi_x = h y + z + ..., so the lowest parts of the first three are compensated one
level up by dw = (h x^n z, -n x^(n-1) (h y z + z^2/2), -h x^(n+1)), chi unchanged: div dw = 0,
-d_z dw = -(h x^n, -n x^(n-1)(h y + z), 0), dw_z = -h x^(n+1). Since grad F(0) = 2 e_x, dw adds 2h x^n z to
u.grad F. With d_y F = F_yy(0) y + F_yz(0) z + O(2) on invariant jets (F_xy(0) = 0 by the half-turn):

    d(u.grad F) = x^n ( F_yy(0) y + (F_yz(0) + 2h) z ) + O(|x|^(n+2)),     F_yz(0) + 2h = g,     F_yy(0) = 2 Lq,

because W(0) = (grad F x grad G).B at 0 equals 2 (2h + F_yz(0)) = 2g. By M18 Lemma 1 the conditions are the
coefficients of Delta(u.grad F), and Delta(x^n (2 Lq y + g z)) = n(n-1) x^(n-2) (2 Lq y + g z): Fact 2.

Reading: **g = W(0)/2 = d_y d_z |B|^2 (0) + 2h is the coefficient with which the witness system sees a shear of u in
the binormal direction that depends on the normal coordinate only; Lq is half of d_y^2 |B|^2 (0).** At g = 0 such a
shear is invisible at the second generation and is seen one stage later, in one row.

## 2. Limits of solvable affine systems (proved, elementary)

**Lemma L.** Let A(t) (m x n) and b(t) be continuous on [0, t0], let A(t) x = b(t) be solvable for 0 < t <= t0, and
let rank A(t) = r for 0 < t <= t0. If the left kernels ker^L A(t) (dimension m - r) converge along t_j -> 0 to a
subspace L*, then L* lies in ker^L A(0) and l . b(0) = 0 for every l in L*.

Proof. For l_j in ker^L A(t_j) with l_j -> l: l_j A(t_j) = 0 and l_j b(t_j) = l_j A(t_j) x_j = 0; pass to the limit.
QED

So the limit satisfies m - r linear conditions, not the dim ker^L A(0) = m - rank A(0) conditions of solvability at
t = 0, when the rank drops.

**Corollary (the limit set S0).** Let (y(t), h(t), g(t), s(t)), 0 < t <= t0, be continuous zeros of F with
g(t) != 0 -> 0, (h, s) -> (h*, s*), y_lo(t) -> y_lo* and rank A = 14 along the curve. Then y_lo* satisfies 14
conditions l . F_0(y_lo*; h*, 0, s*) = 0, l in L* (a limit of the left kernels), L* inside the left kernel of
A_0 := A(y_lo*; h*, 0, s*), which has dimension 15 where rank A_0 = 13 (Fact 3). The 15 conditions together say that
y_lo* is the low part of an (AX0) stage-9 jet. The curve itself is not assumed bounded in y_hi.

## 3. The pole of the jet (from Facts 1-3; the non-degeneracy is an assumption)

Assume Fact 3 as an identity and write k_0(y_lo; h, s), k_1(y_lo; h, s) for its vectors. By Fact 2,
A k_0 = g w with w = 30 e_(x^4 z) + (entries on z-free rows), identically; the z-free rows of stage 9 are spanned by
the constant level-8 columns. Hence for k(g) := k_0 - (30 g / kappa_6) k_1 + g (a level-8 vector):

    A(y_lo; h, g, s) k(g) = O(g^2)        wherever kappa_6 != 0.                                              (3.1)

So the smallest singular value of A is O(g^2) at bounded y_lo, with singular vector k(g) -> k_0.

**Proposition P (structure of the escape; conditional).** In the situation of the Corollary assume
kappa_6(y_lo*) != 0, rank A_0 = 13 and (N): the smallest singular value of A along the curve is >= c g^2, c > 0. Then
 (a) y_hi(t) = O(g^-2); more precisely y_hi = (delta(t) / sigma(t)) k(g) (1 + o(1)) + O(1), where sigma ~ g^2 is the
     smallest singular value and delta = l_s . F_0 its left singular vector applied to F_0;
 (b) if y_lo* is not the low part of an (AX0) stage-9 jet (delta(0) != 0), then e7_1 ~ C / g^2 and
     e6_2 ~ -(30 C / kappa_6) / g with C != 0, all coordinates of y_hi outside the compensations of k_0, k_1
     staying O(1) ("class 2");
 (c) if delta(t) = O(g), the pole has order at most 1, along k_0: e7_1 ~ c' / g, e6_2 bounded ("class 1"); then
     y_lo* is the low part of an (AX0) stage-9 jet.

Proof: A y_hi = -F_0 has the unique solution y_hi = -A^+ F_0 (rank 14 = number of columns); split along the
singular vectors; 13 singular values are bounded below because rank A_0 = 13; (3.1) identifies the last right
singular vector up to O(g). (c): delta -> 0 gives the 15th condition by Lemma L's argument. QED

Level: (a)-(c) are proved from Facts 1-3 under (N) and the stated assumptions; Fact 3 is exact at random points
only, (N) is an assumption. Numerically (`classify2_70.txt`, the 50 half-arcs of classes 1 and 2): at the arc
points' y_lo the matrix A(g = 0) has sigma_14 / sigma_1 < 1e-16 and sigma_13 / sigma_1 between 2e-5 and 2e-2 (rank
13), and the observed orders are exactly (0, 1, 2) or (0, 0, 1) for (e5_1, e6_2, e7_1), which is what (N) gives.
With e5_1 unbounded the same mechanism has three links (pole 3): one such half-arc exists (`result.md` Sec. 2).

## 4. What is not proved

- Fact 3 as an identity in y_lo (it is a linear-algebra statement on a 28 x 19 matrix with polynomial entries:
  provable by a symbolic rank computation; not done).
- kappa_6 as a function. Expected (heuristic, from a = -G_par / G_perp on the symmetry line, M34 Lemma 1 (a)): a
  multiple of g'(x0), the derivative of g along the line, so that kappa_6 != 0 is M34's "simple zero".
- Everything about stage 10 at the edge (`result.md` Sec. 3-4) is numerical: that F1..F4 are blind to k(g) to second
  order, and that F5 sees it at first order.
