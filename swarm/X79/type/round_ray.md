# Exact orders of the two high-degree directions on a ray from a round axis

Evidence level: written characteristic-zero proof, internally checked, awaiting referee.
The calculation classifies the transfer on fields whose lower jet is fixed. Finite
strains with moving low jets can impose further exceptional conditions on the full
rank test.

Let x(t) be a real analytic meridional ray from a round magnetic axis in T. Choose
a continuously oriented analytic orthonormal Cartesian frame at each centre with
longitudinal direction B/|B| and first transverse direction along k, as in two_step.md
(the signs of the frame may be fixed locally). Let

    σ=M11−M22+i(M12+M21),     j=ord_t σ(t).

If j is finite, the two nonunit elementary divisors of the second-prolongation
obstruction on the once-prolongable degree-m strain symbol, m≥4, have orders
2j and 2j. The other three divisors are units. If σ vanishes identically along
the ray, precisely the two harmonic transverse stream directions survive this
transfer locally along the ray. For a generic ray 1≤j≤4 by round/shear_free.md,
so both divisors have order at most eight. In particular the frequently measured
order two occurs precisely when this ray sees the shear to first order, for this
high-degree transfer.

Here and below an elementary divisor refers to a matrix over the power series ring in
the centre parameter t, after invertible changes of source and target. Complexification
preserves the orders and is convenient for the two harmonic polynomials. The spatial
Taylor variable s used along the magnetic direction at each fixed centre is separate
from t.

## The complete second obstruction

Use the five-parameter solution of equation (5) in two_step.md. For each harmonic H
choose its particular divergence-free U with κ∂yΔf=2M:Hess H by any fixed
linear right inverse for ∂yΔ on homogeneous polynomials. The particular U is linear
in the shear parameters, divided by the unit κ. Add the three choices (8) independently.

Equation (6) of two_step.md has no terms of s-degree greater than four. Its fourth
coefficient vanishes identically: the Laplacian of k^T(Hess H)k vanishes, and
div[S((2/3)(Hess H)k) k]=0 by harmonicity. Its constant coefficient can always be
cancelled with ΔH2, the new freely specifiable meridional h datum. In its linear
coefficient the free divergence-free U1 contributes −k·ΔU1, onto the full target
as in (5). These choices leave the coefficients of s² and s³ unchanged. Finally
the undifferentiated divergence equation at s=0 determines div U2; it has a
homogeneous solution. This proves that the two coefficients of (6) of orders 2
and 3 in s are the complete obstruction to a second prolongation, with all
eliminations split locally analytically.

## The coefficient at a shear-free centre

Keep M conformal, meaning M=u Id plus a skew matrix. For the two harmonic H choices
take U=0, and choose H1=0, U1=0 in (4). Put L=Hess H and N=D_X(∂s t_field) at the
centre, where t_field=B_transverse/B_s. Then (6) at order s² has value

    (2N−3kk^T):L.                                                    (12)

Indeed h_(m+2) at order s² is −P^T L P/2. Its transverse Laplacian vanishes:
tr L=0, M M^T is scalar, and the third derivative tensor of H has zero trace.
Likewise div(LP)=0, Δ(LP)=0 and S(LP):M=2u div(LP)=0. The remaining terms
in (6) are 2 div(L NX)=2L:N and −3 k^T L k. In particular (12) is harmonic
of degree m−2 even for arbitrary second derivatives of the direction field.

At the magnetic axis in the unflipped transverse coordinates (δR,δz) of two_step.md,
write r=ψ_z/I, v=−ψ_R/I. At longitudinal coordinate zero the longitudinal derivatives
of the two direction ratios are −(1+r²)/R and −rv/R, respectively, by differentiating
the cylindrical-to-Cartesian direction ratios. Hence N=diag(1/ρ²,0) at the critical
point, k=(−1/ρ,0) and 2N−3kk^T=−kk^T. This identity is equivariant under a change
of transverse frame. Formula (12) maps H=ζ^m and its conjugate to independent
nonzero multiples of ζ^(m−2) and its conjugate. In addition the real stream
U=e2 x^m maps to −m(m−1)Γ x^(m−2)/2, independent of both because Γ≠0.
These give three unit pivots along the ray. The only two kernel parameters at t=0
in this five-dimensional transfer are the harmonic streams U=ℓζ^m and its conjugate.

## Eliminating the unit block

In the s² target, decompose the degree-(m−2) polynomials into the fixed span
of the two harmonics and x^(m−2), and any complementary subspace.
Use the first span to eliminate the three unit columns (H, conjugate H, real stream).
The two harmonic stream columns have, before elimination, only harmonic s²
components, diagonal nonzero constant multiples of κσ and κ conjugate σ in
the harmonic basis. They have no s³ component. In eliminating these columns the
induced H, conjugate H coefficients have order ≥j, and after division by t^j their
two-by-two coefficient matrix at t=0 is invertible by (12).

The complementary s² part of the H-columns is O(t^j). To verify the order even
when the ray has high tangency, view the calculation as analytic in (κ,M,N,c,T)
and replace M by its conformal part, keeping the other coefficients fixed.
The change in every coefficient is O(t^j), and (12) has zero complementary
component for every conformal M and every N. The real stream has no complementary
component by (10), for all M. Thus all residual s² entries are O(t^(2j)).
The s³ block is diagonal on H, conjugate H by (7), with both divisors of order
j, and has no stream contribution. After the unit elimination it therefore gives
a two-by-two residual minor whose matrix divided by t^(2j) is invertible at zero.
This proves both elementary-divisor assertions. For σ identically zero the
harmonic stream columns vanish identically, and the same three unit columns remain.

At m=6 this describes exactly the degree-six leading strain tails tested through
degree eight (X18 stage nine after the finite lift). A member with a persistent
low-order obstruction may still have a full Jacobian of deficient rank at that
centre. This is the reason a computation of these two high-tail orders by itself
does not classify E_all.

## Every stage at a round axis has excess nullity

For any round member of T, at its magnetic axis and for every L≥7,

    dim ker J_L(axis) ≥ 5L+15.

Set n=L−1 and m=n−2≥4. The complete second-obstruction calculation at t=0 gives two independent real degree-m initial terms with all lower terms zero and lifts through degree n. The degree-(n−1) once-prolongable initials independently give five further directions and the top symbols give n+4. The direct sum of these successive graded dimensions lower-bounds the kernel of projection of V_n to its three-jet by 2+5+n+4=n+11. The six affine Killing fields have independent three-jets, hence dim V_n≥n+17. The finite lift adds 4L−1, giving the assertion. This extends the axis-only rank drop at stage nine to all potentially regular stages. Stage growth at a fixed round axis cannot repair the two missing directions even on a regular tokamak.
