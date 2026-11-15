# Exact invariant vacuum algebra: low data and first transfer

This file concerns the vacuum witness equations

    Delta chi=0, div u=0, [u,grad chi]=0, u.grad chi=1,

with the M16 level convention.  The involution is
I(x,y,z)=(x,-y,-z), chi is odd, and u is anti-invariant.  All statements
below are algebraic at one point, not existence statements for fields.

## 1. Normal form of the two-jet (proved over R)

Suppose B(0) is nonzero.  Rotation about the fixed x-axis and the two
allowed scalings give B0=e_z, u0=(0,a,1).  Write H=Hess chi(0) and
U_ij=partial_j u_i(0).  The complete stage-two equations are equivalent to

    H = [[0,h,k], [h,0,0], [k,0,0]],
    U = [[0,r,ah+k], [t,0,0], [-ah-k,0,0]].                 (1)

Indeed parity permits only H12 and H13 in H.  It permits only U12,U13,
U21,U31 in U.  The constant bracket equation is U e_z=H u0, and the
linear dot equation is U^T e_z=-H u0.  These give the two entries displayed
in the third column/row.  Divergence vanishes automatically.  Conversely
these identities verify every stage-two equation.  Thus h,k,r,t are
independent second-level parameters at fixed a.

Put s=(r+t)/2.  Then

    S_u(0) = [[0,s,0], [s,0,0], [0,0,0]],
    grad F(0)=2k e_x,                  F=|grad chi|^2.

At any stage-three solution, parity and u(G)=0 give

    grad G(0)=(0,g,-ag),
    g=4hk+2 partial_y partial_z^2 chi(0),
    grad F cross grad G=2kg (0,a,1),    W=2kg.               (2)

Here u(G)=0 is available through the constant term at stage three:
the curl-free identity u(F)=B(u.B-1)+B.[u,B] gives u(F) through degree
one, and [u,B]=0 gives u(B(F))=B(u(F)) through degree zero.
Thus rank two is precisely k*g!=0.  The point has G(0)=0 by parity.
The factor a is not implied by rank two at this point; a!=0 is a separate
regular-flux/transversality condition.  Also the trace-free Hessian on
B0-perp is [[0,h],[h,0]], so its umbilic locus is exactly h=0.

## 2. Invariant symbol and first transfer (proved)

Assume a!=0.  For n>=2 the invariant level-n symbol kernel is the direct
sum of the following three spaces.  Set D=a partial_y+partial_z.

* Stream: chi_n=0 and u_(n-1)=(psi_y,-psi_x,0), where psi(x,y) is
  homogeneous of degree n and even in y.
* A: chi_n=f(x,y), where f is a two-dimensional harmonic polynomial of
  degree n, odd in y; u_(n-1)=(az f_xy,az f_yy,-a f_y).
* B: chi_n=g_n(x,y-az), harmonic in three dimensions and odd under I;
  u_(n-1)=0.

Direct substitution verifies the symbol equations

    Delta chi_n=0, div u_(n-1)=0,
    D grad chi_n=partial_z u_(n-1), D chi_n+u_(n-1),z=0.

The dimensions are floor(n/2)+1, 1, 1.  They are independent: A and B
could overlap only if f_y=0, impossible for a nonzero odd harmonic f;
then the stream part must vanish.  Completeness also follows by taking
the invariant part of M18 Lemma 2's full symbol decomposition, after
rotating the transverse coordinates.  Hence

    dim K_n^inv = floor(n/2)+3.                              (3)

For n>=4 let T_(n+1) be transfer from K_n to the genuine next-level
conditions.  Its target has degree m=n-3 and is odd under I.  The
stream formula of M18 gives

    T(stream)=2k partial_y(Delta_xy psi).                    (4)

If k!=0, this is onto all degree-m polynomials in x,y odd in y.
The Laplacian from even degree-n polynomials onto even degree-(n-2)
polynomials is onto: solve the monomial recurrence starting at the
largest y degree, or restrict the usual Laplacian surjection by averaging
under y -> -y.  Differentiation in y from even to odd polynomials is
onto by integration in y.  The image dimension is floor((n-2)/2).
The A-part image lies in this same space.  One way to see this is M18's
transfer formula: all z-dependent terms are z times two-dimensional
harmonic derivatives of f, which the three-dimensional Laplacian kills;
parity then makes the remaining polynomial odd in y.

For the B-part set c=sqrt(1+a^2), v=y-az, and take the real generator

    g_n=Im((c x+i v)^n).

The transfer formula is

    T(g_n)=4 S_u(0):Hess(partial_z g_n)
          =8 a c s n(n-1)(n-2) Im((c x+i v)^(n-3)).         (5)

