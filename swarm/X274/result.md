# X274 · Mixed profile Sylvester tests for statement 25

**PAUSED at ORCH's request.** ORCH submitted [direct](cluster/README.md)
at `8fa270f` as job `33334038`. The two closed computations await a
verdict. No mathematical GAP found. No change to a frozen statement and
no new `sorry`. These checks are internal.

## Targets

In namespace `QS.ClockProfile`, on revision `5a67a89`:

| Target | Status |
|---|---|
| `Kind.projection_of_sylvester` | Proved for either profile from the two residue identities, degree attainment and coprimality. |
| `Kind.tests.projection` | Proved for any candidates directly from the six Boolean checks in [Checks](../../lean-pressure/QS/Lib/ClockSylvesterChecks.lean). No inherited admissions. |
| `Kind.fast_projection : Kind.fast.Projection` | [Application](../../lean-pressure/QS/Lib/ClockSylvesterApplication.lean) supplied. Build pending `Witness.fastTests` and the data module. |
| `Kind.linear_projection : Kind.linear.Projection` | Same, pending `Witness.linearTests` and the data module. |

The outstanding [data](../../lean-pressure/QS/Data/ClockSylvesterTests.lean)
are direct `decide +kernel` proofs. Each profile needs three minor
identities, two resultant identities and the degree and coprimality test.
There are no missing code steps in those proofs, but I have not verified
their full reduction. ORCH's register row matches [REGISTER](REGISTER.md).
The [generator](../../lean-pressure/gen/clock_sylvester.py) supplies only
the five modular polynomials required for interpolation per profile.
All six minor grids avoid zero determinants in the Python computation.
The first degree was 1248 and the second 1184 with gcd 1 on each profile.

## Mathematical route

* [Core](../../lean-pressure/QS/Lib/ClockSylvesterCore.lean) reuses
  X273's `weighted` for the transposed Sylvester matrix. Row weights
  are total degrees plus shifts and column weights are exponents.
  The two raw degree bounds are 1250 and 1188.
* `Sylvester.project` uses `moveColumn` on the highest exponent.
  A polynomial quotient exists before specialization. Its determinant
  vanishes at every joint zero because the constant entry of the
  modified power vector stays 1. This covers both exceptional values
  without division at the point. Degree two for the factor gives the
  bounds 1248 and 1186. Monicity is used only to preserve a nonzero
  polynomial factor modulo the prime.
* [Projection](../../lean-pressure/QS/Lib/ClockSylvester.lean) and
  [Sound](../../lean-pressure/QS/Lib/ClockSylvesterSound.lean) use
  Mathlib's second-input-first Sylvester convention. It changes the
  reference sign for f,h only. The actual integral `P.cell` entries
  are mapped by `s.reduce`. With each height w and total t, evaluate
  on D' from 0 to t and W from 0 to w. Then interpolate the **raw**
  resultants at D' from 0 through 1250 or 1188, verifying b times the
  supplied scaled polynomial. Cancel b only in the polynomial ring.
* [Grid](../../lean-pressure/QS/Lib/ClockSylvesterGrid.lean) obtains
  coprimality by running the same Euclidean resultant evaluator on the
  scaled pair and proving its result nonzero. No stored Bézout
  multipliers. For the lift, replace X242's injectivity proof with
  Mathlib's `resultant_add_right_deg` and `resultant_ne_zero`. Padding
  the second degree multiplies the reduced resultant by a power of
  the first leading coefficient. The first alone must keep degree
  1248. No use of the observed 1184 in characteristic zero.
* [Arithmetic](../../lean-pressure/QS/Lib/ClockSylvesterArithmetic.lean),
  [Det](../../lean-pressure/QS/Lib/ClockSylvesterDet.lean) and
  [Resultant](../../lean-pressure/QS/Lib/ClockSylvesterResultant.lean)
  port the general natural-number operations and fraction-free
  identities from the modules listed in their headers at `2da49c6`.
  I checked descending-slot alignment, row-skip signs and the two
  accumulator invariants. Each successful computation returns F,V
  with the original determinant times F equal to V. Claims of equality
  require F nonzero, while V nonzero suffices for the coprimality test.
  There is no dependency on vacuum tables, statements or proof objects.
  A fresh review should check these ports and the new certificate path.

## Checks and resume point

Targeted build and [15 axiom queries](core.txt) passed. Only `propext`,
`Classical.choice` and `Quot.sound` occur. [Sample](sample.sh) checks
the f,h fast and f,k linear resultant values at D' = 1 on the full
witness lists. These sample checks do not certify the full grids.

```sh
SW_MEM_GB=5 swarm/sw lean-pressure X274 lake build QS.Lib.ClockSylvesterSound
SW_MEM_GB=5 swarm/sw lean-pressure X274 lake env lean --stdin < swarm/X274/core.in
bash swarm/X274/sample.sh
```

The cluster revision has the same numerical definitions and data.
After that build passes, reuse its private pressure cache on
`5a67a89` or later. Run the following in the pressure package there.

```sh
lake build QS.Lib.ClockSylvesterApplication &&
lake env lean --stdin < ../swarm/X274/application.in
```

X273 or ORCH can apply `Kind.fast_exclusion Kind.fast_checked Kind.fast_projection`
and `Kind.linear_exclusion Kind.linear_checked Kind.linear_projection`
at the two inherited admissions in ClockMixedPoleProjection after
both lanes pass. I left those callers and other parts of 25 untouched.
The combined audit remains with ORCH under the pressure workflow.
