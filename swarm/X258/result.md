# X258 · Shared mixed-pole jet equations in statement 25

**The extraction is proved in Lean.** No GAP in the source identified,
no proposed change to a frozen statement. The two polynomial contradictions
remain open for the matrix and specialization writers. The
[handoff](projection.md) gives the field, inputs, recurrence, exceptional
values, matrix checks, first test and consumers.

## Targets

In [ClockMixedJetEight](../../lean-pressure/QS/Lib/ClockMixedJetEight.lean)
the new `Mixed.Jet.fast_eight` and `Mixed.Jet.linear_eight` take the
indicated profile quadratic, its d₀ and the actual `Scaled.Check`.
They produce all eight equations in D, W, E, F, R and c, with no free
jet or current left. Neither theorem assumes anything about A. In
particular A zero and either square root of g are covered. No sign,
reality or nonvanishing hypothesis on E is needed.

[Projection](../../lean-pressure/QS/Lib/ClockMixedPoleProjection.lean)
preserves all four signatures. Each is proved except for the single
named obligation shown here, in `QS.ClockCurve.Curve.Mixed`.

| Original theorem | Remaining obligation | Consumer in [Mixed](../../lean-pressure/QS/Proofs/ClockCurveExclusionMixed.lean) |
|---|---|---|
| `certificate_fast_absent` | `Jet.exclude_fast` | `fast_mixed` |
| `certificate_fast_present` | `Jet.exclude_fast` | `fast_first` |
| `certificate_linear_absent` | `Jet.exclude_linear` | `linear_mixed` |
| `certificate_linear_present` | `Jet.exclude_linear` | `linear_first` |

Both new named lemmas are whole-body admissions. Each requires a
checked expansion into the matrix entries for its quadratic field,
the three minors with their common column factors, and the degree,
specialization and coprimality argument. These are the second and
third assignments in [X242's review](../X242/REVIEW.md#recommended-division-of-work).
No new generated family was needed in this lane. The original cases
keep the ha argument, which Lean warns is unused. The outer consumers
also depend on the inherited `Curve.ordinary_partner`.

## Route and checks

* [Code](../../lean-pressure/QS/Lib/ClockMixedJetCode.lean) and
  [Scale](../../lean-pressure/QS/Lib/ClockMixedJetScale.lean) extract
  n²/t^d term by term from the packed Q,C,M, pairing t² to g and
  i² to -1. The source lists are checked directly. The returning
  terms of all three modes are retained. The weights, normalized
  differential operators and reflected H coefficients give
  [Scales.system](../../lean-pressure/QS/Lib/ClockMixedJetSystem.lean).
* The solve works in reciprocal z and relative y in place of U,V.
  After the tilt and phase correction at order m, the variation
  of P equals m times that of z. The
  [symbol](../../lean-pressure/QS/Lib/ClockMixedJetSymbol.lean)
  uses Slice.Pair to compute the two row responses directly from
  those same lists. Agreement below m suffices on any polynomial
  background. Use the existing `Root.det_ne` for Q,C away from
  three and [H,C](../../lean-pressure/QS/Lib/ClockMixedJetPivot.lean)
  at three. The two-by-two solve replaces the referee's sequential
  scalar pivots. [Current.second](../../lean-pressure/QS/Lib/ClockMixedJetCurrent.lean)
  shows the order-two M pivot is -48 before dividing by 12, hence -4.
  The solved current is used starting at order three, including in C.
* The first comparison of my recurrence with X242 matched Q₃,M₃
  but differed at M₄. Using the raw quadratic row at order four
  loses a multiple of the still unused Q₃. This would give the
  same solutions but different polynomial representatives.
  [firstRow and System.leading_quad](../../lean-pressure/QS/Lib/ClockMixedJetStep.lean)
  keep U² in this solve and prove the same pivot valid. The
  [corrected check](compare.py) matches **all coefficients** of
  [coefficients.make](../X242/coefficients.py) for all eight equations
  on both charts. [Output](compare.txt) is exact and internally checked.
  The comparison shares the referee's row decoder and supplies no
  trusted input to Lean.

## Verification

Lean revision `463dcff82e9b0346465591b17d1f7a30cc9597a3`.
Cached build of the affected root passed. The [targeted checks](checks.txt)
list the commands and results. The extraction, including the pivots
and reconstruction, uses only `propext`, `Quot.sound` and
`Classical.choice`. The two exclusions, four wrappers and the
affected outer roots also use `sorryAx`. The combined audit belongs to ORCH.

```sh
SW_MEM_GB=5 swarm/sw run X258 swarm/X258/compare.py
SW_MEM_GB=5 swarm/sw lean-pressure X258 lake build QS.Proofs.ClockCurveExclusion
SW_MEM_GB=5 swarm/sw lean-pressure X258 lake lean scratch/X258.lean
SW_MEM_GB=5 swarm/sw lean-pressure X258 lake env lean --stdin <swarm/X242/review/roots.in
```

The trace at this revision reaches exactly `ordinary_partner` and
the corresponding exclusion from each of the four consumers.
`Full.regular` reaches eight open names, six inherited. The root
of 25 reaches 23 open names, 21 inherited. This lane leaves the
determinants and specialization for their assignments.

Git commits of the named files work in this worktree. I ran
`swarm/sw sync X258` after commits. The sandbox blocks its access
to the shared Git index lock and the escalation request failed.
