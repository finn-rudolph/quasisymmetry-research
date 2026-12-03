# Off-round stage-nine axis rank drops with arbitrary prescribed elongation

**Proposition (complete written proof, internally checked).** For every a,d > 0 there is an
analytic member of T whose axis Hessian is diag(a,d) and whose stage-nine axis Jacobian has
rank at most 672. The construction leaves six lower-degree Cauchy/profile choices continuously
free (one must be nonzero), and arbitrary analytic tails once the listed coefficients are fixed.
When a ≠ d these examples disprove the proposed implication that a nonround elliptic Hessian
forces stage-nine rank 673 at the axis. The explicit (a,d) = (1,2) member below is regular at
stage eleven and hence is outside E_all.

## Normalize the magnetic direction

Set R0 = I0 = 1, R = 1 + x, y = z. Introduce W by dW/dψ = 1/I(ψ) and W(0) = 0, and write ψ = Φ(W).
Then Φ'(0) = 1 and the magnetic direction ratios are W_y, 1, −W_x. The Grad–Shafranov
equation becomes

    ΔW − W_x/R + U(W)(1 + |∇W|²) + R² V(W) = 0,
    U = I'(ψ),    V = P'(ψ)/I(ψ).                                    (1)

Here and below Δ is the flat two-dimensional Laplacian. Every analytic choice of U,V with V(0) ≠ 0
yields analytic profiles of the original class. In fact Φ''/Φ' = U, Φ(0) = 0, Φ'(0) = 1,
I(Φ) = Φ' and d(P(Φ))/dW = (Φ')² V. Put S = U + V. Take reflection-even Cauchy data for (1),
given by W(x,0) and W_y(x,0) = 0. Its homogeneous quadratic term is W2 = (ax² + dy²)/2
if the radial coefficient is a/2 and S0 = −a−d. At the critical point the Hessian is the same for
ψ. Cauchy–Kowalevski extends the resulting finitely specified data to an analytic equilibrium.

## Triangular finite shear

We construct v = A e_R + R e e_θ + Z e_z independent of θ. Substituting the normalized field
direction in X26's four invariant strain equations gives

    A_x + A/R + Z_y = 0,
    R e_x = q(A_y+Z_x) − 2r A_x,       R e_y = −r(A_y+Z_x) + 2q Z_y,
    R²(r e_x − q e_y) + 2A = 0,          q = W_x, r = W_y.           (2)

Eliminating the two twist derivatives gives the triangular equation

    A = R [r² A_x − qr(A_y+Z_x) + q² Z_y].                           (3)

Start with Z1 = x, A1 = 0, and all fields zero at the origin. In each degree m ≥ 2,
(3) determines A_m from lower mode coefficients. It is odd in y. Divergence then gives an
even Z_m with the single integration constant h_m x^m. The remaining condition is that the
two derivatives prescribed for e by (2) agree under cross-differentiation. Its homogeneous
degree-(m−1) part D_m is odd in y. The fresh h_m contributes only

    d m(m−1) h_m x^(m−2)y.                                           (4)

Indeed it changes A_y + Z_x by m h_m x^(m−1) while preserving Z_y and A_x. Using
q1 = ax and r1 = dy in (2) gives (4). The fresh flux W_(m+1), denoted WN with N = m+1,
contributes 2 ∂xy WN to D_m, since the constant term of A_y + Z_x is 1 and A_x, Z_y vanish
at the origin. New WN does not enter (3) at degree m. These facts make every new equation affine
in h_m and the two fresh flux data.

A change f_N in the coefficient of x^N in W(x,0) contributes the harmonic polynomial
f_N Re(x+iy)^N to WN. At N = 2k+2 the fresh profile sum S_k contributes the solution with
zero Cauchy data of ΔWN = −W2^k. At N = 2k+3 the fresh split V_k contributes the zero-data
solution of ΔWN = −2x W2^k. To check this, write the profile terms of (1) as
S(W)(1+|∇W|²) + V(W)(R²−1−|∇W|²). The two multiplying expressions start at degrees 0 and 1
with coefficients 1 and 2x. Thus no lower equation depends on a new coefficient.

