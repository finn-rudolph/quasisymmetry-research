PAUSED pending ORCH job 33407643. The Lean sources are at
`3bb66662e717399a3845a6a2aff881f3a2fa9bd1`. No local runs remain.

## Status per statement

* [25](../../lean-pressure/QS/Proofs/ClockCurveExclusion_witness.lean),
  `QS.ClockCurveExclusion_witness.proof`. Written and application checked,
  pending the one closed check below.
* [28(b)](../../lean-pressure/QS/Proofs/ClockQuadraticExample.lean),
  `QS.ClockQuadraticExample.independent`. Same status. For X297 or ORCH,
  import `QS.Proofs.ClockQuadraticExample` and use
  `⟨first, QS.ClockQuadraticExample.independent⟩` in the witness of 28.
  The [application test](application.py) also checks the second conjunct
  against the frozen definition. The 28 stub is unchanged.
* [29](../../lean-pressure/QS/Proofs/PressureP6Rigidity_witness.lean),
  `QS.PressureP6Rigidity_witness.proof`. The P6 part uses X264's verified
  `QS.QuarticExample.helical`. The P5 part is a projection from 25,
  pending the same closed check.

No mathematical GAP, new or inherited named `sorry`, or proposed change
to the frozen statements. The only unverified step is the direct kernel
calculation [`QS.ClockQuadraticExample.rows`](../../lean-pressure/QS/Proofs/ClockQuadraticExampleChecks.lean).
ORCH submitted it on `72ba49a`. The check and all its inputs are unchanged.
The final two witness builds and unconditional axiom queries need its cache.
The [inbox](INBOX.md) requests a pause while ORCH monitors that job.

## Calculation index entry for 25, 28(b) and 29(b)

[The generator](../../lean-pressure/gen/clock_quadratic_example.py)
uses [X164's triangular solve](../X164/check5.py) and
[lift](../X164/slope.txt), expressed in the power basis of the positive
frequency t = n. Its [6,907-byte output](../../lean-pressure/QS/Data/ClockQuadraticExample.lean)
contains only the polynomial and input profiles. ORCH registered the
[digest and command](REGISTER.md) at `7d2270f`. The
[direct check](../../lean-pressure/QS/Lib/ClockQuadraticExample.lean)
reconstructs the shape from degree one through four, including the
free displacement at every step. It checks every terminal column. The
[reduction proof](../../lean-pressure/QS/Proofs/ClockQuadraticExampleSound.lean)
uses the two reciprocal guards and z² = 2A − k² − k⁻² with z = −Dk/n,
then X264's `Scaled.check` at t. Each substitution of z² preserves the
value, regardless of the number of passes. The
[input proof](../../lean-pressure/QS/Proofs/ClockQuadraticExampleInputs.lean)
identifies the real sources and specializes every slot. No intermediate
shape, row or polynomial-division tables are generated.

## Argument and reuse

* The [root proof](../../lean-pressure/QS/Proofs/ClockQuadraticExampleRoot.lean)
  uses a sign change on [689/1000, 690/1000] and monomial bounds to prove
  A > 1, V > 0 and pp2 < 0. No resultant, uniqueness or root count is needed in Lean.
* Use X264's geometry and `Lower.input_ok` on the conic without modes
  for the geometric slots. Its `Given` has no P5 hypothesis, both here
  and at X254pair `6a1dd4d`. Its particularity hypothesis rules out
  applying the particular row formulas to the forced data. Instead,
  rebuild all sources with `PressureQuartic.QInsOk` including
  (a₂₂,b₂₂) = (−V k z,V(k²−A)). Choosing I₆ = V uses a free slot of the
  existing chart. I₆ does not enter P5. No X254pair interface changes
  are needed.
* The [geometry](../../lean-pressure/QS/Proofs/ClockQuadraticExampleGeometry.lean)
  uses the conic orbit to prove transport and positive amplitude even
  where Dk = 0. The turn at zero is proved explicitly. X264's
  `activate_P5` inserts both unit quartics. The support rule holds
  for (p,h) = (1,2), with both shear jets zero. Analyticity follows
  from positive K and the analytic elementary functions.
* The [clock proof](../../lean-pressure/QS/Proofs/ClockQuadraticExampleClocks.lean)
  uses k² = A + b₂₂/V and `ActiveClock.modes_mem` to avoid re-expanding
  the cosine. At every center the Taylor series of k² belongs to the
  arclength clock field. The common-power lemma gives ξ² = u there,
  hence inclusion in the pair clock field. The [shared witness](../../lean-pressure/QS/Proofs/ClockQuadraticExample.lean)
  has algebraicity over both fields everywhere and Gc = 0 everywhere.

## Verification so far

With `LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock`
before each local Lean command, the following passed on the Lean sources
at `3bb6666`.

```sh
swarm/sw lean-pressure X296 lake build QS.Proofs.ClockQuadraticExampleInputs \
  QS.Proofs.ClockQuadraticExampleClocks QS.Proofs.QuarticExampleHelix \
  QS.Tests.ClockInterfaces QS.Tests.IndependentClockInterfaces QS.Tests.PressureP6Interfaces \
  QS.Tests.PressureInterfaces QS.Tests.PressureInputControls QS.Tests.PressureQuarticControls \
  QS.Tests.PressureRowModelControls
swarm/sw run X296 swarm/X296/application.py
swarm/sw lean-pressure X296 lake lean scratch/X296application.lean
cp swarm/X296/controls.lean lean-pressure/scratch/X296controls.lean
swarm/sw lean-pressure X296 lake lean scratch/X296controls.lean
swarm/sw run X296 lean-pressure/gen/clock_quadratic_example.py
swarm/sw run X296 -c 'import sys; sys.path.insert(0,"lean-pressure/gen"); import clock_quadratic_example as ex; ex.conics.COMPARE=True; assert ex.OUT.read_text()==ex.render()'
```

[The conditional audit](application.txt) gives only `propext` for the
inverse and the three permitted axioms for the other eight queries.
Its four final theorems take exactly `QS.ClockQuadraticExample.check = true`
as an extra premise. [Controls](controls.lean) include degree two,
a mutated inverse, a single z term, a carry, absent tables and zero scale.
The generator reproduced the registered input and the internal Q5 comparison
of shapes and rows passed. The application harness initially lacked a
public import for its extra premise, fixed before this run.

## Completion on return

With job 33407643's matching cache, in a private checkout of `3bb6666`
from lean-pressure/ run

```sh
lake build QS.Proofs.ClockCurveExclusion_witness QS.Proofs.PressureP6Rigidity_witness \
  QS.Proofs.ClockQuadraticExample
mkdir -p scratch
cp ../swarm/X296/audit.lean scratch/X296audit.lean
lake lean scratch/X296audit.lean
```

Use the shared lock and lane wrapper on the workstation. Expect only
`propext` for both kernel calculations and the standard three axioms
elsewhere. The local sandbox makes the worktree Git index read-only
for `swarm/sw sync X296`. Named Git commits succeeded directly, and
the sync wrapper was run after committing. ORCH follows the
[restart instructions](../ORCH/WORKING_MEM.md), including the current
user decisions, repository rules and full [Lean](../../lean/README.md)
and [pressure](../../lean-pressure/README.md) guides at session start
and after compaction.
