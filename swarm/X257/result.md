# X257 · Shared disk rows for 21 and 25

**Shared inputs proved for both statements. No mathematical GAP or open X257 lemma.**
Use `a31068e1fc19d8b5e6a5c489269aeedffe87527b` on X257. Relative to
`11ab002` the complete pressure diff is two comments explaining the heartbeat
settings immediately above the options in FiveShape and FiveCompare. The
proof terms and data match the successful `36ff150` version. The joint
referee accepted that version in `227ae60:swarm/X270/REVIEW.md`. This
restoration resolves both comment findings. No change to (N), frozen
statements, witnesses or registers is proposed.

## Calculation index entry for 21 and 25

[Particular places](../../lean-pressure/statements/ParticularPlaces.md) and
[clock curve exclusion](../../lean-pressure/statements/ClockCurveExclusion.md)
share the [unrestricted C₄₂ column](../../lean-pressure/QS/Proofs/ClockDiskInput.lean)
from [the C₄₂ generator](../../lean-pressure/gen/clock_disk_input.py).
For 25, [Q₄](../../lean-pressure/gen/clock_disk_q4.py) retains the fourth free
solve. Lean [checks four changes](../../lean-pressure/QS/Lib/ClockDiskInputFiveShape.lean)
to the [common shape](../../lean-pressure/gen/clock_disk_shape.py), then
[compares two curl coefficients](../../lean-pressure/QS/Lib/ClockDiskInputFiveCompare.lean)
against [C₅₂ and C₅₄](../../lean-pressure/gen/clock_disk_five.py).
[Omitting the fourth modes](../../lean-pressure/QS/Lib/ClockDiskInputBaseFive.lean)
recovers the two sine combinations for bounded spin. The
[register](../../lean-pressure/STATEMENTS.md) gives commands and hashes.

## Scope and consumers

* **21, proved shared input.** In `QS.PressurePlace.Quartic`,
  `before_full` represents the entire fourth triple before the free
  displacement. Given `d.RegularOn J`, `d.RatesOn J` and `l ∈ J`,
  `c42_identity` gives `val (expanded d) l row42 = 120 * Pressure.C d 4 2 l`.
  This is the unrestricted polynomial for X219 and X220. Its 48 slots
  include the pilot variables and both cubic pairs. X218's corrections
  suffice for every key used here. High-weight projections and the proof
  of 21 itself belong to the consumers.
* **25, proved shared inputs.** Under the same hypotheses,
  [Quartic.q4_identity](../../lean-pressure/QS/Proofs/ClockDiskInputQ4.lean)
  evaluates `rowQ4` on `wide d` to 60 Q₄. Together with the preceding C₄₂
  and X218's 360 C₄₃, these supply the quartic rows.
  [Quintic.five_identity](../../lean-pressure/QS/Proofs/ClockDiskInputFive.lean)
  evaluates `row52` and `row54` on `jets d` to 4320 C₅₂ and 8640 C₅₄.
  Both p and Y remain free. The argument needs no prescribed wave,
  speed, sign, matching or vanishing order. X245 can keep using
  `Quintic.before5` for its matched calculation.
* **At one clock center.** In `QS.ClockCurve.Curve`, `c42_input`,
  `q4_input` and `five_input` give zero series on `diskVars`,
  `diskVars8` and `diskVars10` respectively. These use 48, 50 and
  66 slots through jets of orders 7, 8 and 10. The arclength equations
  hold on the open set for the corrected representative. Transfer to
  the Taylor series uses the pilot zeros in slots 31–34 and
  `corrected_same` for the torsion. Only the series at the center
  are asserted to vanish.

[Inputs and conventions](inputs.md) gives all slots, scales, chart bounds
and the application by case in X241's calculations. For A and B use
`base_four_columns` after `omit3` and retain the first pair during
subtractions. For D keep the row scales distinct. The two projections
of [c42_charts and c43_charts](../../lean-pressure/QS/Proofs/ClockDiskInputCharts.lean)
work in bounded and divergent spin. `DiskWeight.check42`, `check43`,
`checkQ4`, `check52` and `check54` cover the original rows. Reuse
`scale_bounded`, `scale_divergent`, `bounded_order` and `divergent_order`
before imposing any additional precision on the jets.

For C use the shorter route from X241. Statement 19 gives the exact
increments in [ClockDiskInputIncrements](../../lean-pressure/QS/Lib/ClockDiskInputIncrements.lean),
including `base_four_q`. Apply `u.base_five Quintic.five_identity`,
omitting **only slots 61–64** and retaining the cubic pairs. Write A,Z
for the resulting integer rows and S for the original sine modes.
By `base_five_combinations` and addition,

$$
A+3Z=8640 S_{42},\qquad 2A-3Z=8640(6 S_{44}-S_{42}),\qquad A=17280 S_{44}.
$$

This recovers the half-speed inputs, cancels the (4,4) contribution
before projection at three quarters and retains it at unit speed.

## Why these five generated files remain

