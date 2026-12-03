# Axis classification of the three highest levels of the full X18 Jacobian

**Proposition (exact homogeneous polynomial certificate over Q, internally checked).**
For a magnetic axis in class T, the kernel of J₉ with levels 1 through 6
set to zero has dimension 29 off the round-Hessian locus and 31 on it.
In particular the full axis rank is at most 671 on the entire round locus.
Off that locus the J₉ kernel with levels 1 through 4 fixed to zero has
dimension 37. Lower-level directions are outside the classification.

Normalize R₀=I₀=1 by length and field rescaling, allowing the sign of the
field to change. Definiteness gives d≠0 in either orientation. All rank
statements are invariant under the invertible scalings. Put h=a−d and
D=h²+4b².

## Homogeneous equations

Use local Cartesian coordinates x,y,z, with y tangent to the circle and x
outward. Write K=(-y,1+x,0). The physical R−1 equals x+y²/2+O(3).
For P=P′(0), c=ψ_RRR and e=ψ_RRz, the complete background jet needed here is

    ψ₂ = (a x² +2b xz+d z²)/2,
    ψ₃ = (a x+b z)y²/2 + c x³/6+e x²z/2+(a−2P−c)xz²/2+(b−e)z³/6,
    I₁ = −a−d−P.

The formula for the cubic uses the first derivatives of Grad–Shafranov.
In what follows subscripts on homogeneous background fields denote ordinary
degree. Compute B₁,B₂ from B=(K×∇ψ+I K)/|K|² and F₁,F₂ from F=B·B.
Both K₀ and B₀ equal the unit vector e_y.

Start with level n≥5, with lower levels of the variation fixed to zero.
At stages n through n+2 the C,D coefficient increments starting at
level n make zero columns. Indeed p=O(2), their smallest powers are
p^(n−1), p^(n−2), and the highest retained force or QS degree is n.
For n≥5 even the smaller power has degree 2(n−2)>n. Set these free
columns aside. One may use the fixed-profile normalized unknowns
q=δψ=δp/P′(ψ), u=δB, and v=δk with k=u_witness/P′(ψ). This is an
invertible triangular change of variations on physical jets. The
Cartesian identities to be linearized become

    v = [I′ q B + I u + ∇q×B + ∇ψ×u −2K(B·u)]/F,
    force = curl u + P′v + P″q K + I′u + I″q B,
    div u,    tangency = B·∇q + ∇ψ·u,
    QS = v·∇F + K·∇(2B·u).

Here tangency is retained one degree further than the other equations.
The normalized formula for v follows directly from the algebraic witness.
The nonzero factor P′ in the original QS equation divides out because the
background K(F) vanishes identically.

At level n write q=q_n, u=u_(n−1). The leading equations are curl u=0,
div u=0, 2∂_y u_y=0, ∂_y q=0. Thus

    u = ∇[H_n(x,z)+y H_(n−1)(x,z)],     q=q_n(x,z),

where both H are arbitrary planar harmonics of their indicated degrees.
The level-n physical symbol has dimension (n+1)+4=n+5.

For a next-level equation with lower inhomogeneities f (force), S (QS)
and T (tangency), the unknown correction U,Q satisfies

    curl U = −f,   div U = 0,   2∂_y U_y = −S,    ∂_y Q = −T.

In conjunction with div f=0, its sole compatibility is

    Σ(f,S) = Δ S + 2 ∂_y (curl f)_y = 0.                         (1)

This follows by differentiating div U twice in y and using the component
curl equations. Sufficiency can be checked by the explicit polynomial right
inverse in two_step.py. First set U_y = h₀ − ∫ S dy/2, with no integration
constant in the integral. Fix h₀ by solving

    Δ_xz h₀ = [∂_y S/2 − ∂_x f_z + ∂_z f_x]_(y=0).

At y=0 the div and middle curl equations determine a planar divergence and
curl for (U_x,U_z), solvable by two planar Poisson equations. Then integrate
the other two curls in y. Equation (1) and div f=0 propagate the divergence
and middle curl. Finally integrate ∂_y Q = −T. In these applications div f
is zero by M19's exact differential syzygy once all preceding equations are
satisfied. The first-extension routine additionally checks this identity as
a polynomial in all background parameters.

