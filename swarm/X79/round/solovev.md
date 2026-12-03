# Every four-parameter positive Solov'ev tokamak has a regular stage-nine centre

**Proposition (exact characteristic-zero polynomial certificates and written proof,
internally checked).** For every a,c,R₀ > 0 and every real I ≠ 0, the analytic
equilibrium

    ψ = a(R²−R₀²)² + c R²z²,    I(ψ)=I,    P′=−(8a+2c)

is regular in X18's full stage-nine sense. If c≠4a, the stage-nine Jacobian
at the magnetic-axis point has rank 673. In the round case c=4a, a specified
moving midplane centre has rank 673. Thus every member has a guarded
regular centre arbitrarily close to its magnetic axis. The known X25/X26
nearby analytic axisymmetry and strain-germ conclusions apply to every
shape, major radius and field strength in this family.

We use the finite lifting identity in ../axis/reduction.md. Stage nine
requires dimension 23 for the space of degree-eight strain jets. The
cylindrical V pencil ../solovev/pencil.py has 495 columns and 480 rows;
the equivalent target rank is 472. This pencil is made directly from the
four strain and divergence equations in X25's cylindrical formulation.
The known upper bound 472 follows by continuity from the guarded points.
The following polynomial calculations provide lower bounds.

Field magnitude and Euclidean similarities preserve the strain test.
Reflection in a meridional plane changes only the toroidal sign for an
axisymmetric vector field, so it suffices to use |I|. When all lengths
are divided by R₀ and the flux slopes divided by |I|, the normalized
coefficients are aR₀³/|I| and cR₀³/|I|. Write a,c again for these two
independent positive numbers. In this chart R₀=I=1.

## Nonround centres on the magnetic axis

At unit major radius, the data substituted into the pencil are

    ψ_R = 4a R(R²−1)+2c R z²,    ψ_z = 2c R²z,    centre (1,0).

All operations first take place in Q[a,c], allowing the factors a,c,c−4a
to be inverted in rank arguments. The sparse reduction in solovev_plane.py
uses a pivot only if it is a nonzero rational multiple of a product of
these factors. Row normalizations use the same rule. The elimination
first records a pivot, then multiplies each affected row by the pivot
if needed to clear a denominator before eliminating its pivot column.
These operations preserve rank at every parameter on the indicated open
set. They provide 465 pivots, leaving 15 nonzero rows and 9 nonzero
columns with required rank seven.

The bipartite nonzero pattern has two components. The 7-by-5 block needs
rank four and the 8-by-4 block rank three. These are the ranks at the
sampling point used to choose their target integers. The subsequent
symbolic computation proves these lower bounds at every point without
using the sample as evidence for any other parameter.

The code enumerates *all* minors of the two indicated sizes in their
respective blocks by fraction-free determinants. It discards zero minors,
then divides by monomials and c−4a powers and normalizes the leading
rational coefficients. There are 34 and 56 distinct resulting
polynomials. Put x=c/a and k=a². In each minor every surviving monomial
a^i c^j has the same i+j parity, checked coefficient by coefficient. Thus
after the substitution c=ax, division by the common power of the unit a
leaves a polynomial f(k,x) over Q.

For a common zero of those polynomials, every pairwise resultant in k
must vanish at x; this implication includes specializations where the
degrees in k fall. The script solovev_resultant.py takes exact resultants
of successive pairs, omits zero resultants, removes only powers of x and
x−4, and updates their gcd in Q[x]. The first block reaches a gcd of
degree ten, factoring as x+4 and an irreducible degree-nine polynomial.
The second reaches the factor x+4 alone. For every remaining irreducible
factor h, the script then computes the gcd of *all* its block's minors in
(Q[x]/h)[k]. This gcd is a nonzero constant on every fibre. Hence there
is no common zero, over the complex numbers, with ac(c−4a)≠0. The sum
465+4+3 provides the claimed rank lower bound.

## Round shapes and all toroidal strengths

In physical units define ρ>R₀ by

    4aρ(ρ²−R₀²) = |I|.

The left side increases strictly from zero to infinity on this interval.
Use length unit ρ, flux slopes divided by |I|, and centre (R,z)=(1,0)
in the new units. With A=ρ²/(ρ²−R₀²)>1 and c=4a the normalized slopes
are

    q = R[1 + A(R²−1)+2Az²],   r = 2A R²z,   toroidal strength = 1.

In particular q=1 and r=0 at the chosen centre for every A, which makes
the leading symbol constant across this family.

The univariate elimination ../solovev/reduce.py applied by solovev_moving.py
obtains 472 generic pivots over Q[A]. All nonconstant row normalizations
and pivots are recorded by factoring into irreducibles. Each such factor
is tested by repeating the rank determination over its exact algebraic
number field. The only rank drops in this chart occur at A=0 and A=−1/2,
both outside the physical interval. The individual factor checks are in
solovev_moving.txt. Thus the moving centre attains rank 472 for every A>1.

## From the certificates to a guarded centre

The physical equilibrium exists analytically on R>0. A nonvanishing rank
minor at any of the computed centres cannot vanish identically on any
open part of this connected meridional domain. The X26 axis formula
provides the guards on a nonempty open patch arbitrarily close to every
elliptic axis, and a nonzero minor is nonzero somewhere in each such open
patch. The target and X18's upper rank bound then agree. This use of
analytic continuation also handles a moving midplane centre lying outside
a chosen small flux tube.

## Reproduce and scope

    swarm/sw run X79 swarm/X79/round/solovev_resultant.py
    swarm/sw run X79 swarm/X79/round/solovev_moving.py

The first uses helpers solovev_plane.py and solovev_blocks.py. The exact logs
are solovev_resultant.txt and solovev_moving.txt. An initially attempted
fixed off-axis univariate chart was stopped while reducing the polynomial
matrix. Direct Gröbner computations on large products of minors were
stopped or timed out; decomposing the matrix and extracting univariate
resultants avoids that computation. No inference uses those unfinished runs.

This is a four-parameter family with constant I and linear pressure.
The two independent effective parameters after similarities are both covered.
General analytic Cauchy data and variable profiles are not described by
these explicit polynomial equilibria.
