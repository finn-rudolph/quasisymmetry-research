# X33 independent audit of the stage-ten reduction

Evidence: the algebraic implications below are proved from the accepted
M19 symbol/compatibility theorem and X24's written transfer theorem. This
audit reads the saved artifacts and code; it does not independently rerun
X24's polynomial chart identity or its 769-minor calculation. Numerical
export checks and solver outcomes must be reported separately.

## 1. Fixed second jet and exact constant guards

The generic slice fixes

```
p = x+x^2+2xy+3y^2-xz-yz-z^2 + ...,
B = (x+y+2z, -4x-2y+2z, 1+x+2y+z) + ...,
C = 2+p+..., D=3+... .
```

At the origin, `B=e_z`, `dp=e_x`, `F=1`, `C=2`, `G=2`,
`u=(0,-1,2)`, and `beta=(C'-D)/C=-1`. Direct differentiation of
`u=(CB+dp cross B)/F` gives

```
Du = [[4,8,3],[-9,-4,6],[-5,-6,0]],
H = sym Du-beta sym(u tensor dp)
  = [[4,-1,0],[-1,-4,0],[0,0,0]].
```

Hence `H:H=34`. X24's polynomial strain numerator is `Hnum=2 C F^2 H=4H`,
so its squared norm is 544. All of `F`, `C`, `G`, `|dp|^2` and the
normalized-strain guard are nonzero constants over Q; their Rabinowitsch
equations have unique constant auxiliary coordinates. There is no mathematical
loss in removing such auxiliaries by exact constant substitution, provided
the constants remain nonzero in the chosen characteristic.

For this slice,

```
W=84+4 Bz_(0,1,1)-8 Bz_(1,0,1).
```

To verify it, `dF=(2,4,2)` and
`d_j G = (6,8,4).d_j B + 2 d_j d_z B_z` at the origin. Thus
`G_x=-22+2 Bz_(1,0,1)` and `G_y=-2+2 Bz_(0,1,1)`, and
`W=F_x G_y-F_y G_x` gives the formula. Reading the saved chart's exact
`ranktwo_W` polynomial gives

```
W(k)=216-8 k3_6+16 k3_7.
```

The chart's coefficient denominator lcm is 480. Its low-level symbol
pivots and transfer pivots are nonzero constants, so its 29 parameters
cover the entire fixed-second-jet Z5; no additional *parameter-dependent*
minor guard is needed just for this chart. The 29-to-Z5 map and its
triangular inverse are polynomial over Q.

For the first transfer, X24's factor is

```
D_H=(1+2c^2)^2 H11^2+4c^2(1+c^2)H12^2=1376=32*43.
```

Therefore a finite-field version using those exact first-transfer ranks
must avoid characteristic 43, as well as the small characteristics in
symbol denominators. A squared-norm strain guard additionally discards
characteristic 17 even though the tensor H itself is nonzero there.
Both 32003 and 32009 avoid these constants. A new reduction can introduce
further constant denominators; inspect them rather than relying only on
this list. Universal real rank proofs do not automatically become valid
in every finite characteristic.

An actual symmetric solution germ on U cannot have this second jet:
X18's normalized witness would be Killing, forcing H=0. Consequently a
symmetric known solution cannot be used as an in-chart zero test here.
X24's rational reference point is a Z5 point, not a known stage-ten point.

## 2. Schur elimination and its exact scope

After substituting the Z5 chart, the retained high system has the form

```
M(k)y+b(k)=0, M of size 800 by 795.
```

All entries are polynomials in the chart parameters over Q. Let I,J
select a 769-square minor, `Delta=det M[I,J]`, and let K be the remaining
26 column indices. On a locus where `Delta!=0` and `rank M<=769`, the
full system is equivalent to the 31 Schur equations

```
c=b[Ic]-M[Ic,J] M[I,J]^(-1) b[I]=0,
y[K]=eta,
y[J]=-M[I,J]^(-1)(b[I]+M[I,K] eta).
```

Indeed the selected rows solve uniquely for y[J]. Substitution into the
remaining rows gives c plus the matrix
`M[Ic,K]-M[Ic,J] M[I,J]^(-1) M[I,K]` multiplying eta. The latter is zero
because the selected columns already span a rank-769 column space.
Conversely these formulae directly solve every row. X24's 26 universal
tail vectors give the upper-rank bound in characteristic zero on the
specified patch. For a finite-field implementation either verify the
corresponding algebraic identities there or retain any nonzero tail
coefficient residuals; do not delete them merely after random testing.

