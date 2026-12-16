# X238 · Fixed section for statement 27

**Proved** `QS.IndependentClock.Horizon.h1_section` at `eb1cfa2` in
[IndependentClockDimensionLocus](../../lean-pressure/QS/Lib/IndependentClockDimensionLocus.lean#L44).
Both ideal memberships and the downstream exclusion passed the targeted
axiom check. No new `sorry`, mathematical GAP or proposed change to a
frozen statement. The scope of this result is the assigned lemma.

## Verification

The cluster used Lean 4.36.0 with two threads. The commands below give
the Lake targets in `lean-pressure/`. The logs are in the main swarm
branch and match the three scratch copies byte for byte.

* [Job 33273062](../../rounds/R24/cluster_out/X238_jets/jets_33273062.txt)
  passed at `2fb66ca` with cache 33126660 after one restart.
  `lake build QS.Lib.HorizonSectionCheck` took 4868.57 s wall,
  1740.38 s user and 261.34 s system, with largest process RSS
  155362120 KiB. [Axioms.lean](Axioms.lean) lists the three roots.
  `Fiber.Test.verified` uses only `propext` and `Quot.sound`.
  `Fiber.residual_zero` and `Fiber.system` also use `Classical.choice`.
* [Job 33287018](../../rounds/R24/cluster_out/X238_link/link_33287018.txt)
  stopped at the scratch file quota. ORCH retried the same Lean revision
  `eb1cfa2` with cache 33273062. [Job 33289911](../../rounds/R24/cluster_out/X238_link/link_33289911.txt)
  passed. Its build took 1442.82 s wall, 563.38 s user and 85.31 s
  system, with largest process RSS 4950264 KiB.

```sh
lake build QS.Lib.HorizonSectionCheck QS.Lib.HorizonSectionApply \
  QS.Lib.IndependentClockDimensionLocus QS.Proofs.IndependentClockDimension
```

The five [link checks](Link.lean) under `QS.IndependentClock.Horizon`
passed. `Fiber.Test.verified` had the same two axioms as above.
`Fiber.linear_section`, `Fiber.quadratic_sections`, `h1_section` and
`exclude` each listed exactly `propext`, `Classical.choice` and `Quot.sound`.

The separate print for `QS.IndependentClockDimension.proof` also listed
`sorryAx` on this worktree, which still has the inherited
[`Shell.Direction.cut_span` stub](../../lean-pressure/QS/Lib/ShellDirectionCut.lean#L45).
X251 resolved that obligation on swarm at `831aeff`. ORCH will check the
full closure of 27 with X251 at integration and retain the main JOBS
register. I ran no package audit or comparator.

## Proof route

Write `t = u−1`, `N = normal R x` and `E = errors R x` as in
[the patch](../../lean-pressure/QS/Lib/IndependentClockDimensionPatch.lean#L41).
The aim is to control the four deviations to first order and the two
profile quadratics times `y²` to second order on `t = 0`.

1. [Scale](../../lean-pressure/QS/Lib/HorizonSectionScale.lean),
   [Rows](../../lean-pressure/QS/Lib/HorizonSectionRows.lean) and
   [Flow](../../lean-pressure/QS/Lib/HorizonSectionFlow.lean) lift the
   actual lowered `L,B,DL,M·Z` equations and the thirteen moving
   coordinates. Powers of 24 and 25 allow integer arithmetic for
   `Δ = 14400δ`. No external coefficient table is used.
2. The shortcut is to compute the images of the successive derivatives
   in any quotient by the Leibniz rule. The derivation acts in the
   original ring. It need not preserve the section or either error ideal.
   [Iterate](../../lean-pressure/QS/Lib/HorizonSectionIterate.lean)
   fills the three triangular entries at each order.
   [Slots](../../lean-pressure/QS/Lib/HorizonSectionSlots.lean) uses
   `Y = y/3648` and subtracts the four linear shifts from
   [X153 L](../X153/lifts.md#family-h1). With `g = 1+v²`, the lift
   `j = -v(1+g/2+3g²/8)` works for both signs since `g³` vanishes.
3. [Projection](../../lean-pressure/QS/Lib/HorizonSectionProjection.lean)
   eliminates five columns from jets 0 through 7 by integer row
   combinations. The fifth uses the coefficient of `(w/24)·X₃·X₂₉`.
   Only nonzero integer multipliers of the conclusions are cancelled.
   The pressure profile may vanish. [Sound](../../lean-pressure/QS/Lib/HorizonSectionSound.lean)
   interprets the four linear and three quadratic tests. All linear
   terms involving inverse curvature, the first cosine, `c` or `w`
   must cancel in the full quadratic comparisons. This accounts for
   the extra phase column of [X165](../X165/norm.md) before specializing.
4. [Orders](../../lean-pressure/QS/Lib/HorizonSectionOrders.lean)
   first works modulo `E+(t)`, where `N² ≤ E`. The four corrected
   deviations then belong to `E+(t)`, so their products with any
   normal vanish modulo `EN+(t)`. In this second quotient only the
   coefficient of `Y²` can use the vanishing phase and inverse curvature.
   The three projected equations include the two required quadratics.
   [Apply](../../lean-pressure/QS/Lib/HorizonSectionApply.lean)
   returns to the original coordinates and verifies the orders `N` and
   `N²` before restriction, with errors `E+(y)` and `EN` respectively.
   X213's moving-section cancellation is unchanged.

## Scope and reuse

The [signed H1 test for 20](../X223/REVIEW.md#six-tests-on-the-signed-boundary)
requires the same cancellation for arbitrary inverse curvature. The
projection, jet semantics and two-ideal argument are over commutative
rings with the stated unit hypotheses. A signed realization of `System`
and `Orders` could use them before specializing parameters, then combine
the first two coprime quadratics by Bézout. It still needs its own
signed coordinate conversion, pressure remainder and ideal inclusions.
I made no claim for 20 and changed no part of it.

The third projected equation comes from the same check and is unneeded
for 27. For review, the main points are the compact row scaling, both
uses of the same seed, and the packed comparisons in
[Fiber.Test.verified](../../lean-pressure/QS/Lib/HorizonSectionCheck.lean).

## Source organization

No source file was divided for a byte limit or workstation memory.
The modules separate the row identities, jet evaluation, projection
and ideal arguments. One direct kernel check covers all eight jets and
both uses of the projection. Lean evaluates the defining expressions
directly, so no generated files or intermediate tables are required.
No size guard or local memory optimization was introduced. Frozen
files, witnesses, existing generators and the vacuum project are unchanged.
