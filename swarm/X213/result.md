# X213 · Companion 27

## Result

**Proved except for three named lemmas.** The frozen target is
[IndependentClockDimension.proof](../../lean-pressure/QS/Proofs/IndependentClockDimension.lean).
There is no mathematical GAP to report and I propose no change to the frozen statement.
I did not touch companion 27's separate witness, other companion proofs or the vacuum package.

I used the real Taylor germ, the frozen packed rows and the rate projection in
`QS.Proofs.ActiveClockFieldProjection`. The latter lets the five point coordinates
and their first derivatives generate the whole differential field as a finite extension
of the field of point coordinates. The three comparisons in
[Reduction](../../lean-pressure/QS/Proofs/IndependentClockDimensionReduction.lean)
give the stated transcendence degrees, including finiteness, through
[Assembly](../../lean-pressure/QS/Proofs/IndependentClockDimensionAssembly.lean).
Only the comparison over the transcendental norm still has dependencies to discharge.

## Parts proved without those lemmas

* The Taylor power identity includes the phase at the chosen center. Compatibility
  and activity already give the common power and the two equivalent independence tests.
* The reviewer's shortcut works. Zero norm at a real germ forces both components
  zero. Two opposite second harmonics of the Riccati pair give
  $k^2\in\mathbb C(\xi^2)$, contradicting independence.
  See [Zero](../../lean-pressure/QS/Proofs/IndependentClockDimensionZero.lean).
* [Conic](../../lean-pressure/QS/Proofs/IndependentClockDimensionConic.lean) proves
  X165 §2. On a free conic split the derivative of coefficients into three powers
  of the free tilt. The leading angular coefficient satisfies a second-order
  equation for a rotation on the conic. A pole of that coefficient and the
  logarithmic differentiation result used in companion 24 rule out transcendence.
  Repeating with the linear coefficient avoids the source's quartic rank calculation.
  In the exceptional norm case, scaling by the signed clock gives a quadratic
  angular velocity after scaling. Rotation and harmonic separation finish.
* [ThirdBound](../../lean-pressure/QS/Proofs/IndependentClockDimensionThirdBound.lean)
  proves the **separate independence assertion** of X165 §3. In fact
  `no_free_p` proves algebraicity of the shifted derivative over the tilt
  field whenever the tilt is algebraic over the base, without assuming
  transcendence of the norm. For a free shifted derivative, Riccati gives
  an affine relation for the other polar coordinate with real coefficients.
  At infinity of the shifted derivative take the residue of the scaled flow,
  then take a second place over curvature infinity. The Euler equations there
  and reality force the angular conic. A triangular five-variable normal
  calculation rules out the first correction. This bypasses projective degree
  estimates for §3.

## Transcendental norm

[NormPole](../../lean-pressure/QS/Proofs/IndependentClockDimensionNormPole.lean)
replaces the dimension and full-product arguments in X165 §1 by a generic
section. Write $B=\mathbb C(k,\xi)$, $G=p^2+Y^2$. If one of $x,p$ is free
over $B(G)$, take a fresh indeterminate $z$ and a polynomial $f(z)$ with
coefficients $x^2,p^2,Y^2,A^2,W^2,DW$, starting with the free square.
Specializing at zero shows that $f$ is free over $B(G,z)$. Take a pole
of $G$ over $B(z,f)$. Divide the polynomial by a largest coefficient.
Its residue vanishes. The normalized coefficients cannot all be algebraic
over $B$, since the residue of $z$ is transcendental over $B$.
This also rules out the weight-two slot alone as scale.

The Shell modules specialize the flow and constraint in a differential
quotient. Four kernel comparisons after cancellation of the guard give
the principal rows directly from the existing data. No derivative on
the ordinary residue field is assumed. The angular and vertical exclusions
then work independently of the classification.

* For the angular direction, use the largest of five normal coordinates
  including both reciprocal scale and normalized tilt. The same triangular
  test as in §3 works over the first quotient, including nilpotents. For
  the nonvanishing of its pivots specialize at angular velocity zero.
* For the vertical direction use the minimum order of the three normalized
  position coordinates. Reciprocal scale has strictly higher order by the
  norm pole. The three coordinates have pairwise zero products in a
  differential quotient at this order. Three derivatives suffice. The
  determinant at angular velocity zero is $14088s$, with $s^2=-4$.
  Transcendence gives invertibility at the moving point.