The four application rows contain 7,811, 17,807, 84,364 and 33,493 terms
in the order C₄₂, Q₄, C₅₂, C₅₄. Each is used as a whole in the identities
and weight checks. The [row comparison](compare_rows.py) against
`9e8082f` preserved all 117,857 signed fifth-order terms. The
[independent calculation](check_shape.py) also matched both rows from
the four corrections. Both keep their original order, variables and scale.
The fifth file is the common change to the shape.
Recomputing the full fifth-order recurrence inside
the terminal comparison exhausted 1 TiB on the cluster. Sharing its four
defining corrections once sufficed. No table of special values or
separate shape for each speed is needed.

| Table | Terms | Denominator | Change in recurrence order |
|---|---:|---:|---|
| `pivot4` | 9,490 | 288 | Add the free quartic u⁴ displacement to L |
| `euler5` | 79,767 | 1,440 | Subtract the degree-five part of u Pu + v Pv divided by 5 from T |
| `long5` | 191,040 | 1,440 | Add the degree-five longitudinal residual divided by 2k to N |
| `jac5` | 154,989 | 7,200 | Subtract k times the v-integral from zero of the degree-four Jacobian residual from L |

Each check compares all keys after cross multiplication using the inverse
relations for k and n. The Euler products need Pu and Pv only through
degree four. In the determinant the transverse derivatives need the shape
through degree five and the axial derivative through degree four.
[Corrections.rep_shape](../../lean-pressure/QS/Lib/ClockDiskInputFiveMethod.lean)
therefore recovers the pre-solve shape. The last free correction affects
only columns 0 and 1 by `column_trial`. For j = 2,4, `column_of_check`
uses exactly $((5-j)[P_v]_{5-j,j}-(j+1)[P_u]_{4-j,j+1})/6$.
This is the original recurrence, with a shared intermediate identity.
All five X257 data hashes match `11ab002`.

## Verification and integration

[Recorded output](verification.txt) includes the cluster pins, local
increment and chart queries, the complete twelve fifth-order queries,
six X270 uses and the final two-line source diff.
[Resource measurements](memory.md) distinguish per-process peaks from
reservations. The stripped cluster evidence is in
`00b9992:rounds/R24/cluster_out/X257_*`. For the complete fifth-order
axiom list use `X257_fiveSteps/axioms_33394723.txt`.

| Run | Pin | Passed targets |
|---|---|---|
| 33285112 | `045294c` | C₄₂ identity and complete pre-solve fourth shape |
| 33287153 | `ed68689` | Q₄ comparison, support and both conditional transfer lemmas |
| 33313184 | `e8579f3` | Five original-row weight guards |
| 33394723 | `36ff150` | BaseFive, FiveShape, FiveCompare, final real and curve roots |
| X270 cached application | `6e3150d` | `QS.Lib.ClockEndBalanceBounded`, same pressure tree as `c51dc13` |

The previous cached local checks include unconditional `q4_identity`,
`q4_input`, `c42_input`, both charts, increments and scaling. All X257
roots listed in the evidence have only permitted axioms. The four
shape checks and `checked_five` use `propext` alone. The other seven
queries in 33394723 use `propext`, `Classical.choice` and `Quot.sound`.
X270's `Rates.Stationary.half_four_raw`, `half_two_raw`,
`three_quarters_raw`, `full_four_raw` and the callers `half_quartics`
and `full_quartic` passed with those three. This closeout used source
and log comparisons only. No additional build, package check or comparator ran.

**ORCH integration.** Take the final tree, retaining the current main
register and JOBS. From `11ab002` apply only the two comment additions
shown in [verification.txt](verification.txt). Do not apply the reversal
commit alone to a checkout lacking the experiment. Keep the variant at
`a7571e1` and `36d025c` in history. Job 33424527 is independent and
managed by ORCH. There is no outstanding X257 request.

1. For consumers on the verified pins, use the matching private cache
   via ORCH's `swarm/ORCH/cluster/pressure_cache.py` and manifests
   `swarm/.state/X257{c42,q4,guards,fiveSteps}.artifacts` in the main
   checkout. Match the toolchain and source dependencies and use
   `lake build --no-build` on the selected targets to check freshness.
   The comments can invalidate traces. Keep the older X245 pin intact.
2. **Refresh affected artifacts after X262** on the combined sources.
   Retain the successful one-thread order in
   `6bc54cda4:swarm/ORCH/cluster/pressure_targets.sh` for the
   `X257:36ff150` case. Build `QS.Lib.ClockDiskInputBaseFive`,
   `QS.Lib.ClockDiskInputFiveShape`, `QS.Lib.ClockDiskInputFiveCompare`
   and `QS.Proofs.ClockDiskInputFive` in sequence. Repeat the listed
   root queries, check the quartic, chart and guard imports and refresh
   downstream X245 and X270 uses on the combined tree.
3. The joint review separates two inherited X270 admissions,
   `third_projection_raw` and `negative_half_raw`, from the six verified
   uses. X282 checked these and `speeds` separately. Recheck the combined
   callers through `classify` and `stationary_parameters` after X282.
   The other statement 25 filters and ordinary cases are outside X257.
   This report claims only the assigned shared inputs for 21 and 25.
