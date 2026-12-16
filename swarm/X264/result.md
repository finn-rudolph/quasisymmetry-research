# X264 · Both witnesses for 23 proved

[`QS.QuarticRigidity_witness.proof`](../../lean-pressure/QS/Proofs/QuarticRigidity_witness.lean)
proves both clauses of the [frozen statement](../../lean-pressure/QS/Statements/QuarticRigidity_witness.lean).
The [axiom check](checked.txt) reports only `propext`, `Classical.choice`
and `Quot.sound`. No new or inherited `sorry` obligations, mathematical
gaps or proposed changes to frozen statements. Other witness files and
the main JOBS register are untouched.

## Argument and reuse

All names below are in `QS.QuarticExample`. The [audit](audit.lean)
checks the projections to the first clauses of 26, 29 and 22.

* **23(a), 26(a), 29(a).** Import
  [`QS.Proofs.QuarticExampleHelix`](../../lean-pressure/QS/Proofs/QuarticExampleHelix.lean)
  and use `helical`. It includes compatibility, particular modes through
  four and the P6 equations. At [X87's constants](../X87/helix.txt), the
  recurrence runs over rational scalars. `terminals` checks the whole
  terminal polynomial at each of degrees 2 through 5 directly from the
  inputs. `inputs_ok` and `rep_row` identify its coefficients with the
  frozen rows. The Riccati equation holds by evaluation.
* **22(a) and the input to 23(b).** Import
  [`QS.Proofs.QuarticExampleMoving`](../../lean-pressure/QS/Proofs/QuarticExampleMoving.lean)
  and use `fullSpeed`. It gives particular modes through four, $n<0$,
  $\mathrm{pp}=0$, $\mathrm{pp2}<0$ and $j_2j_4\ne0$. The
  [generator](../../lean-pressure/gen/quartic_example.py) changes the
  [X164](../X164/slope.txt) power basis from $A^2$ to $t^4$ with $t=-n$
  and uses [X87's profiles](../X87/controls.py). The
  [root proof](../../lean-pressure/QS/Proofs/QuarticExampleRoot.lean)
  uses the intermediate value theorem and monomial bounds on
  $[531/1000,532/1000]$. This selects the negative frequency directly
  and needs no root count.
* **P5 sufficiency.** The obstruction's `Quartic.ConicInput` already
  assumes P5. [`Lower.lower`](../../lean-pressure/QS/Proofs/QuarticExampleLower.lean)
  recovers its six full-speed formulas from regularity, particular modes
  through three and the conic alone. This reuses the checked recurrence
  and basis change without circular reasoning. [`rows`](../../lean-pressure/QS/Proofs/QuarticExampleRows.lean)
  substitutes all profiles in the six numerators with $K,\eta$ free.
  The [checker](../../lean-pressure/QS/Lib/QuarticExampleSubstitution.lean)
  clears denominators and cancels lowest powers using the nonzero constant
  term of the root polynomial. `assignment` verifies every slot, including
  the inverse. `vanish` cancels $2160K^{10}$ using $K>0$.
* **23(b).** [`activate`](../../lean-pressure/QS/Proofs/QuarticExampleModes.lean)
  inserts both unit quartic pairs as in the
  [companion](../../lean-pressure/statements/QuarticRigidity.md#witnesses).
  `activate_P5` uses `Quartic.lower_P5` for arbitrary earlier pairs.
  It applies to the P5 part of 29(b) as well. Compatibility there is separate.
* **22(b).** The [conic geometry](../../lean-pressure/QS/Proofs/QuarticExampleGeometry.lean)
  works through both turns at either speed. `conic_Gc` gives
  $(a-1)^2(A^2-1)w^2$. The `Lower` lemmas `input_ok`, `rep_pivot`,
  `rep_free_column`, `qsmall`, `csmall`, `qlarge` and `clarge` also work at
  $a=2$. Sharing the weaker `Lower.Given` assumptions in X254's common
  recurrence proofs could remove duplicate links in a later integration.

## Verification

Cluster job 33308412 at `8061b6d` passed `lake build QS.Proofs.QuarticExampleRows`
as one six-row calculation after the local attempt exited 137. Both
`rows` and `inverse` use only `propext`. The build took 3851.99 s wall,
3654.30 s user and 34.88 s system, with peak process RSS 15,271,492 KiB.
ORCH committed the log at `7c9c5cb` in
`rounds/R24/cluster_out/X264_rows/rows_33308412.txt`.

The only new generated file is the 6,205-byte
[input](../../lean-pressure/QS/Data/QuarticExample.lean). It supplies the
defining polynomial and profiles needed for the signs and substitution.
Lean evaluates the identities directly. There are no generated intermediate
tables or splits. The shared raw module also defines higher rows, but
the witness uses only its P5 formulas and no P6 obstruction certificates.

With the matching cache the witness and nine test targets built at
`1dc7c1a`. The [ten axiom queries](checked.txt), three projections and
three rejection controls passed at `f659b86` with identical Lean sources.
The controls reject a changed inverse equation, zero denominator and
exponent overflow. The generator reproduced the registered input and
the supplementary [internal replay](replay.py) gave
[58 zero remainders](replay.txt) over $\mathbb Q[t]$.

```sh
SW_MEM_GB=4 swarm/sw lean-pressure X264 lake build QS.Proofs.QuarticRigidity_witness \
  QS.Tests.ParticularInterfaces QS.Tests.ClockInterfaces QS.Tests.IndependentClockInterfaces \
  QS.Tests.PressureP6Interfaces QS.Tests.PressureInterfaces QS.Tests.PressureInputControls \
  QS.Tests.PressureQuarticControls QS.Tests.PressureQuarticKeyControls QS.Tests.PressureRowModelControls
cp swarm/X264/audit.lean lean-pressure/scratch/X264.lean
SW_MEM_GB=4 swarm/sw lean-pressure X264 lake lean scratch/X264.lean
swarm/sw run X264 lean-pressure/gen/quartic_example.py
swarm/sw run X264 swarm/X264/replay.py
```

For ORCH integration follow [AGENTS.md](../../AGENTS.md) and the
[restart instructions](../ORCH/WORKING_MEM.md), including the current
decisions, full [Lean guide](../../lean/README.md) and
[pressure guide](../../lean-pressure/README.md). Keep the main JOBS register.
