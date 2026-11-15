# Independent audit of X23's finite vacuum criterion

Auditor: X23 vacuum-profiles subagent. Scope: `finite_criterion.md` as read
after the separable invariant-sector proof. Evidence: independent hand
derivation and finite-dimensional linear algebra; no numerical tests.

**Conclusion: the stated results and scope are correct.** In particular
the finite criterion is a condition on differential expressions as
FUNCTIONS on a neighborhood, not a universal fixed-order test at one
possibly singular point. The connection construction and the bounds at
umbilic centers do not identify meromorphic modes with analytic modes
across a zero of the pivot denominators.

## 1. Scalar reconstruction and regular sequence

For curl-free, divergence-free B, direct component differentiation gives

    grad(B.v)=[v,B]+2 S_v B,
    Delta(B.v)=2 div(S_v B)-B.grad(div v).

Applying the bracket identity successively to chi and F gives exactly
v(F)=2B(h) and v(G)=grad F.grad h+2B(B(h)). Conversely the proposed V_h
makes r=[V_h,B]-grad h annihilate chi and F identically; since W!=0,
r=r(G) E_G. Thus P=D=0 is an equivalence, not merely a necessary system.
The leading term of V_h is 2 E_G B^2(h), so the leading term of P is
-2B^3(h), with symbol -2t^3 as claimed.

Each commutator with Delta raises order by one. At t=0, three principal
Poisson brackets differentiate each of the three t factors once and
give -2*2^3*3!*(Hess chi(xi,xi))^3=-96*(...)^3. Lower-order terms of P
cannot contribute to the final order-six symbol.

Over the complexified cotangent space, p=0 and t=0 have the two null
directions in the real transverse plane. Their Hessian evaluations are
H11-H22 +/- 2i H12. Both are nonzero if and only if the real transverse
tracefree tensor is nonzero. Thus the three homogeneous symbols have no
nonzero common zero. They form a regular sequence in the polynomial ring
of three variables, with degrees 2,3,6. The Hilbert polynomial factors
and its coefficients sum to 36 and end in degree eight, as written.
The target's t-adic argument is also valid: the quotient by p,t^3 has
associated graded layers C[u,v]/(uv), and a*u^6+b*v^6 with ab!=0 is a
non-zero-divisor on each layer.

## 2. The 36-coordinate connection is equivalent to the original PDE

For each order <=8, selecting pivot equations with the specified
independent top symbols and solving recursively determines the pivot
derivatives in terms of the 36 selected free derivatives. The resulting
E need not parameterize all compatible eight-jets; the proof does not
assume that it does. The nonpivot equations can impose algebraic
constraints. This is why the later inclusion of derivative-shift
constraints and the ORIGINAL P,D rows matters.

At degree nine the symbol quotient is zero, so a finite pivot set solves
all ninth derivatives in terms of the eight-jet. Differentiating each
free coordinate therefore gives the stated matrices A_i. If Z satisfies
the connection and Q_0, the relations

    (partial_i E+E A_i-H_i)Z=0

make Y=EZ a genuine derivative jet of its zero-order scalar entry. The
P,D constraints then recover the original system. Thus omitted unused
rows of the auxiliary commutator system do not create spurious solutions.

All pivot denominators remain units on the chosen nonumbilic
neighborhood. For a formal solution, the radial equation

    x^i partial_i Z=x^i A_i(x)Z

has a unique analytic solution for any prescribed initial value, and
its homogeneous recurrence is the same recurrence satisfied by the
formal series. Hence any formal solution of the FULL connection
converges. This does not claim that every initial value obeys Q_0.

## 3. Why closure occurs at row step 30

The target's curvature sign is correct for partial_i Z=A_i Z:

    R_ij=partial_i A_j-partial_j A_i+A_j A_i-A_i A_j.

Constraint differentiation uses D_i M=partial_i M+M A_i. Over the field
of meromorphic germs, equality of row spans at two consecutive stages
makes the earlier span stable under all D_i; differentiating arbitrary
meromorphic row coefficients adds only terms in that same span.
Consequently a single equality stops all subsequent growth.

The six Killing solutions have pointwise independent Z-values. A
constant linear combination with zero value at one point solves the
analytic radial ODE with zero initial value, hence vanishes as a germ;
the scalar reconstruction then makes the Killing field zero. Therefore
every row rank is <=36-6=30. If no equality occurred by stage 30, the
strict rank increases would exceed that bound at the next step. This
proves stabilization of R_30, including the case r_0=0.

On its regular rank locus, the annihilator bundle is preserved by the
connection and its curvature vanishes. Ordinary flat-connection
integrability gives exactly 36-r local sections, not only an upper bound.

## 4. Rank-singular points with analytic A_i

The extension argument is valid provided the A_i remain analytic on the
convex ball, as the target assumes. A parallel section near a rank-regular
point a extends as the solution of the analytic linear ODE on each
straight segment from a. Dependence on the endpoint is analytic. Its
connection and Q_0 residuals vanish near a and hence everywhere on the
connected ball by the analytic identity theorem. Independence persists
by linear-ODE uniqueness. This proves dimension constancy across a rank
drop of M_30 without claiming dimension constancy across singularities
of the coefficients A_i themselves.

Thus all 30-minors vanishing IDENTICALLY is equivalent to exceptionality
on the stated neighborhood. Vanishing only at one center is insufficient.
The scalar connection example in the target correctly demonstrates why
finite type alone supplies no uniform bound on pointwise compatibility
order. It is explicitly not asserted to be realized by a vacuum field.

The derivative-order count is conservative and consistent: P,D use B
through order 3; the three commutators use through order 9; the pivot
systems at jet orders 8 and 9 use through B-orders 11 and 12; curvature
uses order 13; thirty row differentiations use order 43, or chi-order 44.

## 5. Umbilic density and the formal dimension bound

If T vanishes on an open set, the regular chi-level surfaces are
umbilic. Euclidean Codazzi makes their principal curvature kappa constant
along each connected level, hence kappa=kappa(chi). With b=|B|,

    n(b)=-2kappa b,
    G=2b^2 n(b)=-4kappa(chi)F^(3/2).

This forces dF wedge dG wedge dchi=0, contradicting W!=0. No analyticity
is needed to rule out an open zero set of T. Analyticity is used to
restrict independent analytic germs to a nearby T!=0 point without
losing independence, giving dimension <=36 even at a T=0 center.

For formal germs at a T=0 analytic center, nonzero pivot minors can be
inverted in the fraction field of the formal power-series ring. They
need not be units in the ring itself. The 36-coordinate connection over
that field yields an injective map from the formal solution space into
its horizontal vector solutions. The constant field under all three
partial derivatives is R, for example by embedding into an iterated
Laurent-series field. A minimal field-linear dependence among more than
36 constant-linearly independent horizontal vectors differentiates to
a shorter dependence, forcing all normalized coefficients to be
constants and giving a contradiction. Hence the claimed formal
dimension bound holds.

This field argument proves neither convergence nor bounded jet
determination at an umbilic center; the target expressly retains those
claims only at T!=0. The finite-dimensional Lie_K decomposition remains
valid, includes Jordan blocks, and imposes no integer angular-frequency
condition on local germs. The stated pressure limitation is necessary:
the extra terms (curl B).(curl v)+v.Delta B in Delta(B.v) are correct and
prevent importing the harmonic-scalar construction without further work.

No gap or needed correction was found in the audited proof.
