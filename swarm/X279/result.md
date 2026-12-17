# X279 · Both second-pair windows of 28

**Proved in Lean, internally checked at `b590150`.** The root
`QS.IndependentClockExclusion.proof` now has only the three permitted
axioms on this branch, which includes X277 and 27. No new or inherited
open obligations remain in the root. No GAPs or proposed changes to
frozen statements. No new certificates or generated data.

| Assigned theorem in [Projection](../../lean-pressure/QS/Proofs/IndependentClockExclusionProjection.lean) | Result |
| --- | --- |
| `Site.half_window` | Proved from the actual series, including both M sources. |
| `Site.full_window` | Proved with arbitrary order-one log constants and the second derivative divided by two. |

## Argument and shortcuts

Use X260's chart once per invocation with its given orientation and
inclusion of ℂ. Write α = i/e, s = n/b for ramified Z degree and clock
order. A is the growing amplitude, B its opposite. Write N for the
nonzero clock normalization. The implementation uses X165's Q,C,M
through the integer factors 3,24,12.

1. [Rows](../../lean-pressure/QS/Lib/ClockSquareRows.lean) and
   [Source](../../lean-pressure/QS/Lib/ClockSquareSource.lean)
   keep the entire second pair from `Fibre.second_source`. With the
   first pair absent, the other terms are free and the row support
   excludes cubic modes from all three rows. `ReadAt.reduce` uses X = 1
   in these free terms only after proving that H and X−1 vanish against
   all admissible multipliers. The growing M terms of interest are
   −24NA Z²(X−1)(1+U) and −96A Z³t T. The remaining growing terms carry
   Z⁴t² or Z⁶t⁴ and the opposite terms have at least four clock powers.
2. [Cut](../../lean-pressure/QS/Lib/ClockSquareCut.lean) and
   [Linear](../../lean-pressure/QS/Lib/ClockSquareLinear.lean)
   provide linear probes, including all jet recurrences. The speed
   pivot is S−3, where S = s+(R−1)α. At Z³t the spin jet multiplier
   S−R is −1 at half speed and 0 at full speed. In both cases the log
   derivative must be added. The C equation has forcing 12A at log
   derivative zero.
3. [Half](../../lean-pressure/QS/Lib/ClockSquareHalf.lean) shortens
   [X165 §2](../X165/second.md#2-bounded-speed-and-the-three-lower-speeds).
   A subunit factor satisfies s ≥ 1/2, α < 1 and α = 0 at equality.
   Its complement at Z⁶t² would require s ≤ 3/2 and α > 5.
   At s = 1, α > 3, products miss and Riccati, Q, C have nonzero
   pivots because S < 0. This first exclusion also rules out products
   at s = 3/2, α > 3, where an order-one factor could meet order 1/2.
   The same linear comparison now works throughout s ≤ 3/2, α > 3.
   This suffices in place of the full 3s−α induction.
4. [Band](../../lean-pressure/QS/Lib/ClockSquareBand.lean) and
   [Spin](../../lean-pressure/QS/Lib/ClockSquareSpin.lean) use
   [X277's shortcut](../X277/NOTES.md) at full speed. There are no
   subunit terms, so only 1+1 can enter a product of deviations at
   order two. The borderline source is safe because X−1 vanishes
   through order one. No exclusion inside (1,2) is needed. The C
   equation at positive log derivatives everywhere and at all log
   derivatives above α = 3 bounds the log degree by one and the slope's
   Z degree by three. It leaves the log constant arbitrary. Q only
   needs to kill order-one speed at α ≥ 3.
5. [Product](../../lean-pressure/QS/Lib/ClockSquareProduct.lean)
   reads the actual Z, log and Hahn products. Only two Z³t factors
   survive at the selected log degree, with two slopes and a factor
   of 2 at full speed. [Motion](../../lean-pressure/QS/Lib/ClockSquareMotion.lean)
   reads Riccati at Z⁴t² and Z⁶t². At the latter, X vanishes in
   the required log degrees. The speed rate is −1 or 2. In
   [Read](../../lean-pressure/QS/Lib/ClockSquareRead.lean), H times a free
   multiplier needs only Z⁵t of that multiplier. The earlier bounds
   make this vanish at the required log derivatives, including for
   the higher jets.
6. [Application](../../lean-pressure/QS/Lib/ClockSquareApplication.lean)
   uses X260's independent T², TV, TW, V² variations with V,W the
   first two spin jets. Only slots 3 and 4 of the profile environment
   enter the comparisons, through d₀−3j b₁₁. The high Q equation needs
   only the spin bound. The top Q and M equations also use the speed
   bound. They require no prior bound on the Z⁴t² tilt. With v = −2A
   and y the tilt coefficient, the two integer M equations after Q are
   24v²−36NAy−96Av = 0 with Ny = v, and −48v²−24NAy = 0 with Ny = −v.
   The existing `Square.Response` consumers give the contradictions
   30A² = 0 and −20A² = 0 after division by 12.

## Targeted checks

Both commands passed on `b590150`. All 28 queries gave exactly
`propext`, `Classical.choice`, `Quot.sound`. The unused `ha` warning
in the inherited `second_column` persists. The pressure guide assigns
the combined audit and final comparator to ORCH.

```sh
SW_MEM_GB=5 swarm/sw lean-pressure X279 lake build QS.Proofs.IndependentClockExclusion QS.Tests.IndependentClockInterfaces
SW_MEM_GB=5 swarm/sw lean-pressure X279 lake lean scratch/X279.lean
```

The sandbox made the Git index read-only for the sync wrapper.
Its escalation request failed without a reason. I committed the named
files with Git and invoked `swarm/sw sync X279` at each status update.

The axiom check uses `lean-pressure/scratch/X279.lean` as follows.

```lean
module

import QS.Lib.ClockSquareApplication
import QS.Proofs.IndependentClockExclusionProjection
import QS.Proofs.IndependentClockDimension
import QS.Proofs.IndependentClockExclusion

namespace QS.ClockExclusion

#print axioms ClockSquare.ReadAt.reduce
#print axioms ClockSquare.Data.sources
#print axioms ClockSquare.Linear.spin
#print axioms ClockSquare.Data.half_high
#print axioms ClockSquare.Data.band
#print axioms ClockSquare.Data.spin_eq
#print axioms ClockSquare.Data.full_bound
#print axioms ClockSquare.Data.rays
#print axioms ClockSquare.Ray.read
#print axioms ClockSquare.Data.speed_motion
#print axioms ClockSquare.Data.tilt_eq
#print axioms ClockSquare.Data.tilt_six
#print axioms ClockSquare.Data.test
#print axioms ClockSquare.Data.source_read
#print axioms ClockSquare.Data.raw
#print axioms ClockSquare.Data.high
#print axioms ClockSquare.Data.top
#print axioms ClockSquare.Data.logs
#print axioms ClockSquare.response
#print axioms Site.half_window
#print axioms Site.full_window
#print axioms Site.half_square
#print axioms Site.full_square
#print axioms Site.ChartAt.first
#print axioms Site.ChartAt.second
#print axioms Site.Slow.impossible
#print axioms QS.IndependentClockDimension.proof
#print axioms QS.IndependentClockExclusion.proof

end QS.ClockExclusion
```
