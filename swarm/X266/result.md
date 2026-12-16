# X266 · Divergent integer tests for 25

PAUSED for ORCH job 33313899. The Lean source is committed at
`7bf1c5ccc3c22b45dec5fcf95f8aeaa4be4a2f3e`. No local run remains.
All three applications await one direct kernel reduction,
[`Divergent.tests`](../../lean-pressure/QS/Lib/ClockDivergentCheck.lean).
Its complete dependency tree is unchanged from the submitted revision
`d306801`. See [the pinned command](cluster/README.md).

## Status of the three statements

Each theorem below has a checked proof conditional on the corresponding
Boolean equality. The source in [ClockEndBalanceDivergent](../../lean-pressure/QS/Lib/ClockEndBalanceDivergent.lean)
applies this proof to the relevant projection of the joint test.
Verification of those three unconditional roots is pending.

| Rates.Fast theorem | Rate and square of t | Zero forced by the proof | Checked conditional theorem |
|---|---|---|---|
| third_raw | 3/4, −11/8 | 93 t n² / 320 | Divergent.third_of_test |
| second_integer | 2/3, −1/6 | 31 t n² / 162 | Divergent.second_of_test |
| seven_raw | 7/16, 1/32 | 10395 t n² / 16384 | Divergent.seven_of_test |

No new admissions, GAPs or proposed frozen statement changes. I kept all
existing applications and signatures. The argument for `second_integer`
uses the given equation for b, so the separate nonvanishing hypothesis
`hb` is redundant. A scratch check of the conditional application reports
the expected unused-argument warning.

## Common derivation

Use the [referee’s combination](../X241/REVIEW_1.md#d1d3--divergent).
Write H = 1/k and r = index(k). In the equation below [3] takes the
H³ coefficient after scaling **each** degree m row by H^(2m−2).

```text
120 [3](C42 − 3i C43) − (1 − r²)n [3](12 Q3 − 24n C32).
```

[ClockDivergentCubic](../../lean-pressure/QS/Lib/ClockDivergentCubic.lean)
proves that the omitted cubic increments cancel here. The (3,3) part is
216 times the returning combination sin₃₃ + i cos₃₃, which is regular.
The (3,1) modes have order at least ord(z). Their scaled order in H is
at least 6 − 1/r > 3. This removes any need for a third-mode residue
or precision assumption, even at 3/4.

[ClockDivergentAxis](../../lean-pressure/QS/Lib/ClockDivergentAxis.lean)
uses x₀ = −in, P₀ = inr, p = P+x, HY = HT+nH³ and D = −PH ∂/∂H.
Scaled Y derivatives advance by D+P. The three tests explicitly assume
s = 1. The growing and returning clock modes are fixed by the pole of z.
The opposite tilt s = −1 at signed rate −1 is handled in the existing
classification by `Coupled.Data.opposite`. For the scaled (2,2) cosine
A and sine S, [ClockDivergentWave](../../lean-pressure/QS/Lib/ClockDivergentWave.lean)
uses D A + 3P A + 2n S = 0 and S = −i A through degree two.
The degree-three sine is free. The first pair is absent. In D1 and D3
the second is also absent. In D2 the assumed precision and 18b = 5t suffice.

[ClockDivergentSlots](../../lean-pressure/QS/Lib/ClockDivergentSlots.lean)
matches the two orderings of the disk variables and displaced strengths.
[ClockDivergentRows](../../lean-pressure/QS/Lib/ClockDivergentRows.lean)
connects the original pilot equations and X257’s two chart identities at
the same center to the polynomial rows. No new coefficient tables or
generated data were needed.

[ClockDivergentCode.steps](../../lean-pressure/QS/Lib/ClockDivergentCode.lean)
uses Q₂[0], Riccati[1], the oscillator at 1 and 2, Q₂[1], Riccati[2],
C₃₂[2], Q₃[2], Riccati[3]. The corresponding variables are B₂₀, x₁,
A₁, A₂, P₁, x₂, (HY)₁, C₃₀ and (HY)₂. The last pivot is −2n in
the original equation for every rate. Thus we can skip Q₂[2] even at
3r = 2 and leave P₂ and x₃ free. No reality conditions on B₁₁
or C₂₁ are used. [ClockDivergentEliminate](../../lean-pressure/QS/Lib/ClockDivergentEliminate.lean)
constructs the substitutions directly from vanishing rows and clears
only nonzero integer factors. [Case.read](../../lean-pressure/QS/Lib/ClockDivergentRead.lean)
shows how the computed zero implies the stated contradiction.

For bounded tests, [IntegerJet.Fits](../../lean-pressure/QS/Lib/ClockDivergentJet.lean)
and [Coeffs.row_fits](../../lean-pressure/QS/Lib/ClockDivergentRow.lean)
work for both chart powers. When a scaled input lacks `Good`, first use
the order bound and the monomial gap to replace it by a polynomial through
the needed order. This API was shared with ORCH at 3d433a6.

## Targeted checks

`SW_MEM_GB=5 swarm/sw lean-pressure X266 lake build QS.Lib.ClockDivergentApply`
passed (7883 jobs). I ran the following scratch check on the same sources
with `SW_MEM_GB=5 swarm/sw lean-pressure X266 lake lean scratch/X266Axioms.lean`.

```lean
module
import QS.Lib.ClockDivergentApply
import QS.Lib.ClockDivergentGuards
import QS.Lib.ClockDivergentCubic
import QS.Lib.ClockEndBalanceEdge
import QS.Lib.ClockEndBalanceStationaryEnd
open QS.ClockCurve.Curve
#print axioms IntegerJet.Coeffs.row_fits
#print axioms Divergent.lower
#print axioms Divergent.upper
#print axioms Divergent.Eliminate.conclude
#print axioms Divergent.cubic_drop
#print axioms Divergent.Frame.rows
#print axioms Divergent.Case.read
#print axioms Divergent.third_of_test
#print axioms Divergent.second_of_test
#print axioms Divergent.seven_of_test
#print axioms Rates.third_projection_raw
#print axioms Rates.Fast.direct_raw
#print axioms Rates.Fast.table
```

Both guards use only propext. All other checks through
`Divergent.seven_of_test` show only propext, Classical.choice and Quot.sound.
The last three report inherited sorryAx from `Rates.third_projection_raw`
in ClockEndBalanceStationaryEnd, via `Fast.direct_raw` and `Fast.unmatched_raw`.
A scratch check passing the joint equality as an explicit hypothesis
through the three applications also checked `classify` and `divergent_table`.
Those two inherit that same admission. The three conditional applications
use only standard axioms. The exact final commands are in [NOTES](NOTES.md).
