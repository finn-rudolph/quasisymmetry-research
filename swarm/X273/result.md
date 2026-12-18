# X273 · Both mixed profiles of statement 25

**Proved and accepted.** The [two original exclusions](../../lean-pressure/QS/Lib/ClockMixedPoleProjection.lean)
hold with their original hypotheses. Neither has a new or inherited
admission. The four certificates and their four immediate callers also
passed. No mathematical GAP or frozen change is proposed. This verdict
covers the mixed-profile step of [statement 25](../../lean-pressure/statements/ClockCurveExclusion.md).
The outer proof of 25 is outside this check.

`Lean: QS.ClockCurve.Curve.Mixed.Jet.exclude_fast, commit abcd6dce0841e585876e689885d0251d58354c8c, targeted check passed`

`Lean: QS.ClockCurve.Curve.Mixed.Jet.exclude_linear, commit abcd6dce0841e585876e689885d0251d58354c8c, targeted check passed`

## Calculation index entry for ORCH

**25 · Mixed poles.** Starting with the [order-six equations](../../lean-pressure/QS/Lib/ClockMixedJetEight.lean),
[Steps](../../lean-pressure/QS/Proofs/ClockProfileSteps.lean) checks the
[current and five pairs of increments](../../lean-pressure/gen/clock_profile_steps.py)
for each profile. [Identity](../../lean-pressure/QS/Proofs/ClockProfileIdentity.lean)
checks both pivots and identifies the [seven projected polynomials](../../lean-pressure/gen/clock_profile_shared.py)
used by both applications. [Column replacements](../../lean-pressure/gen/clock_profile.py)
certify the [three minor bounds and exceptional factors](../../lean-pressure/QS/Lib/ClockProfileBounds.lean).
The [modular tests](../../lean-pressure/QS/Data/ClockSylvesterTests.lean)
check [Sylvester witnesses](../../lean-pressure/gen/clock_sylvester.py)
and [exclude a common zero](../../lean-pressure/QS/Lib/ClockSylvesterApplication.lean),
giving both [mixed exclusions](../../lean-pressure/QS/Lib/ClockMixedPoleProjection.lean).

## Mathematical route

The [state argument](../../lean-pressure/QS/Lib/ClockProfileStages.lean)
identifies a complete step by substituting the verified pair of new
coefficients. The current is fixed after the order-two solve. The
first row uses H at order three and U²Q at the other orders. This
avoids expanding all earlier solves when checking the eight residuals.

The [shear](../../lean-pressure/QS/Lib/ClockProfileReduction.lean)
E = τ + R/2 gives Q₃ a constant invertible slope in R. Reduction
using M₃ preserves zeros without dividing by R or c. The first
amplitude stays free, so the four certificates can discard the case
hypothesis on it. The integral quadratic order embeds for either root.
The same seven equations give all 22 rows of the [matrix](../../lean-pressure/QS/Lib/ClockProfileMatrix.lean).

We use weighted column replacements to bound the minors without
expanding six characteristic-zero determinants. The pairs of total
and W-degree bounds for f, h, k are (37,25), (38,25), (36,24).
Specializing at each exceptional root lowers the W bound by one.
Moving a polynomial factor from a matrix column to the corresponding
vector entry leaves the constant entry equal to one, even at a root
of the factor. This [column lemma](../../lean-pressure/QS/Lib/ClockProfileColumn.lean)
also applies in the Sylvester projection.

## Verification and integration

Job **33403879** at `abcd6dc` completed all [eight cached targets](cluster/README.md#symbolic-advance)
and [29 axiom queries](stages.in) with exit 0. Every report contains
only `propext`, `Classical.choice` and `Quot.sound`. The joint review
at `cb75ed9:swarm/X274/REVIEW.md` also checked the modular computation
from job 33358497 and re-derived the rows and determinant grids.
The archived evidence is in `ed0ec16:rounds/R24/cluster_out/X273_symbolic/symbolic_33403879.txt`
and `ed0ec16:rounds/R24/cluster_out/X274_profile/shared_33358497.txt`.

Commit `cd41bd6` restored precisely the five experimental package paths.
The restored and reviewed `lean-pressure/` trees have the identical Git
object `1852d656a3c5af606b4dda7c8be2693b92d13c7c`. The queries are
unchanged. No rebuild, package check or comparator was run at closeout.

Keep [three X273 register rows](REGISTER.md). Steps prevents repeated
solves, Shared supplies one checked input for the bounds and the modular
grids, and Leading records the short column operations. X274's
SylvesterTests provides the modular witnesses. All four SHA-256 values
match the reviewed register. No Tail data or generator is required.

The [memory report](memory.md) records the 405,497,536 KiB batch peak,
the separate module measurements and the [optional comparison](cluster/README.md#parameter-terms).
The split is preserved at `d513403` and `d94bb28`. ORCH owns 33424951.
Acceptance of the direct proof is independent of that experiment.

## Handoff

Carry [AGENTS.md](../../AGENTS.md) into each handoff. On restart or
compaction ORCH follows [working memory](../ORCH/WORKING_MEM.md)
including the user's current decisions. Read the applicable rules,
the full [Lean guide](../../lean/README.md) including memory and
generated data, and the full current pressure guide via
`git show swarm:lean-pressure/README.md`. Roughly 256 GB prompts a
quick cluster assessment. Keep the simplest verified proof at this
scale. The shared local cap remains 10 GB. Keep (N) and frozen files
unchanged. The combined pre-merge audit belongs to ORCH.
