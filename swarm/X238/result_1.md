# X238 · PAUSED for cluster verification

**Statement 27, `QS.IndependentClock.Horizon.h1_section`**. The proof is
written at `eb1cfa2` in [IndependentClockDimensionLocus](../../lean-pressure/QS/Lib/IndependentClockDimensionLocus.lean#L44).
The unconditional theorem remains unverified. There is no new `sorry`.
The outstanding check is [Fiber.Test.verified](../../lean-pressure/QS/Lib/HorizonSectionCheck.lean),
the closed proposition `Test.verify = true` by `decide +kernel`. Both
orders and their assembly passed locally with this equality as a premise.
ORCH requested a pause at 11:11 on Dec 16 while it manages the cluster jobs.

## Verification and handoff

* The cached targeted builds of `QS.Lib.HorizonSectionProjection` and
  `QS.Lib.HorizonSectionApply` passed through
  `SW_MEM_GB=5 LEAN_NUM_THREADS=1 swarm/sw lean-pressure X238 lake build`.
  This includes the checks of the lowered polar rows. I also ran
  `lake lean` through the same wrapper on a private copy of the beginning
  of the locus file through `h1_section`, removing the Check import and
  replacing the two uses of `Fiber.Test.verified` by an explicit argument
  `ht : Fiber.Test.verify = true`. The axiom prints for that conditional
  theorem, `Fiber.linear_section`, `Fiber.quadratic_sections`,
  `Fiber.residual_zero` and `Fiber.system` each listed only `propext`,
  `Classical.choice` and `Quot.sound`.
* [Cluster instructions](cluster/README.md) give the pinned commands and
  roots. ORCH submitted `X238/jets` as 33273062 on `2fb66ca`. No outcome
  was posted at handoff. On success reuse the cache for the registered
  `X238/link` request at `eb1cfa2`. [Axioms.lean](Axioms.lean) and
  [Link.lean](Link.lean) cover the numerical proof, consumers, actual
  `h1_section`, `Horizon.exclude` and `QS.IndependentClockDimension.proof`.
  An interrupted run leaves the calculation open. If the Boolean is
  false, inspect the four `linear` and three `projected` checks in order.
* This worktree still contains the inherited `Shell.Direction.cut_span`
  stub from before X251. The final statement root may therefore report
  `sorryAx` here. X251 is on swarm at `831aeff`. Verify that root again
  with X251 at integration and retain the main JOBS register. No package
  audit or comparator was run by this lane.

## Proof route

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

No mathematical GAP found. No frozen statement change proposed.
The third projected equation is checked by the same Boolean and is
unneeded for 27. A fresh review should check the compact row scaling,
the two uses of the same seed and the interpretation of the packed
comparisons, together with the pending cluster output.
