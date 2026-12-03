# Finite initial data for every tokamak with an axis-extended strain mode

Evidence level: written characteristic-zero proof, internally checked, awaiting referee.
The argument applies to a real analytic equilibrium with a non-Killing analytic or formal
strain germ at its magnetic axis. It includes nonperiodic angular modes, tilted Hessians
and first Jordan extensions. The separate continuation claim modes/continuation.md
addresses when an off-axis germ yields the hypothesis here.

**Claim.** All such tokamak data are determined by finitely many scalar parameters,
uniformly over T. Explicitly, after normalizing the length so that R₀=1, they lie
in finitely many rational recursion charts using Cauchy and normalized profile data
through flux Taylor degree seven as specified below, and finitely many low modal
coefficients. All higher Cauchy and profile coefficients are determined or the
recursion is inconsistent. This is a necessary parametrization; most parameter
choices need not give a solution or a convergent equilibrium.

## Choose an angular mode

Let W(x,y)=∫₀^ψ dξ/I(ξ), x=R−1, y=z, scaling W by the same length as the spatial
coordinates during normalization. Put q=W_x, r=W_y. The field direction in the
cylindrical frame is (r,1,−q). Write W₂=(a x²+2bxy+d y²)/2 with d≠0 and W₂
definite; its sign can be either sign. These Hessian entries are those of the
normalized flux. Take the finite-dimensional angular orbit reduction proved in
modes/axis_spectrum.md. Alternatively at a non-round axis use type/two_step.md.
In the complexified strain space modulo Killing choose an eigenvector for ∂φ
with eigenvalue λ. The action of ∂φ on the affine Killing fields is semisimple
with eigenvalues 0,±i (axial rotation/translation and their horizontal companions).
By subtracting a Killing field we obtain a non-Killing representative satisfying

    (∂φ−λ)v=k,  where k=0 or k is a Killing eigenfield of eigenvalue λ.

All angular derivatives here refer to cylindrical components, hence equal Lie
derivatives along the rotation generator. Thus v is an exponential times a
meridional field plus φ times a known Killing coefficient. For λ=0 take a real
representative if desired. The meridional two-by-two strain of k vanishes
identically, so the meridional strain of v has pure exponential dependence.

At the axis the meridional strain of this representative is nonzero. Indeed if
it vanished, (sym Dv)B=0 would make the full strain S zero along an axis arc.
Differentiating SB=0 gives (D_w S) B=0 there in every direction w, and
D_B S=0 since S vanishes on the arc. In Cartesian coordinates the identity
∂_i∂_j v_k=∂_i S_jk+∂_j S_ik−∂_k S_ij implies D_B(Dv)=0. Thus Dv is one
constant skew matrix along the arc and v agrees there, to first order, with a
single affine Killing field. An axis strain germ with zero meridional one-jet
along the arc vanishes by the homogeneous argument of modes/axis_spectrum.md,
Section 4 (in the lowest remaining meridional degree l≥2 the final twist
coefficient is l(l−1)d h, with d≠0). This contradicts the choice of v.

Write its meridional components at φ=0 as A,Z and its toroidal component as Bv.
The axis values

    u=A_x,    w=(A_y+Z_x)/2,    Z_y=−u

are the entries of the trace-free meridional strain. The pair (u,w)≠(0,0)
may be complex. Define D_s=u(∂xx−∂yy)+2w∂xy. Use ordinary power coefficients.

## Flux recurrence with one fresh profile

Write S(W)=I'(ψ)+P'(ψ)/I(ψ) and V(W)=P'(ψ)/I(ψ), with primes here denoting
original flux derivatives. The scaled profiles after length normalization have
the same form, absorbing constant units. The normalized GS equation reads

    ΔW = q/R − S(W)(1+q²+r²) − V(W)(R²−1−q²−r²).                   (1)