At the first transfer a pressure stream q(x,z) alone contributes
2∂_z Δ_xz q to (1), which is onto the homogeneous planar target. For
each of the four magnetic harmonic generators the code checks that (1)
is y-independent and chooses a particular q to cancel it. This accounts
for every magnetic generator. Thus the seven physical generators surviving
the first extension consist of these four corrected magnetic harmonics and
the pressure streams Re(x+iz)^n, Im(x+iz)^n, x^n. A next-level symbol alters
the next (1) by exactly the y-independent image just computed. Therefore the
complete second obstruction on the seven is ∂_y Σ following the chosen
first extension.

## Symbolic rank

The program two_step.py expands the force and QS residuals one and two
orders beyond their leading symbol. It computes each first correction as
above, verifies the component equations exactly, then extracts the monomial
coefficients of the second obstruction. All calculations take place in the
rational polynomial ring in x,y,z and all background coefficients
a,b,d,P,c,e,P″,I″. No coefficient of the background is divided out. The
output two_step.txt is the full 9-by-7 nonzero-row matrix for n=7, with
entries factored in FLINT notation. The cubic and profile parameters cancel.

The magnetic columns are ordered by real/imaginary planar harmonic, then
real/imaginary y times a planar harmonic. The last three are the pressure
columns in the order above. For n=5,6,7,8,9, columns 1,2,3,4,7 and rows
given by the monomials

    x^(n−3),   x^(n−4)y,   x^(n−4)z,   x^(n−5)yz,   x^(n−5)z²

have determinant c_n d D² with a nonzero rational integer c_n for each
of the stated n. Exact constants are in more_tails.txt. For n=7 it is
78,657,984,921,600,000. The rank is at most five because two genuine
symmetric Cauchy increments give two independent physical generators in
the kernel: choose the two free leading homogeneous Cauchy data of the
quotient GS equation with fixed K and profiles. Their leading q is an
arbitrary planar harmonic of degree n and the magnetic increment is
determined by that q. They extend to every level. At d≠0 and D≠0 the
rank is thus exactly five.

At b=0, a=d the first, second, fifth and sixth columns vanish identically
for n=7. At n=7 the remaining columns 3,4,7, in rows x⁴,x³z,x²z²,
have values

    [−120,     0, −420d]
    [   0,  −480,     0]
    [ 720,     0,     0].

The rank is exactly three for d≠0. These calculations are over
characteristic zero.

## Filtration count

At level 9 the full symbol has dimension 16. At level 8 the subspace
admitting one extension has dimension 7+2=9, including its two free
profile columns. At level 7 the space admitting two extensions has
dimension 7−5+2=4 off round, 7−3+2=6 on round. Adding these dimensions
gives 29 and 31. At levels 5 and 6 off round exactly four generators
survive two extensions. All four extend further: the two physical
Cauchy increments described above and two independent symmetric
profile increments. For completeness, arbitrary C,D jet variations have
symmetric lifts: with P′(0) fixed, recover P,I by the one-variable ODE
a_p/a=(C_p−D)/C and a(P(ψ))=P′(ψ), I(ψ)=C(P(ψ))/P′(ψ). Varying profiles
at level n induces no lower-level coefficients by p=O(2), and tangent
Cauchy data may be chosen zero below n. Consequently levels 5,...,9
account for 37 dimensions off round.

To obtain the full upper bound on round axis rank, the projection of actual
symmetric stage-9 variations to stage 6 has dimension at least 4·6+5=29
also at the pressure-critical axis. Here is the immersion argument without
a pressure-submersion assumption. Fix the normalization a(0)=P′(0).
C,D in the jet recover the two normalized profiles through the orders of
X18's Cauchy count by the ODE just displayed. The algebraic witness u
recovers K=u/a(p) through its first spatial derivative, hence all six affine
Killing coefficients. The recovered P gives ψ=P⁻¹(p) through degree six,
and hence its two-dimensional meridional Cauchy data. This is a left
inverse to the symmetric parametrization; the scalar quotient GS equation
is noncharacteristic for every such K, including near the chosen axis.
Therefore 31 highest-level directions and 29 independent projected
directions give nullity at least 60 and rank at most 671. This proves the
universal axis drop, without concluding that any round member is exceptional
at its off-axis centres.

## Reproduce

    swarm/sw run X79 swarm/X79/round/two_step.py
    swarm/sw run X79 swarm/X79/round/more_tails.py
    swarm/sw run X79 swarm/X79/round/tail_probe.py

The last command is a supplementary modular check against X18's Cartesian
Jacobian. It gives exactly these filtration dimensions for the four seeds
in tail_probe.txt.
