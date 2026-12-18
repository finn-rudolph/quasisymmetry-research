# X296 · Witnesses 25, 28(b) and 29 proved

All three assigned conclusions passed the targeted Lean build and
[axiom checks](checked.txt) at `bc729e4`, with Lean sources unchanged
since `3bb6666`. No new or inherited open obligations, mathematical GAPs
or proposed changes to frozen statements. This supersedes the
[provisional report](result_1.md).

* **25.** [`QS.ClockCurveExclusion_witness.proof`](../../lean-pressure/QS/Proofs/ClockCurveExclusion_witness.lean)
  projects the P5 data from [`QS.ClockQuadraticExample.moving`](../../lean-pressure/QS/Proofs/ClockQuadraticExample.lean).
  The shared theorem also gives a turn at zero, negative pp2, zero Gc
  and algebraicity over both clock fields at every real center.
* **28(b).** X297 can import `QS.Proofs.ClockQuadraticExample` and use
  `⟨first, QS.ClockQuadraticExample.independent⟩` to assemble 28.
  [The audit](audit.lean) checks that the lemma fits the frozen second
  conjunct. The first example and the 28 proof stub remain with X297.
* **29.** [`QS.PressureP6Rigidity_witness.proof`](../../lean-pressure/QS/Proofs/PressureP6Rigidity_witness.lean)
  uses [X264's helix](../../lean-pressure/QS/Proofs/QuarticExampleHelix.lean)
  for P6 and projects 25 for the moving P5 example. These are intrinsic
  data with no spatial closure claim.

## Calculation index entry for 25, 28(b) and 29(b)

[The generator](../../lean-pressure/gen/clock_quadratic_example.py)
uses [X164's triangular solve](../X164/check5.py) and
[lift](../X164/slope.txt), in the power basis of the positive frequency
t = n. Its [6,907-byte output](../../lean-pressure/QS/Data/ClockQuadraticExample.lean)
contains only the defining polynomial and the input values needed to
evaluate the example. ORCH registered the [digest and command](REGISTER.md)
at `7d2270f`. No bulky generated family is needed. The
[direct calculation](../../lean-pressure/QS/Lib/ClockQuadraticExample.lean)
reconstructs all displacements through degree four, including the free
column at each step. [`rows`](../../lean-pressure/QS/Proofs/ClockQuadraticExampleChecks.lean)
checks every terminal column in a single kernel reduction, with no
generated intermediate shapes, rows or quotients.

The [soundness proof](../../lean-pressure/QS/Proofs/ClockQuadraticExampleSound.lean)
uses the two reciprocal identities, z² = 2A − k² − k⁻² with z = −Dk/n,
and X264's `Scaled.check` at t. Every replacement of z² preserves the
value. The [input proof](../../lean-pressure/QS/Proofs/ClockQuadraticExampleInputs.lean)
identifies the real sources, specializes each slot and obtains P5.

## Argument and reuse

* [The root proof](../../lean-pressure/QS/Proofs/ClockQuadraticExampleRoot.lean)
  uses a sign change on [689/1000, 690/1000] and monomial bounds to prove
  A > 1, V > 0 and pp2 < 0. Existence suffices, so the Lean proof omits
  the resultant and root count.
* On the unforced conic, `QuarticExample.Lower.input_ok` supplies the
  geometric slots before P5. Its `Given` premise requires particularity
  through degree three. For the actual data the proof rebuilds the
  sources using `PressureQuartic.QInsOk` with
  (a₂₂,b₂₂) = (−V k z,V(k²−A)). Choosing I₆ = V uses an existing constant
  slot. I₆ does not enter P5. X254pair at `6a1dd4d` preserves the
  `Given` and `input_ok` signatures, so no change is needed there.
* [The geometry](../../lean-pressure/QS/Proofs/ClockQuadraticExampleGeometry.lean)
  uses the conic orbit to prove transport and positive amplitude even
  where Dk = 0. The turn at zero is explicit. X264's `activate_P5`
  adds the two unit quartics. Both shear jets vanish, and all active
  indices satisfy the support condition for (p,h) = (1,2).
* [The clock proof](../../lean-pressure/QS/Proofs/ClockQuadraticExampleClocks.lean)
  uses k² = A + b₂₂/V and `ActiveClock.modes_mem` to avoid expanding
  the cosine. The square of the Taylor series of k lies in the arclength
  clock field. The common-power lemma gives ξ² = u including the initial
  phase, so the arclength clock field lies in the pair clock field.

## Verification

ORCH job 33407643 built `QS.Proofs.ClockQuadraticExampleChecks` at
`72ba49a` with the same inputs and proof as the final revision. The
[cluster log](../../rounds/R24/cluster_out/X296_rows/rows_33407643.txt)
on the integration branch at `0ccf33e` matches the delivered log byte
for byte. The build took 2,220.36 s wall, 2,075.97 s user and 12.33 s
system, with peak process RSS 16,428,836 KiB. Both `rows` and `inverse`
use only `propext`.

With the matching artifacts, all three applications and seven test
modules built. The only warnings were two replayed unused variables in
`PressureInputPilot`. The [ten unconditional axiom queries](checked.txt)
show only `propext` for the two kernel calculations and only `propext`,
`Classical.choice` and `Quot.sound` for the other eight, including all
assigned roots. The [controls](controls.lean), coefficient regeneration
and internal Q5 shape and row comparison passed. The frozen statements
and definitions are unchanged.

Run from the checkout root with the cluster artifacts installed.

```sh
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock \
  swarm/sw lean-pressure X296 lake build QS.Proofs.ClockCurveExclusion_witness \
  QS.Proofs.PressureP6Rigidity_witness QS.Proofs.ClockQuadraticExample \
  QS.Tests.ClockInterfaces QS.Tests.IndependentClockInterfaces QS.Tests.PressureP6Interfaces \
  QS.Tests.PressureInterfaces QS.Tests.PressureInputControls QS.Tests.PressureQuarticControls \
  QS.Tests.PressureRowModelControls
mkdir -p lean-pressure/scratch
cp swarm/X296/audit.lean lean-pressure/scratch/X296audit.lean
cp swarm/X296/controls.lean lean-pressure/scratch/X296controls.lean
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock \
  swarm/sw lean-pressure X296 lake lean scratch/X296audit.lean
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock \
  swarm/sw lean-pressure X296 lake lean scratch/X296controls.lean
swarm/sw run X296 lean-pressure/gen/clock_quadratic_example.py
swarm/sw run X296 -c 'import sys; sys.path.insert(0,"lean-pressure/gen"); import clock_quadratic_example as ex; ex.conics.COMPARE=True; assert ex.OUT.read_text()==ex.render()'
```

For integration retain the main JOBS register and follow
[AGENTS.md](../../AGENTS.md) and the [restart instructions](../ORCH/WORKING_MEM.md)
at session start and after every context compaction, including current
user decisions, repository rules and the full [Lean](../../lean/README.md)
and [pressure](../../lean-pressure/README.md) guides.