For a*s!=0 and n>=4 this polynomial is not independent of z: its
z derivative is a nonzero real multiple of
Re((c x+i v)^(n-4)).  Thus it adds one independent image dimension.
Combining (3)--(5), whenever a*k*s!=0,

    rank T_(n+1)^inv=floor(n/2),
    dim ker T_(n+1)^inv=3,                    n>=4.          (6)

For fixed a!=0 the upper bound rank<=floor(n/2) also holds when k or s
vanishes.  The matrix depends polynomially on h,k,r,t and has that rank
on a dense real open set, so every larger minor vanishes identically.
This last assertion does not make a claim at a=0; there a different
symbol decomposition must be used.

## 3. Consequence for stage-eleven affine tails (proved)

At an invariant stage-eleven solution whose first jet has a!=0,
the kernel of the linear equations in levels ten and eleven has
dimension at least eleven: the invariant level-eleven symbol contributes
eight by (3), and the level-ten symbol directions in the kernel of its
first transfer contribute at least three by (6).  The complete
compatibility theorem (M18 Lemma 1 / X12's all-order extension proof)
supplies their level-eleven responses.  Equivariance permits averaging
each response to be invariant.  Therefore the affine block on any larger
set of top levels has nullity at least eleven whenever its background
satisfies the lower equations needed for these tails.  In particular it
holds over an actual invariant solution's low jet; the statement is a
structural upper rank bound, not a sampled numerical rank.

Care is needed when applying this to an arbitrary low six-jet: one must
verify that the background residuals are low enough for the symbol
syzygies to remain automatic.  Starting at level ten, the level-eleven
coupling depends only on the second jet, which already solves stage two,
so the same explicit two-level tail construction applies.

## 4. Exporter and its scope

`inv_model.py` assembles exact bilinear equations using X12's rational
harmonic completion and X13's constant-pivot elimination.  It restricts
columns/rows by the displayed parity and initializes (1).  It can retain
h,k,r,t as indeterminates (`--free2`) at a fixed rational a, or fix all
five parameters.  Every top-level symbol solve is exact rational linear
algebra.  Every subsequent substitution has a nonzero constant pivot;
no equation with a variable pivot is silently divided.  Hence no
component of the selected slice is removed.  `--rankchart` replaces a
third-jet coordinate by W if its coefficient is a nonzero constant;
it is intended for fixed k!=0, and is not a saturation W!=0 by itself.

This is a complete equation exporter for the selected slice, not a
description of all components or a stage-eleven decision.  In particular
fixing a rational a does not cover all real a, and fixing h,k,r,t is a
much narrower slice.  Any elimination conclusion must state that slice.

`--localize-rank` adds an inverse variable with W*iv_W=1 and uses exact
Laurent monomial substitutions.  It preserves every component on W!=0,
but deliberately omits the rank-one stratum.  The inverse relation is
included in the exported polynomial system.  The independent check
`inv_model_check.py` verifies the unlocalized assembly and all eliminated
stage-six equations at two primes, 32003 and 32009, including comparison
to M16's separate convolution implementation; its logs are
`runs/inv_model_audit.txt` and `.json`.

## 5. All-order parity count for the genuine equations (proved)

For an invariant jet, F is even and u(F) is odd under I; the Laplacian
preserves this parity.  The complete extension theorem is equivariant:
if the genuine conditions vanish, a full-space top-level response exists,
and averaging it with its transformed image gives an invariant response.
Consequently the invariant genuine level-L target is exactly the odd
homogeneous polynomials of degree d=L-4.  There is no extra cokernel from
restricting to invariant unknowns.

The number of monomials of degree d having b+c odd is

    sum_{m odd, 1<=m<=d} (m+1).

For d=2j this is j(j+1); for d=2j+1 it is (j+1)(j+2).  Thus the numbers
at L=4,5,... are

    0,2,2,6,6,12,12,20,20,30,30,...

and in particular invariant stage ten has 12 genuine scalar conditions
and stage eleven has 20.  This is a representation-theoretic count of a
complete extension target, not an independence claim for its values on
the nonlinear lower-stage solution variety.  Subtracting these counts
from variable counts cannot by itself prove emptiness.

## 6. All-a chart under preparation

On k!=0, the spatial/potential rescaling

    chi_new(x)=lambda^(-1) chi(lambda x),
    u_new(x)=u(lambda x),     lambda=1/k,

preserves the witness equations, B0=e_z, u0=(0,a,1), and the involution,
and sets k_new=1.  Thus the regular chart can be parametrized by
a,h,r,t with a!=0; rank two becomes W!=0.  `inv_all_a.py` is an exact
symbolic implementation of this chart: it reduces each top-level symbol
over Q(a), and accepts only denominators constant times powers of a,
which are represented by an inverse variable ia with a*ia=1.  A different
denominator triggers an explicit failure and requires another chart;
it is never silently inverted.  Its general symbolic computations and
any claims drawn from them require the run/audit records, not merely
the existence of this exporter.

With `--generic`, the exporter uses r=s+omega,t=s-omega and also
localizes h,s,W, representing each inverse by a separate variable and
its exact inverse relation.  This covers a*h*s*W!=0 (and k!=0 before
normalization); the strata h=0, s=0, a=0 and k=0 are not covered.
`inv_all_a_check.py` checks this chart through stage six at both primes
32003 and 32009.  All raw equations vanish as Laurent polynomials, and
independent M16 evaluation at random parameter values gives zero for
every stage-six row.  The top-symbol denominators at these stages were
all constants times a or constants alone.  The symbolic coefficient
counts after elimination were 45,221,2344,39223 at levels three through
six.  The audit is `runs/inv_all_a_audit.txt` and `.json`.

These finite-prime audits corroborate the exporter; the symbolic
construction explains equivalence over Q with the displayed localized
denominators.  They do not decide higher-stage existence.  Also a^2+1=0
can be an exceptional *complex* transfer locus even with all displayed
guards nonzero.  It has no real points.  A complex-algebraic elimination
may need to split or localize that locus before giving a real conclusion;
it is not currently an extra localization in this exporter.

## 7. Exact rational parametrization through stage six

The generic chart of Section 6, with k=1 and a*h*s*W!=0, has a rational
stage-six parametrization by twenty independent scalar coordinates.
This is a finite-jet statement only.  Evidence is exact over Q, using
`inv_all_a_rational_check.py`; no floating-point operation enters the
polynomial identities checked there.

Proof/certificate.  Initialize the exact stage-two family (1), with
r=s+omega,t=s-omega.  At each level solve the top symbol by exact row
operations over Q(a).  Through level six all resulting denominators are
nonzero constants or constants times a; the complete list is saved in
`runs/inv_all_a_rational_audit.json`.  The free symbols introduced at
levels three, four, five, six have dimensions four, five, five, six.
Replace one level-three symbol by W using an invertible Laurent pivot.
The cokernel equations at levels five and six each have two invertible
Laurent pivots, eliminated by exact substitution.  The residual check
after all substitutions is performed on every original row, not only
the retained or projected equations, and each row is identically zero
in Q[a,ia,h,ih,s,is,W,iW,remaining variables] modulo the four inverse
relations.  There are no remaining equations except those inverse
relations.  The active-coordinate list saved by the script has twenty
entries after excluding the four inverses, agreeing with

    4 + 4 + 5 + (5-2) + (6-2) = 20.

Every row operation is invertible, and every substitution solves one
coordinate using a unit of the localized polynomial ring.  The retained
coordinates are recoverable from the original jet, because they are
unchanged free coefficient coordinates, except W which was introduced
by an invertible coordinate replacement.  Therefore the algorithm is a
rational parametrization of the entire indicated open chart, not just a
family contained in it.  This also proves smoothness of that chart.

The certificate records the normalized chart, its explicit algorithm,
the exact arithmetic, the active coordinates, and all raw residual
identities.  The two independent finite-prime evaluations in Section 6
are supplementary checks using a separate equation assembly.

## 8. Provenance, bounded computations, and unresolved strata

The exact equation assembly is inherited read-only from
`swarm/X12/rational.py` (factorial harmonic completion), and the
constant/Laurent pivot mechanism from `swarm/X13/model.py`.  The X27
code supplies invariant row/column masks, the independently derived
normal form (1), the symbolic all-a top blocks, the explicit chart
localizations, and checks against M16's different convolution assembly.
All generated files and logs remain in X27.

The bounded generic all-a run `runs/inv_all_p32003.txt` reached stage
seven with no remaining consistency equations after six substitutions
at that stage.  Its reconstruction formulas already contained 726871
monomial terms, exceeding the declared 500000-term cap; it stopped before
stage eight.  This is a computation over F_32003 and a complexity result,
not a stage-eight or stage-eleven existence/nonexistence conclusion.
The exact-Q statement proved above is deliberately limited to stage six.

An additional `--umbilic` chart is implemented with h=0,k=1, free
a,s,omega, and localization a*s*W!=0.  It contains no h variable or
h-inverse.  It covers a separate component that the generic chart omits.
Any results of its run must be read from the corresponding root-lane
logs; its implementation alone proves no extension statement.

The fixed rational two-jet runs are genuine *slices*.  No finite-field
unit ideal in one or several slices proves emptiness over Q, and no
fixed-a or fixed-two-jet calculation covers all possible low data.
Inverse-variable constraints are part of every exported ideal and may
not be discarded.  In particular stage ten's full invariant variety,
stage eleven on all real components, and the realization of finite jets
by analytic fields remain outside these reductions' conclusions.

An untested possible compression is Y=y/a, treating the physical metric
as diag(1,a^2,1), so that u0=(0,1,1) and A=a^2>0 replaces sign-redundant
a powers.  This would require a separate metric-aware equation assembly;
it is only an implementation idea, not a mathematical result or a run
performed in this lane.
