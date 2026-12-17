# X307 · Exceptional directions in 13

**Proved** [`QS.RankTransverse.V.Path.no_other`](../../lean-pressure/QS/Proofs/TransverseInvPath.lean#L86)
at `8a116c1`. No mathematical GAP, new open lemma or proposed frozen change.
The [targeted checks](checks.txt) passed. All 19 declarations inspected
use only `propext`, `Classical.choice` and `Quot.sound`.

| Companion | Verified result |
| --- | --- |
| 13 | `Path.no_other` excludes every alternative of `Fast.Chart.exceptional` at a generic pole. The existing `Path.principal_direction` is now proved. |
| 13 | [`PureX.prepared` and `Path.pure_x`](../../lean-pressure/QS/Proofs/TransverseLargeTiltEnd.lean) are proved. |
| 20 | [`LargeTilt.prepared`](../../lean-pressure/QS/Proofs/AlgLargeTiltTest.lean), [`LargeTilt.exclude`](../../lean-pressure/QS/Proofs/AlgFastBranchPoleTests.lean) and [`Branch.principal`](../../lean-pressure/QS/Proofs/AlgFastBranchPrincipal.lean) are proved. |
| Both | [`QS.LargeTilt.Inputs.signed`, `origin` and `endpoint`](../../lean-pressure/QS/Proofs/AlgLargeTiltInputs.lean) are proved from X292, X305 and X306. X304 supplies both charts. |

## Argument and dependency order

Keep the original pivot W and the smallness of p/W. Once the generic
pole is supplied, the four tests work without the separate transcendence
hypothesis `hg`. The proof clears it explicitly, retaining the existing
signature and its unused-variable warning.

1. [`Path.small_conic`](../../lean-pressure/QS/Proofs/TransverseSmallConic.lean)
   uses first normal variations on the moving conic at u = 0.
2. On the vertical family split on the residue of the radial coordinate a.
   At zero, [`Fast.vertical_beta`](../../lean-pressure/QS/Proofs/TransverseVerticalBeta.lean)
   gives the cyclic contradiction. Otherwise
   [`Fast.vertical_fixed`](../../lean-pressure/QS/Proofs/TransverseFixedVertical.lean)
   already covers every bounded chart. Its `Radial.test` uses
   `Fast.vertical_line` and `Fast.Angle.limit` with X292's rigidity. This
   isolates the fixed direction and gives opposite logarithmic rates.
   No further sign or moving-line split is needed here.
3. `Path.pure_x` uses the common Euler arc classifications and lift
   exclusions of [X293](../X293/result.md), valid in arbitrary dimension.
4. [`Path.isolated`](../../lean-pressure/QS/Proofs/TransverseIsolated.lean)
   uses the two successive weighted comparisons at the T direction.

This follows [X157](../X157/algebraic.md#transcendental-g) and
[X153 P](../X153/directions.md) with the local replacements above.
In particular, the conic at small p and the isotropic test in the
radial chart do not invoke the later path lemmas that assume a surface.

[Inputs.lean](Inputs.lean) checks that the inputs do not even transitively
import `TransverseInvPath` or `TransverseAlgAngular`. Neither `Path.no_other`
nor `Fast.limits` is available there. The projective definitions import
`TransverseAlgDimension` for `Direction`, but the only application of
`Fast.surface` in the path argument occurs later in `Path.norm_algebraic`.
[Axioms.lean](Axioms.lean) tests that order directly. `Path.projective`
and `Path.no_other` yield `Fast.limits`, which supplies the bounds for
`Fast.surface`, then `Path.principal_direction` applies.

## Inherited obligations and handoff

The build reports three inherited admissions outside all 19 checked
dependency closures. In 13, `Path.fast_center` still has to reach the
center from the axis. In 20, `Signed.Path.mixed_products` and
`Signed.Path.axis_products` in [AlgFastBranchStarTests](../../lean-pressure/QS/Proofs/AlgFastBranchStarTests.lean)
still require their series comparisons. No admission remains in the
assigned results. The neighboring proofs by X292 and X272 are intact.

Use `88e37d3` and `8a116c1` on top of the supplied inputs. The cached
build covered the affected modules and three interface tests. No new
data or certificates. These are internal writer checks. ORCH handles
the combined audit and final comparator. The sandbox denied Git index
writes inside the sync wrapper, so I committed named paths with Git
and synced with a scratch copy of the clean index.

At restart or compaction the orchestrator follows [AGENTS.md](../../AGENTS.md)
and [WORKING_MEM.md](../ORCH/WORKING_MEM.md), including the repository
rules, full [Lean guide](../../lean/README.md), [pressure guide](../../lean-pressure/README.md)
and current user decisions.
