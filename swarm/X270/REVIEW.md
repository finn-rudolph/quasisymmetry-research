# X270 and X257 · Bounded comparisons for statement 25

**ACCEPTED for the proofs** at X270 `c51dc138124773481d6d1a71ed3c5edf7b6a2d57`
and X257 `36ff1507ab73d3d0a303101cc4946285bd8c478e` (fiveSteps).
Both unrestricted columns, all four comparisons and both quartic callers
are closed with only permitted axioms. No new admission, mathematical GAP,
change of meaning or proposed frozen edit.

**Two comments are needed before the combined check.** At both pins
[FiveShape line 12](../../lean-pressure/QS/Lib/ClockDiskInputFiveShape.lean#L12)
and [FiveCompare line 13](../../lean-pressure/QS/Lib/ClockDiskInputFiveCompare.lean#L13)
have a blank line before `set_option maxHeartbeats` and no inline reason.
The shared [checker](../../lean-pressure/check.py#L252) flags both.
ORCH can take just the two adjacent reason comments from `a7571e1` while
retaining the verified method. I left the pinned sources unchanged.

## Evidence checked

* I compared the pressure trees of `6e3150d` and `c51dc13`. Both have tree
  `8302abfdfedc5e46a883b9e09fb8f2daab493f8b`. The two calculation modules
  `ClockBoundedCode` and `ClockBoundedCheck` match `dd02ce8`. All
  `ClockDiskInput*` Lean files and `clock_disk*` generators match `36ff150`,
  including the shape and both terminal rows. I compared
  `11ab002:swarm/X257/NOTES.md` and the register with the sources and
  recomputed the [five registered hashes](../../lean-pressure/STATEMENTS.md)
  for Row42, RowQ4, Row52, Row54 and Shape. All match.
* I checked `00b9992:rounds/R24/JOBS.md` and the corresponding logs under
  `rounds/R24/cluster_out`. Job 33346558 (`X270_bounded/bounded_33346558.txt`)
  passed at `dd02ce8` for `Bounded.width` and `Bounded.tests`. Job 33394723
  (`X257_fiveSteps/fiveSteps_33394723.txt`) passed at `36ff150`. The saved
  log omits its middle. I used `X257_fiveSteps/axioms_33394723.txt` for
  all 12 results. The four shape checks and `checked_five` use only
  `propext`. The five transfer and application lemmas and the two final
  roots use only `propext`, `Classical.choice` and `Quot.sound`.
* I matched the [report](result.md), [commands and output](final_verification.txt)
  and [20 queries](Final.lean) against the writer's freshness, build and
  axiom logs. All nine dependencies were current. The cached build of
  `QS.Lib.ClockEndBalanceBounded` passed (8041 jobs). The first 15 results
  are clean, including `five_identity`, both bounded checks, `Frame.rows`,
  `Frame.valid`, the four helpers, four roots and two callers. Only
  `propext` occurs for `width`. The remaining five are explained below.
  No further build, generator run, package audit or comparator was needed
  for this review.

## Shared fifth-order recurrence

I traced [the shape generator](../../lean-pressure/gen/clock_disk_shape.py)
and [the two rows](../../lean-pressure/gen/clock_disk_five.py) through
[Corrections](../../lean-pressure/QS/Lib/ClockDiskInputFiveMethod.lean).
`solved_jets` supplies the solved fourth shape from the earlier checks.
The pivot comparison checks its L component against the old L plus the
quartic correction. The other components are unchanged. In order, the
next steps subtract one fifth of the degree-five Euler residual from T,
add the degree-five longitudinal residual divided by $2k$ to N, and
subtract $k$ times the v-integral of the degree-four Jacobian residual
from L. Each uses the preceding corrected shape. Euler's factors u and v
allow degree four in the two products. In the determinant only the axial
derivative uses the truncated shape. Both transverse derivatives have
degree five available before differentiation.

`eqvO` rejects missing tables, checks the source scale and compares the
union of keys by cross multiplication under the two inverse relations for
k and n. The four stored scales are 288, 1440, 1440 and 7200.
`rep_shape` identifies the result with `pre d 5`. For column j the curl
uses $(5-j)[P_v]_{5-j,j}-(j+1)[P_u]_{4-j,j+1}$, divided by six.
I checked the keys (3,2) and (2,3) for j = 2, (1,4) and (0,5) for j = 4.
`column_trial` confines the last free correction to columns 0 and 1.
`checked_five` requires all four corrections and both kernel comparisons
against the 84,364 and 33,493 terms respectively.

[five_identity](../../lean-pressure/QS/Proofs/ClockDiskInputFive.lean)
therefore gives $4320 C_{52}$ and $8640 C_{54}$ under regularity,
rates and membership in the open set. [five_input_of_checks](../../lean-pressure/QS/Lib/ClockDiskInputFiveCurve.lean)
transfers the full rows through the tenth jets and corrected torsion,
using vanishing of the Taylor series at the center. X270 uses
[`base_five five_identity`](../../lean-pressure/QS/Lib/ClockDiskInputBaseFive.lean)
on the data omitting precisely slots 61–64. Statement 19 restores the
quartic contributions exactly. Writing A and Z for these two integer
rows after omission and S for the original sine modes gives

$$
A=17280 S_{44},\qquad A+3Z=8640 S_{42},\qquad
2A-3Z=8640(6 S_{44}-S_{42}).
$$

## Four applications and callers

[Frame.rows](../../lean-pressure/QS/Lib/ClockBoundedRows.lean) scales a
degree-m row by $h^{m-1}$, $h=k^{-2}$. The width, weight and parity
checks justify all slots and nonnegative integral exponents. The pilot
C₃₂ uses index 1 and its masked slots are absent from that polynomial.
Q₄, C₄₂ and C₄₃ use index 2 at scales 60, 120 and 360, with both cubic
pairs retained as in A and Z. The [wave proof](../../lean-pressure/QS/Lib/ClockBoundedWaves.lean)
puts the scaled returning phase strictly above index 2. Each jet has a
remainder of order strictly above 1 after the linear term. Its contribution
at index 2 is retained. Products of two remainders have order above 2. The derivative
rule keeps the Riccati saturation term $-n^2$ at index 2.

[Frame.valid](../../lean-pressure/QS/Lib/ClockBoundedRules.lean) uses
the signatures, third residue, oscillator equations and Riccati equations
on this same jet. [Elimination](../../lean-pressure/QS/Lib/ClockDivergentEliminate.lean)
checks packed validity and any common-factor division, skips zero pivots
and cancels only nonzero multipliers. Solving for the first two Y
coefficients leaves both tilt corrections free. The (3,1) resonance
at half speed and the (2,2) resonance at unit speed remain free.

I recovered these values of the [five tested expressions](../../lean-pressure/QS/Lib/ClockBoundedCode.lean)
from the [row readings](../../lean-pressure/QS/Lib/ClockBoundedRead.lean),
with $d=12tn+8nI_2+1$. `Bounded.tests` and `Eliminate.conclude` force each to vanish.

| [Stationary root](../../lean-pressure/QS/Lib/ClockEndBalanceBounded.lean#L72) | Value before using the test | Consequence |
|---|---|---|
| `half_four_raw` | $-17280iv$ at index 0 from A | $-2iv/3=0$ |
| `half_two_raw` | $-360n^3d$ once (4,4) is absent and $8640n^3v-720n^3$ | $d=0$ and $v=1/12$, giving both requested equations |
| `three_quarters_raw` | $-900n^3$ for $m=1/72$ | $5n^3/96=0$, impossible |
| `full_four_raw` | $8640\cdot6n^3v$ | $v=0$ |

Two shifts recover the residue of $S_{4q}/k^4$. Above half speed
this residue vanishes for (4,2) by the matching condition. At three quarters
the sum cancels (4,4) before projection. At unit speed the difference
retains it. The original `hz` and `h₂` hypotheses are unused there.
Relative to `a2649ae` only imports and the four proof bodies changed in
this module. By `matched_value` and $n\ne0$, `half_quartics` excludes
(4,4) then forces (4,2), and `full_quartic` excludes (4,4).

## Remaining work by revision

At `c51dc13`, `Rates.third_projection_raw` and
`Rates.Stationary.negative_half_raw` are inherited admissions. They feed
`third_entries` and `negative_pilots`, hence `speeds`, `classify` and
`EndPlace.stationary_parameters`. These two admissions and three callers
account for the five `sorryAx` results.

At `400897f` I separately compared `ClockEndBalanceStationaryEnd` and
`ClockLeadingMatch*` with X282's checked `4fa415c` sources. They match.
I checked `swarm/X282/verification.txt`, its review and corrected job
33357121. Both charts supply the third projection. At negative half speed
`forbidden` excludes the second pair. Matching gives $b=l=m=0$.
Twice $-15a=0$ plus one twelfth of $444a-432=0$ gives $7a-36=0$
without dividing by $a$. The X282 axiom output covers both roots,
their direct callers and `speeds`. The four X270 holes are still present
on that base. ORCH must check the combined callers including
`classify` and `stationary_parameters` on integration. Statement 25 also
has separate `Half.filter`, `Matched.filter`, `ordinary_table` and
`ordinary_partner` obligations on that base.

## Cluster assessment for ORCH

The direct `c684289` comparison ran out of memory in job 33352105 at
1 TiB reserved (largest process RSS 1071138364 KiB). This justifies
sharing the four recurrence corrections.
The successful measurements below are from the bounded log and the
fiveSteps entry in `00b9992:rounds/R24/JOBS.md`.

| Build | Wall s | User s | System s | Largest process RSS in KiB |
|---|---:|---:|---:|---:|
| 33346558 BoundedCheck | 3889.10 | 3161.14 | 301.01 | 117446284 |
| 33394723 FiveShape | 21591.34 | 14957.72 | 6478.43 | 381672768 |
| 33394723 FiveCompare | 7807.81 | 7099.42 | 611.13 | 706120692 |

The jobs reserved 512 and 800 GiB respectively. Slurm batch peaks were
`127273136K` and `719056744K`. The two fiveSteps builds ran sequentially.
Keep the simpler verified version. I found no easy further reduction.

I inspected the three Lean changes in `a7571e1`. The variant checks
support and each of the six homogeneous coefficients per quintic
correction, takes selected products for the longitudinal and determinant
terms, and combines the signed curl terms before guard reduction. The
pivot, row data and target statements agree. **Pending at `00b9992`**,
job 33424527 tests this method at `36d025c` with regrouped X262 inputs.
The 240 GiB figure is a reservation. I draw no conclusion about savings
or verification of fiveKeys.

## Targeted Lean evidence

`Lean: QS.PressurePlace.Quintic.checked_five, commit 36ff1507ab73d3d0a303101cc4946285bd8c478e, check passed`

`Lean: QS.PressurePlace.Quintic.five_identity, commit 36ff1507ab73d3d0a303101cc4946285bd8c478e, check passed`

`Lean: QS.ClockCurve.Curve.five_input, commit 36ff1507ab73d3d0a303101cc4946285bd8c478e, check passed`

`Lean: QS.ClockCurve.Curve.Rates.Stationary.half_four_raw, commit 6e3150d991aee7771b05e17794cbdb813fd26a9a, check passed`

`Lean: QS.ClockCurve.Curve.Rates.Stationary.half_two_raw, commit 6e3150d991aee7771b05e17794cbdb813fd26a9a, check passed`

`Lean: QS.ClockCurve.Curve.Rates.Stationary.three_quarters_raw, commit 6e3150d991aee7771b05e17794cbdb813fd26a9a, check passed`

`Lean: QS.ClockCurve.Curve.Rates.Stationary.full_four_raw, commit 6e3150d991aee7771b05e17794cbdb813fd26a9a, check passed`

`Lean: QS.ClockCurve.Curve.Rates.Stationary.half_quartics, commit 6e3150d991aee7771b05e17794cbdb813fd26a9a, check passed`

`Lean: QS.ClockCurve.Curve.Rates.Stationary.full_quartic, commit 6e3150d991aee7771b05e17794cbdb813fd26a9a, check passed`
