# Exact finite-stage strain reduction at a tokamak

**Proposition (written proof, internally checked).** Consider a symmetric analytic or formal
background with F(0) C(0) nonzero and a nonvanishing normalized Killing generator K. Let V_n(B)
be the space of ordinary degree-n vector jets satisfying div v = 0 and (Dv + Dv^T) B = 0 through
degree n−1. For X18's full stage L ≥ 3, including both free pressure-coordinate profiles,

    dim ker J_L = 4L − 1 + dim V_(L−1)(B).                        (1)

Thus the regular-nullity test is dim V_(L−1)(B) = L + 14. The formula applies at a
pressure-critical centre. Only the field direction enters V_n(B).

## Proof of (1)

Use ordinary total-degree truncations. Equality to order m below means equality through and
including degree m. Multiplication by analytic coefficients and division by units preserve the
order. Differentiation loses one order. A transport equation with nonzero leading vector recovers
one order. The construction works over dual numbers about an exact symmetric background.

As in X20's normalization, fix the nonzero normalization constant a(0) and define

    a_p/a = (C_p − D)/C,  dψ/dp = 1/a,  ψ(0) = 0,  p = P(ψ),  I = C/a,  k = u/a.

Then I' = D and P' = a, with primes on the left in the flux coordinate. The spatial differential
of p plays no role in this ordinary one-variable reversion. At stage L the change between
C_0,…,C_(L−1), D_0,…,D_(L−2) and I_0,…,I_(L−1), P_2,…,P_L is triangular and
invertible with P_1 = a(0) fixed. For each such profile variation there is an actual symmetric
variation with fixed K, by the analytic quotient GS Cauchy construction or its formal recursion.
This splits off 2L−1 dimensions. Work henceforth with fixed profiles. The variations b, q, v
of B, ψ, k have degrees L−1, L, L−1 respectively, with q(0) = 0.

The algebraic cross and dot equations, including pressure tangency, give through order L−1

    B × v + b × K = ∇q,          B·v + K·b = I'q.                 (2)

The correction in B × k = ∇ψ − B(ψ)B/F is the tangency residual, retained through degree L−1.
Conversely (2) recovers the algebraically defined witness and pressure tangency to the same
order. Force, magnetic divergence and quasisymmetry are retained through degree L−2. They
imply div v = 0 through L−2. In fact, differentiating the algebraic numerator of u gives

    F div u = C div B + (C_p + D + C/F) B(p) − ∇p·(curl B + u + DB) − u(F).

Division by a(p) introduces only a multiple of u(p) = C B(p)/F. Taking curl of (2) using
the two divergences gives [K,b] + [v,B] = 0 through L−2. Cartan's formula gives

    (Lie_k B♭)♯ = (curl B) × k + ∇(k·B) = [k,B] + (Dk + Dk^T) B.

The force, cross and dot identities make the first expression zero to first variation through
degree L−2. Subtract the commutator. Since DK + DK^T = 0 on the background, v belongs to V_(L−1).

For surjectivity, retain the orders in X20's lifting proof (X20/strain_reduction.md, Section 3).
Given v in V_(L−1), solve Kq = −v(ψ) to order L−1 in flow coordinates from arbitrary transverse
degree-L initial data, with q(0) = 0. This gives q through L. Equations (2) then give

    b = [K × (∇q − B × v) + (I'q − B·v)K]/(K·K)                 (3)

through L−1. The transport equation supplies the K-component of the cross relation.
X20's Lie derivatives of (2) consume only one order. Explicitly, through L−2,

    ∇(vψ) = [v,B] × K − B × [K,v],
    K·[v,B] − B·[K,v] = I'v(ψ).

These two identities follow from divergence and strain respectively. Applying K to (2) now
yields [K,b] + [v,B] = 0 through L−2, by taking its cross and dot with K. Taking curl of (2)
gives div b = 0 through L−2. Dotting the cross identity with the magnetic field gives linearized
magnetic tangency through L−1. The QS equation follows through L−2 from the commutator and
strain using k(F) = 2 B·[k,B] + 2 B·S_k B, where S_k = (Dk + Dk^T)/2.

Cartan's formula in the reverse direction gives e × K = 0 through L−2 for

    e = curl b + P'v + P''qK + I'b + I''qB.

So e = cK through L−2. Its divergence using the transport, tangency and divergence equations
gives Kc = 0 through L−3. The degree-(L−2) jet of c is therefore meridional in flow coordinates.
Add a K-invariant q0 to q and its magnetic increment from (3). This adds the linearized quotient
GS operator applied to q0 to the coefficient c (X20/strain_reduction.md, equation (13)).
Its degree-(L−2) equation is solved by the second-order elliptic Cauchy recursion on degree-L
jets with zero Cauchy data. The corrected q,b solve the full linearized stage.

For v = 0 the transport equation makes q invariant, (3) fixes b, and only the homogeneous
quotient GS equation through degree L−2 remains. Its Cauchy value and normal derivative
through degree L and L−1, with q(0) = 0, contribute exactly 2L free coefficients. This gives (1).

## Meridional initial-data matrix

For K = ∂θ use R = R0 + x and z = z0 + y. Put s = B_R/B_θ = ψ_z/I and t = B_z/B_θ = −ψ_R/I.
The toroidal field component B_θ is nonzero. Write v = A e_R + R e e_θ + Z e_z and U = (A,Z,e).
The doubled off-diagonal strains are R e_x + A_θ/R, A_y + Z_x and R e_y + Z_θ/R.
The diagonal strains are A_x, A/R + e_θ and Z_y. Setting their matrix product with (s,1,t) to zero
gives the evolution ∂θ U = H U, where

    (HU)_1 = −R² e_x − R[2s A_x + t(A_y + Z_x)],
    (HU)_2 = −R² e_y − R[s(A_y + Z_x) + 2t Z_y],
    (HU)_3 = −A/R + s² A_x + st(A_y + Z_x) + t² Z_y.

Substitution into divergence gives the one constraint

    CU = (1 + s²)A_x + st(A_y + Z_x) + (1 + t²)Z_y = 0.

The coefficients of H and C are independent of θ. The initial trace U0(x,y) = U(x,y,0) determines
all degree-n coefficients by ∂θ^j U(x,y,0) = H^j U0 through degree n−j. The complete residual
on the three meridional jets of degree n is

    C H^j U0 = 0 through degree n−1−j,     0 ≤ j < n.              (4)

At L = 9 the resulting matrix has 120 rows and 135 columns, with required rank 112. The proof is
a triangular recursion on the angular Taylor coefficient. Truncating the working series to degree
n is exact since each subsequent application of H loses no more than one degree.

Solving C = 0 for Z_y with the unit 1 + t² leaves the two-variable jet of A, the one-variable
initial value of Z, and all of e. The principal second-order operator on e in C H U0 is

    −R² [(1 + s²) ∂xx + 2st ∂xy + (1 + t²) ∂yy].

The terms from A,Z are independent of e after eliminating Z_y. Solving for e_yy leaves its two
one-variable Cauchy data. At n = 8 the remaining matrix has 56 rows and 71 columns, with target
rank 48.

The independent cylindrical implementation is meridional.py. It reuses just the GS background
recursion from the brief. The checks against the X18 matrix on four seeds and four stages
over two primes are in meridional_check.txt.
