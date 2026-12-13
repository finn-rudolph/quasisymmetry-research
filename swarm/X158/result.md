# X158 · Cubic transport on a smooth Boozer disk

**The first transported term cannot be cubic.** On the real disk in
[the brief](BRIEF.md), a third harmonic fails already at P5, even
in the presence of the first harmonic. At denominator one the only
active cubic geometry surviving P5 has a first harmonic, nonzero
pressure derivative and a nonzero displacement in every repeat.
It fails $C_{52}$ at P6. All statements here keep the phases and
use the actual forced reconstruction.

## Cubic results and evidence

These proofs are **CLAIM** with internal checks. Computations called
exact use rational identities or rigorous real balls. The
[X152 review](../X152/REVIEW.md) independently accepted the parallel
P6 obstruction and the algebraicity result for its Fourier clock.
The overlap is a single mathematical conclusion. That review does
not grade the proof here or the new P5 sharpness claim.
[The cubic review guide](theorem.md#review-guide) lists the
five notes and a single replay sequence for this question alone.

* [Theorem T](theorem.md) proves the P6 statement on arbitrary smooth
  arcs, including both cubic harmonics simultaneously and arbitrary
  quartic harmonics, for fixed real profiles, $k>0$ and constant
  $n\ne0$. The only assumption on the two earlier degrees is that
  they are particular. [Transport check](brief/transport.txt).
  With the cubic absent, [X151 R](../X151/quartic.md) removes the
  quartic and gives constant $k,\tau,\sigma$. Spatial closure then
  gives a circle. For the angular filling in the brief this gives
  local and global rotation by X154 and X155.
* [Theorem A](algebraicity.md) treats $Q_2=C_{32}=Q_3=0$ with
  any real finite Fourier value of the particular $C_{43}$ on one
  frequency lattice. No frequency ratio to $n$ is prescribed.
  A moving analytic germ is algebraic over $k$. Exact boundary
  identities [at the main point](check_mixed.txt), [other points](secondary.txt)
  and [replay](audit.txt). The last equilibrium uses only the
  existing low-order comparisons of X153 and the two extreme
  frequencies. This bypasses a further high-order jet test.
* [Lemma L](places.md) and [Lemma C](conics.md) give the algebraic
  proof without relying on X152's theorems. The leading part of a
  lowered $C_{42}$ paired with $C_{43}$ forces a new ratio $-3/4$
  at the changed leading order. A first correction rules it out
  for divergent shifted torsion. The two remaining conics have
  $n/\omega=4/3,2$. See the [logarithmic comparisons](logarithmic.txt)
  and the [resultant and Bézout tests](conic_cert.txt). A second
  implementation checks [all raw rows and shapes](curl_check.txt).
* [Proposition S](sharpness.md) gives the unique real active P5
  geometry up to reflection and phase. For $W>0$, $n=2W$,
  $A\simeq2.051469$, $v\simeq1.170039$, $W\simeq0.2231275$ and
  $p_\psi(0)\simeq0.179457$. [Sturm and interval check](survivor.txt),
  [70 raw coefficients by exact substitution](point_check.txt).
  A [rigorous frame integration](closure.txt) puts the scaled
  separation triple product of two successive extrema normals in
  $(0.0855,0.0856)$. The half turns give a nonzero displacement
  component linear in the repeat count. There is no frame or
  embeddedness loophole in this obstruction.

## Additional work on earlier transport

**With an active first pair, the tilt must have a pole above
generic curvature at every place over either clock endpoint.**
This new dimension-two conclusion is a CLAIM with internal checks.
For review start with [the common proof in five steps](bounded.md).
It combines [the nonexceptional case](first_surface.md) and
[the exceptional case](zero_shift.md). Neither case is needed for
the cubic result. A [second Laurent calculation](shift_audit.txt)
checks all four section rows and the first correction against
X160's complex-disk exporter and its reduced-row certificates.

* [Proposition W+](quadratic.md), **additional CLAIM**, handles
  first activation at degree two on the regular signed section
  of X152 W, allowing both cubic harmonics. It excludes that
  section point for dimension three, including both kinds of
  component. [Section coefficients](both_core.txt),
  [angular determinants](vertical.txt), [second-order check](second.txt),
  [secondary equilibrium calculation](positive_r.txt).
  [H1 at large tilt](tilt.md) also fails at P4 with the added
  quadratic coordinate by [an exact projection](tilt.txt).
  This complements the separate treatment in X159. It does not
  imply that all putative solutions reach this chart.
* [Proposition I](early.md), **additional CLAIM**, excludes
  **dimension three with a first pair** by extending X152 S, T, U
  directly on a signed section. It permits the quadratic and
  both cubic pairs simultaneously. The critical case of U goes
  directly to a point with no positive direction. For the rest,
  [series and invariant graphs](first_curves.md) leave an explicit
  conic family. Its ends require [a reciprocal amplitude](first_reciprocal.md)
  and [a second chart for $t=\infty$](first_horizon.md).
  [Rational bases](first_cert.txt), [charts](first_chart.txt),
  [last two slots](first_infinity.txt). This is a separate route
  from [X160's accepted result](../X160/REVIEW.md).
* [A surface extension](first_surface.md), **additional CLAIM**,
  shows the same impossibility in dimension two at a bounded-tilt
  clock place with shifted residue $s_0\ne-In$. It extends X159's
  fast clock combination to both earlier pairs. The surviving
  first frequency would require $E=89/36$ and simultaneously
  $1536E^2+1988E+456=0$ by [exact substitution](first_clock.txt).
* [Proposition Z](zero_shift.md), **additional CLAIM**, excludes
  the remaining bounded residue $s_0=-In$. The
  [projection](zero_chart.md) handles both earlier pairs and
  both cubic harmonics. The [moving angle](zero_angle.md) and
  [constant angle](zero_stationary.md) arguments recover a
  second Euler variable on a divisor. At the last
  [singular scale](zero_scale.md) use X160's matching lemma.
  The first correction satisfies a factored linear equation
  and the remaining rows have incompatible multipliers. See
  [projection check](shift.txt), [first source zero](shift_p0.txt),
  [quadratic source nonzero](shift_v.txt), [Euler transfer](shift_euler.txt),
  [all phases](shift_scale.txt) and [linearization](shift_linear.txt).
  **Review note.** An earlier error in the limit of $st$ has
  been corrected. At $M=-2,Y=-8,\Gamma=1/4$ the
  [additional pole test](zero_angle.md#a-pole-of-degree-three)
  uses [two coprime minors](shift_pole.txt). This exceptional case
  remains open for any downstream use pending independent review.

The linked proofs give reproduction commands. All calculations here
are single-process workstation checks under the 2 GB lane limit.

## Interpretation and limits

The cubic first affects one row additively, so a derivative at the
boundary can replace exact vanishing of that row. The leading
homogeneous slot is then lost. The mixed products still exclude all
the same projected directions. At the last equilibrium the rational
function left by the lower rows would have a double pole at infinity
and at most one finite simple pole. A Laurent sum with opposite
extremes cannot have this divisor. This is a structural reason why
the extra cubic phases do not furnish a transcendental escape.

P5 alone fails as a local obstruction at denominator one, by the
explicit point above. The P5 closed-axis conclusion excludes **active
cubic transport**. It does not classify P5 solutions with all these
terms already particular. P6 is used for that branch. The conclusions
do not cover flat labels without the disk, zero speed, shells away
from the axis or a change of primitive phase.
