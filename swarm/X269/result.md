# X269 · First two columns of 28

**Both assigned statements proved in Lean, internally checked at `fb9ed43`.**
The [shared file](../../lean-pressure/QS/Proofs/IndependentClockExclusionProjection.lean)
has only the new import and the two proof bodies changed. There are no new
admissions, mathematical GAPs, proposed statement changes or generated data.

| Statement | Result |
| --- | --- |
| `Site.first_column` | Proved. The Z²t and free Zt equations use one chart and one inclusion of ℂ. |
| `Site.second_column` | Proved. The Z³t column works even with the first pair present. |

**28 remains open.** The inherited `opposite_window`, `half_window` and
`full_window` still need the order-two comparisons. They are outside this
lane. The root also imports 27, whose inherited `Horizon.h1_section` is
open in [this checkout](../../lean-pressure/QS/Lib/IndependentClockDimensionLocus.lean).
Neither proved column depends on any of these admissions.

## Argument

Use [X260's chart](../X260/result.md#entry-point) and
[X214's three columns](../X214/slow.md#1-and-2--first-and-second-columns).
Write R and T for the limiting speed and spin in the coefficient field.
Keep the integer multipliers 3, 24, 12, 360 until the last row operations.

1. [Face](../../lean-pressure/QS/Lib/ClockColumnFace.lean) factors the powers
   of jn out of the full unforced faces using Station's phase and weight
   checks. [Read](../../lean-pressure/QS/Lib/ClockColumnRead.lean) shows
   that a coefficient where no product of deviations contributes can be
   computed by an ordinary one-variable first variation.
   [Table](../../lean-pressure/QS/Lib/ClockColumnTable.lean) and
   [Point](../../lean-pressure/QS/Lib/ClockColumnPoint.lean) use this
   with the actual chart and **independent** jet variations. In particular
   the X slot can vary in the free equation. At half speed two terms of
   clock order 1/2 can only meet in Z degree zero, outside these probes.
2. [Direct](../../lean-pressure/QS/Lib/ClockColumnDirect.lean) checks the
   three filters on the frozen input polynomials. The kernel checks here
   and in Table use existing substitution, carry and normalization lemmas.
   No external symbolic output is trusted. [Raw](../../lean-pressure/QS/Lib/ClockColumnRaw.lean)
   and [Source](../../lean-pressure/QS/Lib/ClockColumnSource.lean)
   specialize the paid slots. Both cubic oscillator slots stay arbitrary
   in these identities. The **profile** combination F stays in the free
   source and is eliminated by `Given.mRem` at full speed.
3. [Border](../../lean-pressure/QS/Lib/ClockColumnBorder.lean) restores the
   tilt responses from the H and H² terms. For example, at full speed
   the second M and N entries are −96T−48T and 672T+192T. Dividing by 12
   and 360 gives −12T and 12T/5. [Equation](../../lean-pressure/QS/Lib/ClockColumnEquation.lean)
   adds all terms on the same chart. Each source occurs at log derivative zero only.
4. [Motion](../../lean-pressure/QS/Lib/ClockColumnMotion.lean) gives the
   finite log tails and every jet recurrence with rate 1+(R−1)α and
   the next log derivative. This includes the negative rate −1/8 at
   R = 7/16, α = 2. [Top](../../lean-pressure/QS/Lib/ClockColumnTop.lean)
   uses those recurrences at the last surviving log degree. It divides
   by the growing amplitude, or by 1/n for the free equation. The
   expansion accounts for the extra tilt motion in dimension three.
   The same proof applies to the dimension-two chart.
5. [Lower](../../lean-pressure/QS/Lib/ClockColumnLower.lean) and
   [Short](../../lean-pressure/QS/Lib/ClockColumnShort.lean) recover
   X260's indicial matrix and eliminate r with the indicated multiples
   of Q. At zero spin, Q and M do not see any spin variation. The proof
   uses a log bound on speed alone. [Full](../../lean-pressure/QS/Lib/ClockColumnFull.lean)
   verifies all four rows at R = 1 by reversing the M′, J transformation.
   This computes the free M′ component explicitly. [Application](../../lean-pressure/QS/Lib/ClockColumnApplication.lean)
   returns the required `FirstTest` and `SecondTest` over the same field,
   with j fixed by the prescribed place.

The main simplification is to read all three degrees with both pairs
present. At clock order one, the direct and borderline first-pair terms
have Z degree two, the corresponding second-pair terms degree three.
This makes the absence assumption `ha` unused in `second_column`
(Lean warns about this). I preserved its signature. The later square
test still has its own absence hypothesis.

## For the three window proofs

Import `QS.Lib.ClockColumnEquation` and open `QS.ClockExclusion.Column`.
The [notes](NOTES.md) give the signatures used by the consumers.

* For any order, `face c Station.q_check` and the C,M,N versions express
  the **whole series** in the normalized slots of `Station.change`.
  These are precisely the inputs of `Square.qRow` and its companions.
* For a log derivative at any `Support.Probe`, `read` needs only `Line`
  on `Station.used` slots. This can take the test inputs in `Resonance.row`
  once the opposite window supplies its support and jet equations.
* For clock order one in positive Z degree use `variation` for the
  unforced derivatives. At Z³t use `Modes.equation` directly for the
  second source. `Modes.logs` in `QS.Lib.ClockColumnMotion` adds all
  jet recurrences through the ones used by N. Neither a highest log
  condition nor a bound on the spin variation is needed at this step.

## Targeted checks

Both commands passed on the Lean files at `fb9ed43` in the assigned
4 GB scope. The first built the affected root and interface tests.
In the second, the first 22 axiom queries below returned only
`propext`, `Classical.choice`, `Quot.sound` or a subset. The last six
also returned `sorryAx`, as expected for the inherited obligations.
The pressure guide reserves the combined audit and comparator for ORCH.

```sh
SW_MEM_GB=4 swarm/sw lean-pressure X269 lake build QS.Proofs.IndependentClockExclusion QS.Tests.IndependentClockInterfaces
SW_MEM_GB=4 swarm/sw lean-pressure X269 lake lean scratch/X269.lean
```

The sync wrapper reported a read-only Git index. I committed the named
files directly with Git and ran the wrapper at each status update.

The second command uses this `lean-pressure/scratch/X269.lean`.

```lean
module

import QS.Lib.ClockColumnApplication
import QS.Proofs.IndependentClockExclusionProjection
import QS.Proofs.IndependentClockDimension
import QS.Proofs.IndependentClockExclusion

namespace QS.ClockExclusion

open Site Support

variable {u : Site} {ep : u.EndPoint}

theorem test_same_chart {A B P Q : ℂ} (h : Site.ChartAt ep)
    (h₁ : u.Polar ep.rev 1 A B) (h₂ : u.Polar ep.rev 2 P Q) :
    Corner.FirstTest ep.speed ep.spin (u.d₀-3*orientation ep.rev*u.B₁₁) ∧
    Corner.SecondTest ep.speed ep.spin := by
  obtain ⟨_,_,_,_,_,_,_,_,g⟩ := Support.charts h.place h.speeds h.rank
  exact ⟨Column.first_test g h₁, Column.second_test g h₂⟩

#print axioms test_same_chart
#print axioms Column.face
#print axioms Column.read
#print axioms Column.variation
#print axioms Column.Modes.direct
#print axioms Column.Modes.sources
#print axioms Column.Modes.border_m
#print axioms Column.Modes.border_n
#print axioms Column.Modes.equation
#print axioms Column.Modes.logs
#print axioms Column.Logs.top
#print axioms Column.Logs.speed_only
#print axioms Column.Logs.zero_first
#print axioms Column.Logs.thirdsFirst
#print axioms Column.Logs.thirdsSecond
#print axioms Column.Logs.lastFirst
#print axioms Column.Logs.lastSecond
#print axioms Column.Logs.full
#print axioms Column.first_test
#print axioms Column.second_test
#print axioms Site.first_column
#print axioms Site.second_column
#print axioms Site.opposite_window
#print axioms Site.half_window
#print axioms Site.full_window
#print axioms Site.Slow.impossible
#print axioms QS.IndependentClockDimension.proof
#print axioms QS.IndependentClockExclusion.proof

end QS.ClockExclusion
```
