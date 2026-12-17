# X270 · Bounded integer comparisons for 25

**All four assigned statements are proved** in
[ClockEndBalanceBounded](../../lean-pressure/QS/Lib/ClockEndBalanceBounded.lean)
on the pressure tree at `6e3150d`. Each uses only `propext`, `Classical.choice`
and `Quot.sound`. No new admissions, mathematical GAPs or changes to
frozen statements. No frozen changes proposed.

| `Rates.Stationary` theorem | Status | Result |
|---|---|---|
| `half_four_raw` | Proved | −2iv/3 = 0 |
| `half_two_raw` | Proved | v = d/15 + 1/12 and n³d/12 = 0, with d = 12tn + 8nI₂ + 1 |
| `three_quarters_raw` | Proved | 5n³/96 = 0, impossible since n ≠ 0 |
| `full_four_raw` | Proved | v = 0 |

## Targeted verification

[Commands and output](final_verification.txt) record three successful
checks on 17 December. Lake's `--no-build` check found all nine requested
dependencies current, including `QS.Proofs.ClockDiskInputFive` and
`QS.Lib.ClockBoundedCheck`. The cached build of
`QS.Lib.ClockEndBalanceBounded` built six small modules and finished
successfully (8041 jobs). Neither heavy check was rebuilt.

[Final.lean](Final.lean) ran 20 axiom queries on the actual imports.
The first 15 use only standard axioms, including `Quintic.five_identity`,
`Bounded.width` (propext alone), `Bounded.tests`, the transfer and rule
lemmas, the four helpers, all four assigned roots and both callers
`half_quartics` and `full_quartic`. These internal checks supersede the
[conditional run](result_1.md).

The final five queries show an inherited dependency on `sorryAx` in this
checkout. The [leading tests](../../lean-pressure/QS/Lib/ClockEndBalanceStationaryEnd.lean)
`Rates.third_projection_raw` and `Rates.Stationary.negative_half_raw`
are still placeholders here. They supply `third_entries` and
`negative_pilots` to `Rates.Stationary.speeds`. Both
`Rates.Stationary.classify` and `EndPlace.stationary_parameters` call
`speeds`. The leading tests are outside X270. The combined audit and
comparator remain with ORCH.

## Calculation index for 25

* [ClockBoundedCode](../../lean-pressure/QS/Lib/ClockBoundedCode.lean)
  defines the projections and five tests for the four cases.
  [ClockBoundedCheck](../../lean-pressure/QS/Lib/ClockBoundedCheck.lean)
  proves `width` and `tests` by direct kernel reduction on six existing
  disk rows. The calculation uses no generated X270 data.
* [Frame.rows](../../lean-pressure/QS/Lib/ClockBoundedRows.lean) transfers
  the rows to the actual curve, including X257's
  [five_identity](../../lean-pressure/QS/Proofs/ClockDiskInputFive.lean)
  via `u.base_five`. [Frame.valid](../../lean-pressure/QS/Lib/ClockBoundedRules.lean)
  proves that the elimination rules hold there.
  [ClockBoundedRead](../../lean-pressure/QS/Lib/ClockBoundedRead.lean)
  restores the scales. [ClockBoundedApply](../../lean-pressure/QS/Lib/ClockBoundedApply.lean)
  derives the four results used by `ClockEndBalanceBounded`.

## Argument and changes from the source

Write h = k⁻². Scale the degree-m row by h^(m−1) and the degree-j
wave by hʲ. The disk weight and parity bounds make the remaining powers
nonnegative integers. X152's orders 1, 2 and 3 become indices 0, 1
and 2. The [slot map](../../lean-pressure/QS/Lib/ClockBoundedSlots.lean)
uses the pilot slots for C₃₂ and the true cubic pairs in the other rows.
The [axial equations](../../lean-pressure/QS/Lib/ClockBoundedAxis.lean)
use D = −2Ph ∂/∂h on the projected coefficients and retain −n²
in Riccati at index two.

The [returning part](../../lean-pressure/QS/Lib/ClockBoundedWaves.lean)
hʲ(sin + i cos) has order strictly greater than j. For j ≥ 2 the
scaled sine therefore agrees with −i times the scaled cosine through
index two. The shifted regular series give the required precision,
including the free index-two coefficient of (3,1). X266's integer jet
product rule handles intervening fractional orders. The
[oscillator equation](../../lean-pressure/QS/Lib/ClockBoundedOscillator.lean)
D A + 2j P A + q n S = 0 holds on the actual scaled pair.

Solve Riccati for Y₀ and Y₁, leaving both tilt coefficients free.
Use the oscillator equations and the index-one C₃₂ equation multiplied
by 1/n for the B₀₂ pivot. X266's guarded `Eliminate.derive` skips the
zero wave pivots (3,1) at half speed and (2,2) at unit speed, leaving
their amplitudes free. The first pair's absence alone suffices among
the initial absences. The half-speed second test also uses the absence
of (4,4). At unit speed the proof uses neither `hz` nor `h₂`, which
accounts for the two unused-variable warnings. The signatures are intact.

Following [X241's shorter calculation](../X241/REVIEW_1.md#c1c4--bounded),
remove the fourth-degree pairs by the exact increment formulas before
projection. The only quintic columns needed are C₅₂ and C₅₄.

* At half speed, base C₅₂ = 4 sin₄₄ at index zero detects v directly.
  The second test gives d = 0 and v = 1/12 directly.
* The half-speed second test and the three-quarter test use C₅₂ + 6 C₅₄
  to cancel (4,4) algebraically. At unit speed C₅₂ − 3 C₅₄ retains it.
  The [fourth-mode proof](../../lean-pressure/QS/Lib/ClockBoundedFourth.lean)
  shifts twice to take the true residue and shows that (4,2) at index
  two vanishes above half speed.

The bounded reductions use the individual checked quartic identities.
They do not require X282's proposed leading spin test.

## Inputs and integration

* [X270/bounded](cluster/README.md) at `dd02ce8` passed as 33346558
  (512 GiB reserved, 127 GB reported batch peak). The two calculation
  modules are unchanged at `6e3150d`. The application helpers are in
  `8e926d0` and the four proof bodies in `5b87ca1`.
* X257/fiveSteps at `36ff150` passed as 33394723 (800 GiB reserved,
  719 GB reported batch peak). The shared shape and column comparisons
  ran sequentially, with largest process RSS of 381672768 and
  706120692 KiB respectively. ORCH is handling the separate measurement
  and resource decision. No optimization is needed for this application.
* Keep one copy of X257's inputs and register entries. Both unrestricted
  rows from [clock_disk_five.py](../../lean-pressure/gen/clock_disk_five.py)
  enter the combinations above. The common shape from
  [clock_disk_shape.py](../../lean-pressure/gen/clock_disk_shape.py)
  lets [FiveShape](../../lean-pressure/QS/Lib/ClockDiskInputFiveShape.lean)
  verify the four corrections once and
  [FiveCompare](../../lean-pressure/QS/Lib/ClockDiskInputFiveCompare.lean)
  check both terminal columns after the earlier direct computation exhausted
  1 TiB. The hashes of Row42, RowQ4, Row52, Row54 and Shape match the
  [register](../../lean-pressure/STATEMENTS.md).
* Preserve the main branch's `rounds/R24/JOBS.md` at integration. It
  records both cluster results and links to their logs. The earlier lane
  request in `64edbf5` is superseded.
