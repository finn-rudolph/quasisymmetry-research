# X239 · Moving projective directions in companion 27

**[Shell.ten_jets](../../lean-pressure/QS/Lib/IndependentClockDimensionCurves.lean)
is proved except for one finite lemma, [Direction.cut_span](../../lean-pressure/QS/Lib/ShellDirectionCut.lean).**
X251 owns that calculation, handed off at `e507cf0`. The implication
[Direction.classify](../../lean-pressure/QS/Lib/ShellDirectionClassify.lean)
takes exactly this spanning condition as an explicit hypothesis. Its axiom
check uses only the three standard axioms. No mathematical GAP found and
no frozen changes proposed. The witness, other companion proofs, generators
and vacuum package are unchanged.

## Finite obligation

Use slots 4, 5, 12, 40, 41, 42 for $x,u,v,a,b,s$ and keep weight two for
$s$. Compute the quartic and nine derivatives with the integer field in
[Lie](../../lean-pressure/QS/Lib/IndependentClockDimensionLie.lean),
twice the principal field in [X153](../X153/directions.md). Only then
impose $H=b-x-v=0$. At weight 15 the ten restricted generators must span,
modulo the following eight monomials, all of $\mathbb Q[x,u,v,a,s]_{15}$.

$$
a^{15},\quad a^{13}s,\quad u^{15},\quad u^{14}v,\quad
x^{15},\quad x^{14}u,\quad x^{14}a,\quad x^{13}u^2.
$$

This is an ordinary finite spanning problem with no geometric guards.
For generator $i$ use all multipliers of weight $11-i$ for $0\le i<10$.
After deleting the eight columns there are 2571 rows and 2152 columns.
A full column rank test at one prime suffices because a nonzero minor
modulo that prime has nonzero integer determinant. This gives rational
spanning after appending the eight unit rows. A modular ideal membership
alone would not give that conclusion. As a first small test the restricted
quartic's $8s^2$ eliminates 11 columns at weight 6 away from characteristic
two. [X251's pilot](../X251/pilot.txt) at `e3333d9` reports this test
and full rank after deletion modulo 31 and 65521. Its Lean certificate
is pending. I ran no large rank calculation.

This uses [X250's cut and descent](../X250/NOTES.md) at `0b1aac0`.
[X213's proposal](../X213/result.md#a-finite-approach-to-ten_jets) on
the X153 double cover would need a rank of 4829 in 4845 columns, then
control of the tangent directions. The 16 in that proposal counts the
degree on the cover. There are ten equations in both arguments. The
old modular results for the double cover do not certify the new section.

## From one weight to the cones

1. [Param](../../lean-pressure/QS/Lib/ShellDirectionParam.lean) and
   [Flow](../../lean-pressure/QS/Lib/ShellDirectionFlow.lean) give
   polynomial curves on V, A and both signs of I. The quartic vanishes,
   and each curve satisfies the principal system with an Euler correction.
   Thus every jet vanishes by the existing Lie lemma. Each parametrization
   lands in the domain $\mathbb C[T]$ and $H$ is nonzero there.
2. [Points](../../lean-pressure/QS/Lib/ShellDirectionPoints.lean) proves
   independence on the section over characteristic zero. At the vertical
   pair $a=1$, $s=\pm 2i$ separate the first two entries. At the angular
   pair, $b=v$ and $7v^2=2u^2$ separate the next two. On I, write $t=u/x$.
   Then $a/x=-j-3t$ and $12t^2+(2+4j)t+j=0$, where $j^2=-1$. The two
   distinct roots for each sign and comparison of the signs kill the
   final four coefficients.
3. [Lift](../../lean-pressure/QS/Lib/ShellDirectionLift.lean),
   [Grade](../../lean-pressure/QS/Lib/ShellDirectionGrade.lean) and
   [Division](../../lean-pressure/QS/Lib/ShellDirectionDivision.lean)
   give the key step. For a rational form of weight 15 vanishing on
   the parametrizations, lift the section identity, discard the eight
   remainders by independence, and take the weight-15 component.
   Modulo the jets the form equals $H g$ with $g$ of weight 14.
   Cancellation on each parametrization gives vanishing of $g$ there.
4. [Descent](../../lean-pressure/QS/Lib/ShellDirectionDescent.lean)
   uses **only this one weight**. Let $W$ be the space of evaluations,
   at the given solution, of rational weight-14 forms vanishing on the
   parametrizations. Every weight-one coordinate $z$ satisfies
   $zW\subseteq HW$. If $W\ne0$, taking $z=1$ gives $H\ne0$.
   Each $z/H$ preserves a nonzero finite-dimensional rational space and
   hence is algebraic. The normalized coordinate recovers $H$ as well.
   [Last](../../lean-pressure/QS/Lib/ShellDirectionLast.lean) completes
   the square in the original quartic to handle $s$. No induction on
   higher weights, valuation extension or tangent calculation is needed.
5. [Tests](../../lean-pressure/QS/Lib/ShellDirectionTests.lean) gives
   rational separating equations of weight at most four on each family.
   Multiplying three failed tests and padding with the normalized
   coordinate gives a nonzero member of $W$. If all tests for I pass,
   recover $j$ by $-v/u$ or by $b/a$ when $u=0$ and $a\ne0$. When both
   vanish, only $x$ can remain among the weight-one coordinates and
   normalization makes it one. This argument works over the original
   field without adjoining $i$.

For 13 and 20 the same `Shell.ten_jets` is available. Import
`QS.Lib.ShellDirectionClassify` for `Direction.scale_jet`, which
transports the equations after differentiation and before specializing.
As [X226's review](../X226/REVIEW.md) explains, a motion can use the
Laurent series field. Applying the test just to a constant term would
not prove stationarity. The stationary and exceptional face tests in
[X223's review](../X223/REVIEW.md#eleven-tests-at-a-pole) remain separate.

## Checks

At `0080f243321271abb33eb3d3a8ba46172806547c` the cached build of
`QS.Lib.IndependentClockDimensionCurves`, `QS.Proofs.IndependentClockDimension`
and `QS.Tests.IndependentClockInterfaces` passed. The [axiom probe](axioms.lean)
passed. See [commands and output](checks.txt). All checks here are internal.

* The geometric reduction, including `classify`, is free of `sorryAx`.
* `Shell.ten_jets`, `Shell.quartic_curves` and `Slice.families` still
  depend on `cut_span` for the rational spanning calculation.
* `norm_bound` and `QS.IndependentClockDimension.proof` depend also on
  the inherited [Horizon.h1_section](../../lean-pressure/QS/Lib/IndependentClockDimensionLocus.lean)
  for the four linear and two quadratic memberships.
  `Horizon.h1_velocities` already passes without `sorryAx`.

ORCH handles combined audit and review. The worktree index is read-only
to the sync wrapper. I made named Git commits and ran `swarm/sw sync X239`
on a scratch copy of the updated index.