At homogeneous degree m−2 in (1) the only new profile coefficient is S_k
for even m=2k+2 or V_k for odd m=2k+3. Its contribution to ΔW_m is
respectively −W₂^k or −2x W₂^k. The remaining freedom in W_m is an arbitrary
real homogeneous harmonic of degree m, equivalently its radial Cauchy value and
normal derivative. This follows by solving the Poisson equation in y from
those two data. Knowledge of all normalized profiles and W recovers I and P:
d(log|I|)/dW = S−V, dψ/dW=I, and dP/dW=I² V; the axis constants fix the
integrations. Units from the length normalization can be restored at the end.

## Angular eigenvalues λ≠0

Let L denote differentiation in angle in the mode, so L²A=λ²A plus a known
Killing term. Set

    T=q(A_y+Z_x)−2r A_x,     U=−r(A_y+Z_x)+2q Z_y,
    N=r²A_x−qr(A_y+Z_x)+q²Z_y.

The four strain equations give A+L Bv=R N, A_x+Z_y=−N,
(Bv)_x−Bv/R+L A/R=T and (Bv)_y+L Z/R=U. In particular L T=λT and L U=λU,
also for Jordan representatives since the meridional strain of k is zero.
Differentiate the first equation and substitute the last two. The resulting
necessary equations and the compatibility of the two derivatives of A are

    A_x=(1+L²)A/R−λT+R N_x,      A_y=L² Z/R−λU+R N_y,
    Z_y=−A_x−N,
    0=(1+L²)A_y/R−L² Z_x/R+L² Z/R²−λ(T_y−U_x)−N_y.                (2)

At a step m≥8 suppose W through m−1, all previous profiles and the modal
terms through m−2 are known. The first three equations give A_(m−1), Z_(m−1)
except for h x^(m−1) in Z, or they are inconsistent. The point is that q,r
vanish on the axis: T_(m−2), U_(m−2) and N_(m−1) use only lower modal terms.
The known Killing terms in L² do not introduce further unknowns.

Now take degree m−2 in the last equation of (2). The only appearance of the
new flux W_m is −2λ D_s W_m. Indeed it enters by differentiating the fresh
q,r in T_y−U_x, evaluated against the meridional axis strain. The coefficient
of h in that equation is

    −λ(m−1)[(λ+m b)x^(m−2)+(m−2)d x^(m−3)y].                     (3)

This follows by inserting the increment Z=h x^(m−1) into T_y−U_x and
the term −L²Z_x/R. The y-independent increment has zero Z_y and never
enters a lower-degree N term. Thus the equation for all fresh data is linear.

## Eigenvalue zero and its Jordan representatives

Write k=α∂φ+β∂z. At φ=0 introduce A*=A+αR, Z*=Z−αz. The toroidal equation
and divergence become

    A* = R[r²(A*_x−α)−qr(A*_y+Z*_x)+q²(Z*_y+α)],
    Z*_y=−A*_x−A*/R.

The twist derivatives of Bv/R are T/R and U/R−β/R² with T,U using the
physical derivatives of A,Z. Their mixed derivative equality gives

    ∂y(T/R) − ∂x(U/R−β/R²)=0.                                    (4)

The normalized A* starts in degree two; the zeroth value of Z* may be
removed by an axial translation. At step m, the two displayed equations
determine A*_(m−1), Z*_(m−1) except for h x^(m−1), since the coefficients
of the derivative terms in the first are quadratic in q,r. Again degree
m−2 of (4) is linear in W_m and h. Their contributions are 2D_s W_m
and (m−1)[m b x^(m−2)+(m−2)d x^(m−3)y]h. The known β/R² term
does not affect these columns. In the strict invariant case X26 gives the
additional reflection symmetry, and axis/inverse.md gives a smaller
eight-parameter description.

## Injectivity of every high-degree update

In both cases the compatibility is of the form

    γ D_s W_m + h P_(m−2) + known = 0,       γ≠0,

