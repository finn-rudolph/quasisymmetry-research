# X158 · Cubic transport on a smooth Boozer disk

**The first transported term cannot be cubic.** With the first
two degrees particular on [the real disk](BRIEF.md), the cubic
third harmonic fails already at P5 on any real smooth arc. This
settles denominator three. It also holds in the presence of the
cubic first harmonic at denominator one. There the only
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
  $(0.0855,0.0856)$. The half turns bound the displacement
  after $m$ periods below by $0.766\,m$ in normalized length
  units. Thus even frame return would not close this axis.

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
  [X159's accepted exclusion](../X159/REVIEW.md) covers the
  entire quadratic-first case. The argument in W+ does not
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
  An [additional Taylor check](fast_audit.txt) rederives both
  equations with free coefficients, starting with the second
  disk exporter and its row certificates.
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
  uses [two coprime minors](shift_pole.txt), also checked by
  [direct Laurent substitution and rational evaluations](angle_audit.txt).
  This exceptional case remains open for any downstream use
  pending independent review.

The linked proofs give reproduction commands. All calculations here
are serial workstation checks under the 2 GB lane limit.

## Interpretation and limits

**Structural interpretation, heuristic.** The active cubic leaves
the lower vector field unchanged. Its additive contribution to
$C_{43}$ lets us use a derivative of the particular residual at
the boundary. One order-five equation is lost. The mixed products
still exclude all the same projected directions. At the last
equilibrium the rational function left by the lower rows would
have a double pole at infinity
and at most one finite simple pole. A Laurent sum with opposite
extremes cannot have this divisor. This is a structural reason why
the extra cubic phases do not furnish a transcendental escape.

The earlier pairs change the vector field itself. At the first
degree a vanishing factor $X/n+I$ can hide a growing amplitude
from one projection. Keeping its product with $1/k^2$ as well
reveals the missing term in the angular field. The resulting
surface carries a new Euler coordinate on a divisor. At a
constant angle the coefficient equations of X152 U appear again,
now for functions of that coordinate. This is why the same
classification can be used twice. At $p\sim a_+/(2k^2)$
neither projection by itself detects the contradiction at the
initial weight. The change in relative size of curvature and
clock, and finally the first correction, are essential here.

P5 alone fails as a local obstruction at denominator one, by the
explicit point above. The P5 closed-axis conclusion excludes **active
cubic transport**. It does not classify P5 solutions with all these
terms already particular. P6 is used for that branch. The conclusions
do not cover flat labels without the disk, zero speed, shells away
from the axis or a change of primitive phase.

## Failed tests and their scope

* On the transported section the factor $2i-10$ at order $i$
  in [A](algebraicity.md#3-the-last-surface) vanishes at five.
  The original pointwise equation for the quintic cannot be
  imposed at that order. On the normalized patch
  $\mathsf X=0,\mathsf Y=1$ the old third power of $16A+1$
  reduces to $304V(16A+1)/51$ in the
  [printed basis](check_mixed.txt). The fourth power reduces
  to zero. The initial [modular search](pilot.txt) only chose
  targets for subsequent exact multiplication.
* In the quadratic extension the normal determinant on the
  angular graph loses rank at $t=1$. Its generic nonvanishing
  alone says nothing about an isolated trajectory there.
  [Projection](projection.md) treats that component separately.
  The unused lexicographic basis computation and preliminary
  larger bases that hit local time limits gave no exclusion.
  The actual proof uses the graph, the common clock and smaller
  exact memberships. See [the run notes](NOTES.md).
* At the exceptional first-pair shift the old scalar projections
  can vanish while the unprojected amplitudes diverge. Also the
  leading quartic and quintic at the degree-three angular pole
  **agree** at $\Gamma=1/4$. Neither a division by the shift nor
  those two limits can close the case. The joint chart and
  first-variation test address these two failures separately.

## Remaining work and priorities

1. **Referee, cubic.** Start with [T](theorem.md#review-guide)
   for the P5 classification and spatial conclusion. If using
   [X152 V](../X152/REVIEW.md) in its accepted common scope,
   the additional checks of greatest value are the P5 transfer
   in [L](places.md), reconstruction in [C](conics.md) and
   interval integration in [S](sharpness.md). Allow about one
   hour of reading, plus a few minutes on one core with 2 GB.
2. **Referee, bounded tilt.** Use [the five steps](bounded.md)
   as an alternative route on surfaces. Prioritize the projection
   near $Y=0$, the two reciprocal charts, the repaired pole and
   the direction of matching in the last step. Allow two to
   three hours of reading and a few minutes of local replay
   on one core with 2 GB. All my own checks are internal.
3. **Unbounded tilt, left to the assigned lanes.** If the
   bounded result is accepted, a first pair in dimension two
   would require a pole of $X$ above generic curvature at every
   clock endpoint. The most promising alternative is to interchange
   these variables, taking $k=\infty$ over generic clock. My
   [exploratory coefficients](fiber.txt) in [fiber.py](fiber.py)
   cover the bounded $D\log k$ weights only. At this divisor the
   oscillators have weight zero. [X161](../X161/theorem.md) now
   reports a candidate full exclusion along that route, independent
   of bounded tilt. In particular check the free curvature
   coefficient on the [$R=1$ characteristic](../X161/diagonal.md)
   in that lane. The direct fallback at a tilt pole is the
   exact differential in [X160's review](../X160/REVIEW.md#next-steps)
   when $p=o(X),\ T=o(X^2)$, at the first order specified there.
   Track the first pair with $F,B$ and its exact field in
   [the projected chart](zero_chart.md) before choosing weights.
   The present regularity argument assumes bounded $X$.
   I did not pursue either exclusion here. I would budget one
   further referee session of several hours on one core and
   2–3 GB before drawing any joint conclusion from these claims.

## Reproduction and run status

Run the following commands one at a time from the repository root.

~~~sh
bash swarm/X158/replay.sh cubic
bash swarm/X158/replay.sh bounded
~~~

All [10 cubic](replay_cubic.txt) and
[24 bounded-tilt](replay_bounded.txt) checks finished successfully.
The [transcript comparison](replay.py) removes only matrix run
times and the Singular wrapper's run time and peak memory, retaining
the script digests and every mathematical output. Other optional
checks have individual commands in their notes. No unfinished
runs or pending cluster requests.
