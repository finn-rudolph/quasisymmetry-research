# X274 · Mixed-profile projections for statement 25

**Complete for both profiles.** The targeted Lean checks passed with only
`propext`, `Classical.choice` and `Quot.sound`. No new or inherited
`sorry` remains in these roots. No mathematical GAP or proposed frozen
change. This covers the mixed-profile step of 25. Joint review is pending.

## Checked results

| Target | Result |
|---|---|
| `QS.ClockProfile.Kind.projection_of_sylvester` and `Kind.tests.projection` | Proved for either profile. See the [symbolic checks](core.txt). |
| `Witness.fastTests` and `Witness.linearTests` | Proved by kernel reduction on all six checks per profile. |
| `Kind.fast_projection` and `Kind.linear_projection` | Proved with the exact premise `s.row = s.cachedRow`, returning the original `s.Projection`. |
| `QS.ClockCurve.Curve.Mixed.Jet.exclude_fast` and `Jet.exclude_linear` | X273 discharged both row equalities and both `Checked` premises. The exclusions, four certificate lemmas and callers `fast_absent`, `fast_present`, `linear_absent`, `linear_present` all passed. |

The [shared build](cluster/README.md#shared) at `afd6075` (job 33358497,
cache 33342434) checked the four [test](direct.in) and [projection](application.in)
roots. The joint build at `abcd6dc` (job 33403879) checked 29 roots,
including those four. Both exited 0. The Sylvester sources, shared rows
and their generators match across the two revisions. The logs are in
`811409c:rounds/R24/cluster_out/` under `X274_profile/shared_33358497.txt`
and `X273_symbolic/symbolic_33403879.txt`.

## Calculation and review

The [direct attempts](probe.txt) exhausted 256 and 768 GiB while each
minor test recomputed the order-six input. The logs do not pinpoint the
failing operation. Sharing [seven polynomials](../../lean-pressure/QS/Lib/ClockProfileShared.lean)
per profile removes this repeated work. X273 proves equality to the
recurrence in `QS.Proofs.ClockProfileIdentity`. At `abcd6dc`,
`QS.Lib.ClockMixedPoleProjection` applies `row_eq_cached` to that equality
and supplies it to the [projections](../../lean-pressure/QS/Lib/ClockSylvesterApplication.lean).

The [generator](../../lean-pressure/gen/clock_sylvester.py) supplies only
the three minor and two quotient polynomials per profile needed for
[interpolation and coprimality](../../lean-pressure/QS/Data/ClockSylvesterTests.lean).
[Soundness](../../lean-pressure/QS/Lib/ClockSylvesterSound.lean) connects
the unchanged grids to the original cells and proves the two raw
resultants equal to `b * P` and `b * Q` modulo the profile prime.
No extra matrix or pivot tables were needed.

For joint review with X273, trace the recurrence equality through the
22 row multipliers, the determinant signs and the nonzero multiplier
guards. The [column argument](../../lean-pressure/QS/Lib/ClockSylvesterCore.lean)
removes the quadratic factor before specialization, preserving both
exceptional values. The lift uses Mathlib's `resultant_add_right_deg`
to pad the second degree. Only the first degree must survive reduction
at 1248. The observed second degree 1184 is unused. The [earlier account](result_1.md#mathematical-route)
identifies the general arithmetic lemmas ported from `2da49c6`.

| Job | Reserved GiB | Job elapsed | Batch peak KiB | Largest process KiB | Build stage | Stage wall / user / system s |
|---|---:|---:|---:|---:|---|---|
| 33358497 | 256 | 00:43:52 | 46,501,940 | 39,513,388 | ClockSylvesterApplication | 2435.18 / 2232.02 / 162.45 |
| 33403879 | 768 | 03:15:21 | 405,497,536 | 401,794,724 | ClockProfileIdentity | 7672.18 / 6288.54 / 1311.16 |

The larger peak came from X273's upstream identity check in a separate
job. ORCH owns integration and independent review. This report supersedes
the pending statuses in both earlier reports.