where P is the indicated real or complex polynomial of y-degree one with
a nonzero x^(m−3)y coefficient. Apply Δ to remove the two harmonic Cauchy
columns. The h-column ΔP still has y-degree one, with nonzero x^(m−5)y
coefficient. The fresh profile column is a nonzero scalar times

    D_s (W₂^k)        or       D_s (x W₂^k).

Here k≥3, and in each case the expression is divisible by W₂^(k−2), so if
nonzero it has y-degree at least two. It is nonzero even when u,w are complex
and u²+w²=0. To see this, factor the constant-coefficient binary quadratic
differential operator D_s over C. For distinct derivative factors the
homogeneous kernel in degree l is spanned by the l-th powers of their two
distinct characteristic linear forms (change coordinates to ∂₁∂₂).
A nontrivial sum with both coefficients nonzero has no repeated linear factor.
For a repeated derivative factor the kernel consists of multiples of a fixed
linear form to power l−1 (times another linear form). But the definite
binary W₂ has two distinct complex linear factors and both occur at least
three times in W₂^k and x W₂^k. Neither can lie in the stated kernels.

The two columns after Δ are therefore independent, determining h and the
fresh profile, or showing that the compatibility is impossible. The remaining
unknown in W_m is real harmonic. D_s is injective on real harmonic polynomials
of degree m≥3 as long as (u,w)≠(0,0): writing a real harmonic as
c(x+i y)^m+conjugate(c)(x−i y)^m gives two distinct powers of degree m−2
with factors proportional to u+i w and u−i w. At least one factor is
nonzero and forces c=0. This includes the isotropic complex strain cases.
It proves uniqueness of the two new real Cauchy data. Thus induction fixes
all profile and Cauchy coefficients from m=8 onwards.

One possible redundant list of finite parameters is the axis radius and I0,
the two meridional Cauchy polynomials for W through degree seven (normal
data through six), the first three coefficients each of S and V; the real
and imaginary parts of λ, of its affine Killing source and of the meridional
modal coefficients through degree six. A finite number of real/imaginary
linear row choices suffice at each step. More explicitly, for the fresh data use
the real linear system (realify both sides); full column rank as proved above
gives the unique values as (MᵀM)⁻¹Mᵀ times the known right side. This is
rational in previous coefficients on the rank guard. The Eulerian length
normalization is fixed and the dimension of this parameter list is independent
of how far the jets are prolonged. At every truncation degree, the set of
admissible data thus lies in a finite union of rational images of fixed
parameter dimension. In particular its Zariski closure has unbounded
codimension as the order of free Cauchy and profile data tends to infinity.
If one uses only the real analytic and formal arguments on a non-round axis
from type/two_step.md, this conclusion already applies to every exceptional
non-round tokamak without any complex continuation claim.

## Fixed profiles and any prescribed finite Cauchy jet

Assume the continuation statement for all of T (or restrict to a non-round
axis). Fix both analytic profiles P,I and fix arbitrary finitely many radial
and normal Cauchy coefficients consistent with T. Within the resulting class,
stage-15 regular members are dense: this also holds in fixed-disk analytic
norms allowing arbitrarily small polynomial perturbations of the Cauchy data.

Indeed the parameter list above has a finite real dimension D independent of
truncation. For every truncation degree, recovering original radial/normal
flux data from normalized data uses only finite compositions, the ordinary
profile ODEs, and divisions by the nonzero constants. These coefficient maps
are rational in the finite input scalars. Choose the truncation high enough
that the number of still-free original Cauchy coefficients alone is greater
than D. Project the finite list of rational images onto just these free
coordinates. Its Zariski closure is proper in that coordinate space, by
the transcendence-degree bound for rational images; the same dimension bound
holds after taking the finite union of angular cases. Changing just these
Cauchy coefficients, by arbitrarily small real polynomial perturbations
away from that closure, excludes every exceptional member. The lower data,
axis Hessian and both prescribed profiles can be retained exactly. There
is also openness in any local topology in which the centre's finite jet
varies continuously, by nonvanishing of a regular minor there.