* For the isotropic direction, [PhasePlace](../../lean-pressure/QS/Proofs/IndependentClockDimensionPhasePlace.lean)
  specializes the independent clock, inverse curvature and moving slope
  simultaneously using a dominating valuation ring. The first cosine
  is required to vanish only at the boundary. Four polynomial normals handle both signs of the
  isotropic direction. The conic identity forces reciprocal tilt divided
  by the largest normal scale to be infinitesimal. The first two projected
  quadratics in the profile parameter already contradict one another.

## Replacing the short analytic flow

The [transverse cancellation lemma](../../lean-pressure/QS/Lib/IndependentClockDimensionSection.lean)
is useful independently. If a differential ideal $I$ in a Noetherian
ring is stable, all nonzero integers are units and $Dt$ is a unit, then
$tz\in I$ implies $z\in I$. Indeed the annihilators of powers of
$t$ modulo $I$ stabilize. If the bound is $n+1$ and $t^{n+1}a\in I$,
differentiation and multiplication by $t$ show
$t^{n+2}Da\in I$, hence $t^{n+1}Da\in I$. The derivative equation
now gives $t^na\in I$. Descend to zero. The same argument applies
to the square of the ideal.

Use the subring generated over the constants by the finite list in
[Patch](../../lean-pressure/QS/Lib/IndependentClockDimensionPatch.lean)
and the inverse derivative of $t=u-1$. The derivative here is scaled
by reciprocal tilt. Its value on $t$ is −3 at the refined point.
When the restricted calculation writes a normal expression as an
error plus $tg$, transverse cancellation puts $g$ back in the
normal ideal, or in its square for the quadratic equations. Thus
dividing by the chosen normal scale, or its square, makes $tg$
negligible without any relative rate condition on $u-1$.

## Open lemmas