For m = 2,3 there is just the monomial with y-exponent one; (4) fixes h_m. At m = 4,5 the
monomial with y-exponent three is also present. The coefficient of 2 ∂xy Re(x+iy)^N in that
slot is 8(N−4) binom(N,4) and is nonzero. Use f_N there and then h_m in the first slot.
For m = 6,7 there are two slots beyond (4). In the y^3 and y^5 slots, the columns from the
radial coefficient and the new profile have the following two-by-two determinants.

- At N = 7, the harmonic column is (840, −84). Write a particular solution for the new V2
  as p x^5 y² + q0 x³ y^4 + r0 x y^6. Its Laplacian gives
  6q0 + 30r0 = −d²/2 in the xy^4 slot. Its compatibility column is (24q0,12r0).
  The determinant is 336(6q0+30r0) = −168d².
- At N = 8, the harmonic column is (2240, −672). Write the analogous coefficients of
  x^4y^4 and x²y^6 as q0,r0. The x²y^4 slot of −W2³ gives
  12q0 + 30r0 = −3ad²/8. The compatibility column is (32q0,24r0).
  The determinant is 1792(12q0+30r0) = −672ad².

Both are nonzero on the stated real elliptic region. Choose f_N and the fresh profile to kill
those two slots and h_m to kill the first. The continuously free quantities at m = 2,3,4,5
are f3, V0, f4, S1, V1 and S2. Only V0 ≠ 0 is required for T.

The constructed twist has zero curl through degree six. Integrating yields e through degree
eight with the two prescribed derivatives through degree seven. Choose A8 from (3) and Z8
from divergence; this maintains (2) through degree seven. Consequently v is a degree-eight
strain jet at the axis with nonzero symmetric shear (A_y+Z_x)(0) = 1. No continuation to
higher degrees is part of this argument.

## Translate the shear into an axis rank drop

Use the finite lift in reduction.md to obtain a stage-nine tangent whose linearized normalized
strain is nonzero at the centre. At a nearby centre of the (H) ray, the tangent space to X18's
exact family N_9 is 58-dimensional, solves J9 and kills the normalized strain at the centre
(the family has symmetric lower jets). Thus the matrix obtained by appending normalized
strain rows to J9 has rank at most 673 at every such centre. The rank upper bound passes to the
axis by continuity of this augmented matrix, since F,C ≠ 0. The constructed tangent solves
J9 but does not solve the augmented matrix. Hence rank J9(axis) ≤ 672, as asserted.

## Exact rational example and subsequent stage

The (a,d) = (1,2) example uses V0 = −1 and puts the other five free choices above equal to
zero. The only nonzero profile coefficients besides S0 = −3 and V0 are

    V2 = 724763/4,      S3 = −82905865/12.

The radial W(x,0) has coefficients (ordinary powers, starting at degree zero)

    0, 0, 1/2, 0, 0, 1313/48, −32897/240, −5680987/6720, 1456973929/161280.

Set every higher normalized profile and radial Cauchy coefficient to zero. The exact rational
script design.py verifies the original four invariant equations through degree seven, the
normalized GS equation through degree six, and the unit shear. Output is in design.txt.

Converting the analytic Cauchy and profile specifications to the original ψ profiles gives a
separate Cartesian X18 rank check in design_rank.py. Its output design_rank.txt exhibits rank
672 at stage nine modulo 40009 and 40031, hence the characteristic-zero rank is exactly 672
by the matching upper bound. At stage eleven it has the full regular rank 1174 at both primes.
The upper bound passes to the axis from the (H) ray, so the characteristic-zero member is
regular at a nearby guarded point. Stage ten gives rank 900 modulo both primes. A second exact
calculation (rational_rank.py, rational_rank.txt) takes normalized W as input, constructs the
meridional matrix in reduction.md over Q, clears row denominators and uses FLINT integer-matrix
rank. The meridional ranks 111, 140 and 173 give full J nullities 59, 64 and 68 at stages nine,
ten and eleven respectively. In particular the stage-ten drop also occurs over Q.
