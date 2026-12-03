# One stage suffices for the exceptional-everywhere test on T

Evidence level: written characteristic-zero proof, internally checked, awaiting referee.
This argument uses the two-step calculation in two_step.md and the finite lifting formula.
It gives a stage bound at an ordinary centre of a given analytic equilibrium. It does
not bound how many spatial Taylor coefficients at a particular magnetic-axis point test
whether a determinant vanishes identically.

**Claim.** For every member of T, E_all equals E_15 in the following sense: it has an
X18-regular centre of some stage if and only if it has a stage-15 regular centre.
In the latter case such centres occur on a dense open subset of a sufficiently small
axis neighbourhood, including in every sufficiently small neighbourhood of the axis.
The assertion at an ordinary centre uses the dimension of the strain germ space there.

## A rank-fourteen bundle of possible lower jets

Use the open conditions of two_step.md and the guards (H). For n≥5 put W_n equal
to the image of V_n in the space of ordinary 3-jets at the variable centre.
For the finitely many levels n≤15 shrink to an open set where all required matrix
ranks (full equations, restrictions to higher columns, projected ranks) are locally
constant. Such sets form an open dense subset: real-analytic matrices have maximal
rank on an open dense subset of each connected chart. Kernels and images are analytic
subbundles there. They are nested, W_(n+1) contained in W_n, and contain the six
independent Killing jets at each centre.

On this open set dim W_6≤14. Filter the lower jets by their order of first nonzero term.
There are at most three values at degree zero and five at degree one (trace and the
three independent strain contractions on a 3×3 derivative matrix). A zero-lower
degree-m term extendible by two degrees is among the five choices of (5) in
two_step.md for m≥2. At m=2, the row (9) is nonzero even on the subspace H=0,
as the harmonic choice U=ℓζ² has nonzero constant image. This gives at most four.
At m=3, row (7) has real rank one on harmonic H, since κ and ℓ^T Mℓ are nonzero.
On the subspace H=0 the two conjugate choices U=ℓζ³ and its conjugate have
linearly independent images in degree one by (10). This leaves at most two
choices. Thus the dimensions of successive quotients for W_6 are bounded by
3,5,4,2, with sum 14.

## A plateau at ordinary centres is permanent

Use derivative coordinates Y=j³v. The formulas from the order-six system give analytic
matrices A_i with the property that for each 6-jet satisfying V_6, its 3-jet has
prescribed first derivative ∂_i Y=A_i Y at the centre. Here and below a jet can
be represented by its Taylor polynomial when taking derivatives at that point.
For derivatives of order ≤2 inside Y, take the entries of A_i to be the tautological
higher-derivative coordinates, valid on the whole 3-jet space. For the order-three
entries use the reconstruction in two_step.md.

Suppose n≥7 and W_n=W_(n−1) with ranks constant in a neighbourhood O. Denote this
common analytic subbundle by W. To prove it invariant, take local analytic rows
l(x) annihilating W_(n−1). The row l(x) applied to the 3-jet projection annihilates
the full kernel V_(n−1)(x). With constant ranks it is an analytic row combination
of the order-(n−1) strain-system matrix (select a nonzero maximal minor). Given
Y0 in W_n at x0, choose a representing n-jet and any polynomial v with this jet.
The order-(n−1) equation rows evaluated on the moving jet of v vanish with their
first spatial derivatives at x0, by the order-n equations for v and the Leibniz
rule. Therefore ∂_i(l Y)=0 at x0 with Y=j³v and ∂_iY=A_iY. Since Y0 was arbitrary
in W, this is precisely invariance of W under the connection ∂_i−A_i.

The curvature annihilates W_n for n≥7. Each relation ∂_iY−A_iY applied to a
moving 6-jet is an analytic row combination of the order-six strain matrix, by
the same constant-rank argument. A representing n-jet for n≥7 makes those
relations and their first derivatives vanish at x0. Commuting the scalar
derivatives of the polynomial v therefore yields
(∂_i A_j−∂_j A_i+A_j A_i−A_i A_j)Y0=0.

The restricted analytic connection on W is flat. Locally each vector at x0 in W
extends to a parallel analytic section. For instance solve the three analytic
linear ODEs successively along coordinate segments; curvature zero and uniqueness
propagate the previously solved derivative equations on each successive strip.
The tautological lower entries of A_i ensure every such section is the holonomic
3-jet of its value components v. Since the sections take values in W⊂W_6,
they satisfy the original first-order strain and divergence equations. Conversely
all analytic strain germs take their 3-jet values in W. Thus the first plateau
at n≥7 already equals the actual germ space in 3-jet coordinates.

## Counting the steps

Starting with dimension at most 14 at n=6, each strict step to n=7,…,14 decreases
dimension by at least one. If no plateau occurs, W_14 has dimension six, hence equals
the Killing subbundle and represents actual solutions. If a plateau occurs, the
preceding paragraph gives all actual solutions, and prolonging their jets shows
that their image equals every subsequent W_n. In either case W_14 consists exactly
of the 3-jets of actual strain germs. Two_step.md then gives

    dim ker J_15 = 5·15 + 13 + (dim W_14 − 6).

If any centre has a regular stage, X25 Theorem P excludes non-Killing germs at all
the ordinary centres in this computation. All such centres therefore satisfy the
stage-15 rank condition. If stage 15 is regular somewhere, it is itself a regular
stage. If no stage-15 centre exists, at every ordinary centre dim W_14>6 and the
flat-bundle construction produces an actual non-Killing analytic germ. The ordinary
centres exist near every elliptic axis by round/shear_free.md and two_step.md.
No algebraic genericity in the choice of equilibrium is assumed.