Clearing each c denominator is valid only together with inversion of
Delta (and any further factors introduced by the implementation). The
equation `tDelta*Delta-1=0` is the exact Rabinowitsch encoding. Inverting
the product of all actual pivot factors is safe for that *smaller*
chart, but does not cover other points of `Delta!=0` unless the equality
of these open sets is proved. Fraction-free elimination or an inverse
matrix circuit avoids gratuitously shrinking the chart.

There are two different saved minors. The full 910-row minor in
`finite_type_certificates.json` defines the original finite-type patch;
the retained 800-row minor in `core_retained_minor.json` defines the
specific 31-row Schur formula. X24 explicitly warns that these need not
define the same open set. Their intersection contains the rational
reference point. Name the minor actually used.

The saved root circuit uses `A=F E1` and `R=F Q`; the saved minor uses
the original E1,Q coefficients. Recover E1 and Q by the truncated inverse
of F *before* applying the saved row indices. Here F0=1, so this recovery
introduces no parameter denominator. Applying the same indices directly
to A,R does not certify the same determinant. Alternatively construct
and certify a new minor in the cleared-row convention and explicitly
use that new guard.

## 3. A division-free alternative preserves more rank strata

One may retain an affine polynomial system equivalent to `M y+b=0`
instead of forming the 31 Schur equations. If only nonzero *constant*
pivots are used, its solution set preserves all high-matrix rank strata,
including `Delta=0`. Such an export requires W saturation and the
constant geometric guards, but does not require a Delta guard: no
division by Delta was performed.

If this larger system is the unit ideal, its exclusion is stronger than
the exclusion on the specified minor chart. If it is nonempty, its
solutions must be classified by Delta before drawing conclusions about
the finite-type patch. Retaining the larger system is not permission to
apply the finite-type theorem on Delta=0. If the task specifically calls
for the original chart, an optional Delta saturation can be supplied
alongside the full-rank-strata export.

There is a useful size reduction using only constants. It is a structural
recipe, not a claim that an exported file has already implemented it.
M19 gives `dim K_n=n+7`. The levels 6,...,10 therefore have symbol
kernel dimensions 13,14,15,16,17, totalling 75. In the 795 high columns,
720 constant symbol pivots can be eliminated successively. There remain
80 compatibility rows, corresponding modulo previous equations to
`Phi_2,...,Phi_6`, with counts 6,10,15,21,28. The level-ten kernel's 17
coordinates do not enter any of these rows, so only 58 effective affine
tail variables remain.

At the fixed second jet, the first-transfer matrices for K6,...,K9
are constant and have ranks 6,7,8,9 respectively. This removes another
30 variables and 30 equations using constant pivots. The seven surviving
level-nine junk coordinates do not enter later stages (there is no
stage eleven here), so they too may be omitted from the decision model.
Thus there is a constant-pivot model with 50 equations affine in at
most 21 effective high variables over the 29 Z5 parameters. Its total
variable count is at most 50 before guard auxiliaries. The 24 omitted
coordinates, K10 plus level-nine junk, are free reconstruction tails.

Proof of the elimination statements: the level-n diagonal symbol block
depends only on the fixed first jet. Choose any constant nonsingular
symbol pivot, solve its selected equations, and substitute into all
remaining rows. The complete compatibility theorem identifies the
remaining independent rows with Phi modulo earlier rows, so this
operation preserves the simultaneous zero set without assuming those
earlier equations numerically. A level-n symbol kernel can first affect
compatibility at level n+1, with exactly the fixed second-jet transfer
matrix. Choose constant bases adapted to its image and kernel, solve
the image coordinates in the next-stage rows, and substitute forward.
Later-stage variables cannot affect earlier rows. For n=9, its transfer
kernel first affects stage eleven, so it is absent from the stage-ten
system after reconstruction. Induction proves the stated equivalence
and counts. No nonconstant pivot or generic-rank assumption is used.

The accepted generic rank 769 predicts an additional rank 19 in the
remaining 50-by-21 affine matrix, leaving two more free tails and 31
consistency rows. Eliminating these last 19 columns generally requires
parameter-dependent pivots; that is where guards become essential.
Polynomial degree may increase during substitution even with constant
pivots. Measure exported degrees; do not transfer the original raw
degree bound unmodified to the reduced system.

