# X277 · Opposite polarization at clock order two in 28

**Proved in Lean, internally checked at `753e694`.**
[`QS.ClockExclusion.Site.opposite_window`](../../lean-pressure/QS/Proofs/IndependentClockExclusionProjection.lean)
now yields `Resonance.Test (e.spin*u.N*B)`. The axiom checks for it,
`Site.opposite_column` and `Site.ChartAt.first` are clean. No new
admissions, mathematical GAPs, frozen statement changes or data files.

**28 remains open in this checkout.** The inherited `Site.half_window`
and `Site.full_window` concern the second pair and belong to X279.
The shared file has only the extra import and assigned proof body changed.

## Argument and shortcut

Use [X260's chart](../X260/result.md#entry-point) once, retaining the
specified fibre and watch and the same inclusion of ℂ. Write α = i/e
and s = n/b for the ramified Z degree and clock order. All comparisons
are made on the actual series, with log derivatives at zero.

1. [Probe](../../lean-pressure/QS/Lib/ClockOppositeProbe.lean) reads
   the rows up to α = 1 away from H = Zt. Any explicit H power at least
   two is beyond the requested Z degree, regardless of clock poles.
   A free H-linear term vanishes by the product test. The first pair
   remains in M and N. The same test gives the homogeneous tilt recurrence.
2. [Support](../../lean-pressure/QS/Lib/ClockOppositeSupport.lean)
   shortens [X214 §3](../X214/slow.md#3--opposite-polarization).
   Below one only 3/5 can occur. To reach two it needs 7/5.
   Exclude 7/5 for α ≤ 1 and order one for **every** α < 1.
   Both are linear comparisons by this same subunit bound. Apply the
   tilt pivot and the Q,C determinant with [X269's Taylor formulas](../../lean-pressure/QS/Lib/ClockColumnTable.lean)
   by descent on log degree. This avoids computing the whole semigroup.
   Merely knowing the two degree-one factors have positive Z degrees
   would not suffice with ramification. Here each needs α ≥ 1.
3. [Source](../../lean-pressure/QS/Lib/ClockOppositeSource.lean)
   shows that Riccati kills every positive log derivative of tilt
   at order two in the selected range. At α = 0 there is no oscillator
   source. At α = 1 the paid first pair is
   `(X−1)A + (X+1)Bt²` at Z degree zero. The first comparison supplies
   the vanishing tilt in `Full.pair`, leaving 2B only at log derivative
   zero. The factors in M and N are −2T and 2T at speed one. Removing
   the common powers of jn gives +24w and −96w for w = T n B.
4. [Jets](../../lean-pressure/QS/Lib/ClockOppositeJets.lean) keeps
   the log shift in every jet, using multiplier 2 for speed and 1
   for spin. For v = T δT and L = v′/3, the next speed derivative
   equals 2L under precisely the comparison hypothesis. The three
   spin jets divided by T have corrections −3L, −4L and −7L.
   [Read](../../lean-pressure/QS/Lib/ClockOppositeRead.lean)
   uses the profile values 5/2, 26/3 + 3jB₁₁ and 17/2 to restore
   slots 27, 28 and 37. The same profile environment and T work for
   both comparisons.
5. [Application](../../lean-pressure/QS/Lib/ClockOppositeApplication.lean)
   builds `Resonance.Raw` from all four rows. Finite tails come from
   `Expansion.support`. The two invocations of `Full.levels` give
   the unconditional first response and the conditional second response.

The support shortcut for the full-speed zero-spin case was recorded
early in [NOTES](NOTES.md) for ORCH. There is no subunit term there,
so only 1+1 needs consideration in a product at order two.

## Checks

Both commands passed on the committed Lean revision. The first 22
queries below returned exactly `propext`, `Classical.choice` and
`Quot.sound`. The last four also returned `sorryAx`, as expected
for the two inherited windows and their consumers. The pressure guide
reserves the combined audit and comparator for ORCH.

```sh
SW_MEM_GB=5 swarm/sw lean-pressure X277 lake build QS.Proofs.IndependentClockExclusion QS.Tests.IndependentClockInterfaces
SW_MEM_GB=5 swarm/sw lean-pressure X277 lake lean scratch/X277.lean
```

The second command uses this `lean-pressure/scratch/X277.lean`.

```lean
module

import QS.Lib.ClockOppositeApplication
import QS.Proofs.IndependentClockExclusionProjection
import QS.Proofs.IndependentClockDimension
import QS.Proofs.IndependentClockExclusion

namespace QS.ClockExclusion

#print axioms Opposite.Low.jet
#print axioms Opposite.Low.tilt
#print axioms Opposite.Low.row
#print axioms Opposite.Low.qc
#print axioms Opposite.Full.coarse
#print axioms Opposite.Full.early
#print axioms Opposite.Full.low
#print axioms Opposite.Full.tilt
#print axioms Opposite.Full.pair
#print axioms Opposite.Sources.zero
#print axioms Opposite.Full.sources
#print axioms Opposite.Full.jets
#print axioms Opposite.Jets.level
#print axioms Opposite.Full.profiles
#print axioms Opposite.Full.line
#print axioms Opposite.Full.raw
#print axioms Opposite.Full.levels
#print axioms Opposite.Full.response
#print axioms Site.opposite_window
#print axioms Site.opposite_column
#print axioms Site.ChartAt.first
#print axioms QS.IndependentClockDimension.proof
#print axioms Site.half_window
#print axioms Site.full_window
#print axioms Site.Slow.impossible
#print axioms QS.IndependentClockExclusion.proof

end QS.ClockExclusion
```
