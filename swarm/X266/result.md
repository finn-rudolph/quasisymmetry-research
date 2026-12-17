# X266 · Divergent integer tests for statement 25

All three assigned theorems are proved in Lean. The cached build of
[ClockEndBalanceDivergent](../../lean-pressure/QS/Lib/ClockEndBalanceDivergent.lean)
passed, and the actual roots and their shared
[`Divergent.tests`](../../lean-pressure/QS/Lib/ClockDivergentCheck.lean)
depend only on `propext`, `Classical.choice` and `Quot.sound`.
[Commands and axiom output](verification.txt) include the two downstream checks.

| Test | Theorem in Rates.Fast | r | t² | Proved conclusion |
|---|---|---:|---:|---|
| D1 | `third_raw` | 3/4 | −11/8 | 93 t n² / 320 = 0 |
| D2 | `second_integer` | 2/3 | −1/6 | 31 t n² / 162 = 0 |
| D3 | `seven_raw` | 7/16 | 1/32 | 10395 t n² / 16384 = 0 |

No new admissions, GAPs or proposed changes to frozen statements.
All signatures and downstream applications are unchanged. The separate
`hb : b ≠ 0` in D2 is redundant. I preserved the binder, which produces
the unused-variable warning.

**Inherited obligation.** In this checkout `Rates.Fast.classify` and
`EndPlace.divergent_table` still use `sorryAx`. The branch through
`Fast.table`, `unmatched_raw` and `direct_raw` reaches
[`Rates.third_projection_raw`](../../lean-pressure/QS/Lib/ClockEndBalanceStationaryEnd.lean#L59).
That leading test belongs to another lane. It is absent from the three
assigned proofs.

## Common proof

Use H = 1/k and r = index(k). In the [short combination from X241](../X241/REVIEW_1.md#d1d3--divergent),
[3] means the H³ coefficient after scaling **each** degree m row by H^(2m−2).
The common integer expression is

```text
120 [3](C42 − 3i C43) − (1 − r²)n [3](12 Q3 − 24n C32).
```

1. [cubic_drop](../../lean-pressure/QS/Lib/ClockDivergentCubic.lean)
   combines the cubic increments before projection. The (3,3) contribution
   is 216 times the regular returning wave sin₃₃ + i cos₃₃. The (3,1)
   inputs have order at least ord(z), hence H-order at least 6 − 1/r > 3
   after multiplication by H⁶. This removes all third-mode matching
   assumptions, including the residue in D1.
2. [Frame](../../lean-pressure/QS/Lib/ClockDivergentAxis.lean) works on
   the actual integer jet with x₀ = −i n, P₀ = i n r, p = P+x,
   HY = HT+nH³ and D = −PH ∂/∂H. The scaled Y derivatives advance by
   D+P. The pole of z fixes the growing wave. The three tests assume
   s = 1. The existing `classify` proof treats the opposite tilt at
   signed rate −1 by `Coupled.Data.opposite`.
3. The first pair is absent. D1 and D3 also lack the second pair. D2
   uses 18b = 5t and the supplied precision. For the H³-scaled second
   cosine A and sine S, [wave_eq](../../lean-pressure/QS/Lib/ClockDivergentWave.lean)
   uses D A + 3P A + 2n S = 0 and S = −i A through order two.
   Both order-three wave coefficients are left free.
4. [Slot matching](../../lean-pressure/QS/Lib/ClockDivergentSlots.lean)
   and [Frame.rows](../../lean-pressure/QS/Lib/ClockDivergentRows.lean)
   connect the pilot and quartic rows to the same Taylor center. The
   [nine steps](../../lean-pressure/QS/Lib/ClockDivergentCode.lean) use
   Q₂[0], Riccati[1], oscillator[1,2], Q₂[1], Riccati[2], C₃₂[2],
   Q₃[2] and Riccati[3]. They eliminate B₂₀, x₁, A₁, A₂, P₁, x₂,
   (HY)₁, C₃₀ and (HY)₂. The last pivot is −2n for all three cases.
   Skipping Q₂[2] leaves P₂ and x₃ free even at 3r = 2.
   No reality condition on B₁₁ or C₂₁ is used.
5. [Eliminate](../../lean-pressure/QS/Lib/ClockDivergentEliminate.lean)
   derives rewrite rules from zero equations, checks common-factor
   removal, skips zero pivots and clears only nonzero integer factors.
   [Case.read](../../lean-pressure/QS/Lib/ClockDivergentRead.lean)
   converts the checked comparison into each scalar conclusion.
   For a fresh review the specific new steps are `primitive_zero`,
   `derive_valid` and `conclude` together with the actual slot map.

## Verification and integration

ORCH [job 33313899](cluster/README.md) passed the single direct kernel
check at `d306801`. The local build at `14abd9c` passed 8053 jobs with
the returned cache. Its Lean tree is identical to `7bf1c5c`, which
contains the applications. These were targeted checks only.

No solved jet tables, generated intermediates or data splits are needed.
The two imported draft X257 files match their registered SHA-256 values.
`ClockDiskInputRow42` is the unrestricted C₄₂ input used directly here.
`ClockDiskInputRowQ4` supplies the Q₄ input for C2 and C3 and is imported
by X257’s shared weight and chart modules. Keep one copy of each with its
generator, and retain the main branch’s JOBS register. No frozen files
or vacuum-package sources were changed.

**X270** has a [bounded input handoff](inputs.md) with slot maps,
normalizations, guards, free coefficients and four Lean-checked example
lemmas. Absorbing the extra powers into the scaled waves lets the
generic `IntegerJet.Fits` and `Coeffs.row_fits` apply through h², with
the leading (4,4) increment treated separately at half speed.