1. [Shell.ten_jets](../../lean-pressure/QS/Lib/IndependentClockDimensionCurves.lean).
   For six coordinates in characteristic zero, with one weight-one coordinate
   normalized to one, the ten homogeneous Lie equations imply that either
   all coordinates are algebraic over the rationals or the point lies on
   V, A or I. This is the bound in [X153 directions](../X153/directions.md#which-projective-directions-occur).
   The input still needs the rank or an equivalent ideal certificate for
   the hyperplane section after adjoining a square root of slot 42, and
   the passage back to the full cone. The modular Hilbert computation in
   the source has no Lean certificate yet. The Euler
   correction, integer Lie recurrence and passage to the three moving
   charts are proved separately.
2. [Horizon.h1_velocities](../../lean-pressure/QS/Lib/IndependentClockDimensionFiniteRing.lean).
   In any subring containing the constants and the fifteen entries of
   `compactCoords`, show that their derivatives under $\delta=cD$
   and $\delta^2u$ belong to the ring. Show that the derivatives of
   the seven normal generators belong to their ideal. Here $u=p/x$,
   $c=1/x$, $y=k^2/G$ and $w=k^2cy$ omits the constant profile
   factor from the source. The scaled derivative of $u-1$ is a unit
   in the ring used for the next lemma because its inverse was adjoined.
   See [X165 norm §1](../X165/norm.md#i-and-the-phase-zero) and
   [X153 horizon](../X153/horizon.md#chart-and-boundary). The leading shell
   comparisons leave curvature invertible. This step must also eliminate
   negative powers of inverse curvature at the refined place. It needs a
   further calculation on the polar velocity rows, especially L and B.
3. [Horizon.h1_section](../../lean-pressure/QS/Lib/IndependentClockDimensionLocus.lean).
   At the fixed section $u=1$, prove the four linear and two quadratic
   ideal memberships. With $N$ the normal ideal, the error ideal consists
   of products of a vanishing coordinate and a normal generator, together
   with $c,w$. The linear rank is needed modulo errors and $y$.
   The quadratic projection works modulo errors times $N$. It needs the
   eight residual jets from [X153 lifts](../X153/lifts.md#family-h1) and the
   [forced column calculation](../X165/norm.txt) before setting the phase
   equal to its limit. The checks in the source have not been turned into
   Lean identities of the frozen rows. The two quadratic coefficients are
   from [the H1 calculation](../X153/verify_lifts.txt#L7).

## A finite approach to ten_jets

Here is a possible proof for the next lane. It avoids formalizing the
eventual Hilbert polynomial and the degree of a complete intersection.
I have not verified the rank certificate in Lean.

Use X153's substitution $s=q^2$ **after** taking jets and put
$H=2X+u+3v+5a+13b+7q$. Restrict the ten homogeneous forms to
$H=0$ by linear substitution. In degree 16 the certificate needed
is a rank of at least 4829 for the coefficient matrix of all monomial
multiples in the five remaining variables. There are 4845 columns
and 6167 rows, since the multipliers have degrees 3 through 12.
This is the bound predicted by summing the coefficients through degree
16 of the last Hilbert numerator in [the X153 transcript](../X153/verify_directions.txt).
One nonzero minor modulo a prime would suffice over characteristic zero.
The integer derivation in [Lie](../../lean-pressure/QS/Lib/IndependentClockDimensionLie.lean)
is twice the principal one.

Work over an algebraically closed extension. On that hyperplane the
known families already give 16 distinct projective points.

* V gives four by taking $a=1$, $q^4=-4$ and solving for $b$.
* On A set $u=1$, $b=-q^2/2$, $6v=13q^2-14q-2$.
  The quartic is $191q^4-560q^3+312q^2+112q-64$.
  It is squarefree modulo 5.
* On I set $u=1$, $v=-j$, $b=j(a+2)$, $j^2=-1$,
  $X=-4a/(1+a)$. Solving for $q$ gives
  $$
  ((1+23j)(1+a)+(5+13j)a(1+a)-8a)^2
       +49j(2a^2+4)(1+a)^2=0 .
  $$
  Modulo 13 at $j=5$ this is $8a^4+4a^3+7a^2+5a+6$.
  Its monic Euclidean remainders against its derivative begin with
  $a^2+6a+2$ and a linear polynomial with root 4, which is not
  a root of the quadratic. Hence there are four distinct roots in
  characteristic zero, and likewise for the conjugate sign.
  Neither 0 nor −1 is a root, so these points are disjoint from A.

For each family express the ten jets in the ideal of its four displayed
cone equations in [Projective](../../lean-pressure/QS/Lib/IndependentClockDimensionProjective.lean).
It suffices to check the quartic and tangency before adjoining $q$,
by induction under the polynomial derivation. The sixteen evaluations
on degree 16 are linearly independent. In fact one can separate any
seventeen points by products of sixteen linear forms. So the rank
bound excludes any other projective point of the cut. It also forces
the gradients of the restricted jets to have rank four at each point.
Otherwise a nonradial tangent derivative kills every row and is
independent of the evaluations. Test it on a product of fifteen
linear forms separating the selected point from the others times
one linear form vanishing there with nonzero derivative.

Given a normalized solution with a transcendental coordinate, if
$H=0$ it is already among the sixteen points. Otherwise some
coordinate divided by $H$ is transcendental over the algebraic
numbers, since one weight-one coordinate was 1. Take a pole of that
ratio, trivial on algebraic numbers, and divide all six ordinary
coordinates by a largest one. Reduction gives a projective solution
on the cut. Write the ten jets as a matrix times the four equations
of its family. At the reduction the product rule and the gradient
rank just proved force that matrix to have rank four. The same minor
is nonzero before reduction. The original point therefore satisfies
all four cone equations. For I the sign descends to the original
field by $-v/u$, or by $b/a$ when $u=0$ and $a\ne0$.
If both vanish only the X coordinate can remain, hence the
normalized point is algebraic.

## Verification

The last Lean change is `c1105ab`. Both of these commands completed
with exit code 0 on the committed sources.

```sh
SW_MEM_GB=4 SW_TIMEOUT=2400 LEAN_NUM_THREADS=1 swarm/sw lean-pressure X213 lake build QS.Proofs.IndependentClockDimension
SW_MEM_GB=4 SW_TIMEOUT=3200 LEAN_NUM_THREADS=1 swarm/sw lean-pressure X213 check.sh
```

The full pressure check passed on Dec 15 at 07:52 EST. The frozen
hashes matched and the forbidden construct scan had zero hits.
The axiom audit lists exactly the three lemmas above under
`QS.IndependentClockDimension.proof`. Thus the development check
passes, and the theorem is still incomplete. The witness has a
separate entry outside this assignment. All checks here are internal.

I committed named paths in the assigned worktree. The sandbox mounted
its Git index read-only. After each such commit I ran
`swarm/sw sync X213` against a scratch copy of that updated index.