## 4. Compact compatibility rows and finite-tail gauges

An implementation may keep the complete M19 obstruction rows rather
than all raw symbol-cokernel rows. Suppose inductively that the stored
equations through level L-1 imply that every original lower reconstructed
row E1,E2,E3,Q vanishes. Multiplication by F, whose constant term is one,
then leaves the level-L coefficient of E1 and Q unchanged: every other
convolution term multiplies a lower residual coefficient. Consequently
the current cleared right side `b` equals its original-equation right
side on this lower zero set. Apply M19's complete compatibility map
`Ccal_L` to b. By the accepted compatibility theorem,

```
Ccal_L b=0  iff  there is a level-L symbol solution.
```

Solving any full-rank set of constant symbol-pivot rows and adjoining
these compatibility equations thus reconstructs every stage-L jet,
with the chosen symbol-kernel variables left free. This proves by
induction the equivalence of the compact and full zero sets. It is a
zero-set equivalence, not a claim that their displayed ideals are
identical or that `Ccal_L` applied to cleared residuals equals Phi
away from the previous equations. Random off-shell validation must
respect that qualification.

The two profile coordinates `c6=c7=0` can be used as finite-tail gauges
in a full stage-ten model while preserving its projection to Z5. X24's
Lemma R supplies a high-block kernel vector starting at n=7 with
`delta c6=7*C0=14`, and another starting at n=8 with
`delta c7=8*C0=16`. The first may change c7 and later coordinates;
the second does not change c6. First use the n=7 vector to zero c6,
then the n=8 vector to zero c7. Both extend through stage ten and leave
levels at most five untouched. The full high system is affine, so this
linear kernel operation preserves solutions exactly. The argument
requires the universal tail identities on the lower Z5 locus and
nonzero constants 14 and 16 in the coefficient field. This is a gauge
of finite extension coordinates; it is not a gauge symmetry or a
free relabelling of the physical pressure in actual MHS fields.

An implementation that already eliminated some high coordinates must
transport these tails through its reconstruction before zeroing a named
kernel parameter. Setting the raw profile coefficients c6,c7 is safe;
setting unrelated coordinates with similar names is not justified by
this argument.

These gauges are not justified at stage eleven: the n=7 tail is only
guaranteed through stage ten. They must be removed or rederived before
using a stage-ten parametrization to decide stage-eleven existence.

If one also eliminates the first-transfer image of the level-five
kernel, its constant rank five removes five of the original 29 chart
parameters. Starting with 29 parameters and K6,...,K9 (58 coordinates),
the five consecutive first-transfer ranks sum to
`5+6+7+8+9=35`. Of the resulting 52 coordinates, seven level-nine junk
coordinates are absent. This gives 45 equations in 45 effective variables
before the two profile gauges, and 45 equations in 43 effective variables
after them. These are structural size predictions for this elimination
choice; an export must record its actual ranks and counts. Further
constant pivots or redundant equations can change its final presentation.

## 5. Limits of dimension and modular conclusions

Suppose a variety V of dimension d in affine space is intersected with
k genuinely generic affine hyperplanes over an infinite field. For
`k<=d`, the corresponding generic linear projection is dominant and
its generic fiber is nonempty of dimension d-k. Thus a *certified
generic* empty section implies `dim V<k`. A random finite-field section
is an experiment about genericity, not its proof. The affine variety
`xy=1` has dimension one but its special section `x=0` is empty.
The same warning applies to coordinate specializations and to sections
that accidentally lie inside the discarded guard divisor. Report a
unit ideal for the particular section exactly; report a dimension
estimate from random sections as a CLAIM or heuristic.

A modular unit ideal proves emptiness over the algebraic closure of
that finite field, assuming the exported equations and guards were
correctly reduced. It does not alone prove emptiness over Q or R,
even at two primes: for example `(32003*32009)*x-1` has a rational zero
but reduces to a nonzero constant at both primes. A rational Bezout
identity, or an independently justified good-reduction/flatness
argument, is required for a characteristic-zero exclusion.

Finally, any surviving stage-ten point is a finite jet only. Neither
the 31-equation count nor smoothness/dimension of its finite zero set
proves extension to stage eleven, formal integrability, convergence,
or compact nested flux tori. X24's all-order differential closure
remains an additional problem.
