# X272 · Normalized section through F for 13

**PAUSED at ORCH's request.** No GAP found. The frozen statement is
unchanged. The proof of [Path.fast_center](../../lean-pressure/QS/Proofs/TransverseInvPath.lean)
is conditional on four named lemmas and two pending Lean checks. Its
axiom closure still includes `sorryAx`. Revision `9242679` contains the
proof and all local applications. The only other edit to the shared
file is one import.

## What remains

The four new whole-proof admissions are in
`QS.RankTransverse.V.Fast.Angle.Signed`. Each isolates a certificate
family from the source. The inputs, guards and first tests are in
[NOTES](NOTES.md) at 19:20, 19:24 and 19:27.

| Lemma | Reason it is open |
|---|---|
| [seventh](../../lean-pressure/QS/Proofs/TransverseCenterBand.lean) | The actual corrected V row must be compared in weight seven with X265's signed jet polynomial. Both jet identities are proved. The remaining band calculation, including the terms with no positive power of K, is extracted for X280 at `a98b4f8`. |
| [residual_identity](../../lean-pressure/QS/Proofs/TransverseCenterResidual.lean) | X276's shared polynomial reduction must identify the specialized N row with the series residual up to a nonzero constant. The application uses the stronger equation N = 0 for 13. |
| [star_tests](../../lean-pressure/QS/Proofs/TransverseCenterProducts.lean) | This is X271's `StarSeries.Input.tests` in `QS.Proofs.AlgStarTests`. At X271 `d5532f1` its full series comparison and X275's mixed products are still pending. Import the verified common proof when available. |
| [projection](../../lean-pressure/QS/Proofs/TransverseCenterProjection.lean) | The inherited X153 H1 normal calculation needs four linear and two quadratic ideal memberships for the corrected V chart. The projected linear part must vanish for every ℓ. Its two quadratic coefficients cannot vanish together, as proved in `Chart.HOne.distinct`. |

Two additional proofs have source and await cluster verdicts from
ORCH. Neither is an admission in the committed files. Run in the
cached pressure project with `LEAN_NUM_THREADS=1`.

| Job | Revision | Command |
|---|---|---|
| 33337089, `Chart.Trace.Circle.eighth` | `4644005` | `lake build QS.Proofs.TransverseCenterOrders` |
| 33341383, `Right.Compute.direct` | `ffdba08` | `lake build QS.Proofs.TransverseCenterRightDirect` |

The eighth slot had no workstation verdict under the local cap.
The six-slot direct comparison went straight to the cluster.
If the shared star proof passes, its complete `Axes` field also
supplies the last three axis conclusions. Until then the direct
axis argument remains in place.

## Route and reuse

* [from_tests](../../lean-pressure/QS/Proofs/TransverseCenterPressure.lean)
  uses the signed eight coordinates and the dimension bound from
  `hs`. The separate transcendence hypothesis `hg` is unused.
  No frozen change proposed. X223's general saddle, angular graph,
  completion and rank machinery applies to these coordinates.
* [normalize](../../lean-pressure/QS/Proofs/TransverseCenterGraph.lean)
  uses the logarithmic generators at F. A complex point of the
  finite coefficient algebra preserves the first nonzero angular
  coefficient at rate 1 or 3. [Map.center](../../lean-pressure/QS/Proofs/TransverseCenterMap.lean)
  extends this to the real algebra on the section, including the
  denominator restricting to 1 in the time change. This avoids
  choosing a separate ramified parametrization. The corrected
  Q, C and M rows give the chart laws. The auxiliary W retains
  the pole multiplier, even when it vanishes.
* M alone gives the middle contradiction after the angular slot
  forces the constant multiplier to vanish. It also gives the
  zero-tilt right cubic and, subject to the eighth check, the
  remaining axis alternatives by slots 4, 7 and 8 with slot 6 free.
  For nonzero right tilt, only six even slots are needed. Four
  residuals eliminate the free profile and angular coefficients,
  with the exceptional pivot treated separately. The resulting
  univariate contradiction is in [Resultant](../../lean-pressure/QS/Proofs/TransverseCenterResultant.lean).
  There are no new generated tables.

## Targeted checks

At `9242679` the cached build passed for the six modules below.
The pressure guide supersedes the general end check.

```sh
SW_MEM_GB=5 LEAN_NUM_THREADS=1 swarm/sw lean-pressure X272 lake build \
  QS.Proofs.TransverseCenterResultant QS.Proofs.TransverseCenterProjection \
  QS.Proofs.TransverseCenterMiddleHigh QS.Proofs.TransverseCenterRecurrence \
  QS.Proofs.TransverseCenterProducts QS.Proofs.TransverseCenterCubic
```

In those imports `#print axioms` reported only the standard axioms for
`normalize`, `Arc.angular`, `Map.center`, `Signed.center`, `Signed.rules`,
`Signed.third`, `Signed.plus_jet`, `Signed.minus_jet`, `Chart.select`,
`Chart.Trace.Section.star_pressure`, `Chart.Trace.Section.exclude_middle`,
`Chart.Trace.Right.cubic`, `Right.Model.agree`, `Right.coefficients`,
`Right.project`, `Right.Projected.impossible` and
`Chart.HOne.Projection.conclusion`. The N applications
`Signed.residual_zero`, `Signed.shared_laws` and `Signed.right_tests`
use `sorryAx` through the two N obligations.

The earlier root build at `1020031` passed with a larger set of
admissions. For the current revision the downstream proof was checked
in scratch assuming just the two cluster statements in addition to
the four named admissions. There `from_tests` and `Signed.middle_excluded`
use only standard axioms. The current full root build is pending.
Once matching artifacts arrive, rerun on the latest proof revision
with Lake freshness checks and inspect the roots below.

```sh
SW_MEM_GB=5 LEAN_NUM_THREADS=1 swarm/sw lean-pressure X272 lake build \
  QS.Proofs.TransverseCenterPressure QS.Proofs.TransverseInvPath
```

```lean
module
import QS.Proofs.TransverseCenterPressure
import QS.Proofs.TransverseInvPath
open QS.RankTransverse.V
open QS.RankTransverse.V.Fast.Angle
#print axioms Chart.Trace.Circle.eighth
#print axioms Right.Compute.direct
#print axioms Signed.pressure
#print axioms Path.fast_center
```
