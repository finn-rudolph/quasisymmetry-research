# X309 · Isotropic coefficient check for 13 and 20

**PAUSED for the [targeted cluster check](NOTES.md) at `2a6e901`.**
The revised proof of `QS.Isotropic.Check.direct : test = true` is written.
Lean has checked the change of expression at order 18 and the computation
through order 4. Evaluation of the full expression and its axiom report
are pending. No new or inherited named hole was identified in this check.
No mathematical GAP or proposed change to a frozen statement.

## What changed

In [AlgIsotropicCheck](../../lean-pressure/QS/Proofs/AlgIsotropicCheck.lean)
the only change is the proof of `direct` and its private helpers, taken
from X271's `AlgStarDirect` at `121be98`. In a Cauchy product, the kernel
can encounter the same index as many expressions of the form `n−i`.
`pick_eq` proves that inspecting the index before lookup preserves the
jet. `conv_eq` transfers this to multiplication, including all carry
checks. Induction on the formula proves `applyForm_eq` for any inputs.
These equalities rewrite the solver and the final comparisons together.

The six field equations through order 18 and pressure comparisons at
4, 10, 16 and 18 stay in one reduction to share the trial jet and
pressure series. All definitions through `test`, scales, imports and
options match `0607579`. No table, large proof dependency or new
certificate is needed. The applications `Isotropic.tilt` in 20 and
`Path.iso_limit` in 13 are unchanged. See [X292](../X292/result.md)
for their earlier verification.

## Evidence and remaining work

The [local checks](local.txt) use [reproducible inputs](audit-inputs.sh)
and one thread under the shared lock. The logical test proves equality
with an explicit copy of the complete test using the new operations.
The two kernel reductions use the same symbolic inputs and
`all fields 5 && compare 4 1 fourth`. Wall times include the lock.

| Cached test | Wall s | User s | System s | Peak process KiB |
|---|---:|---:|---:|---:|
| Original through 4 | 10.01 | 8.27 | 2.04 | 2356600 |
| Revised through 4 | 5.15 | 3.82 | 1.73 | 1761644 |
| Equality through 18 | 4.34 | 3.44 | 1.43 | 1684592 |

Both revised checks use only `propext` and `Quot.sound`. The original
small test uses only `propext`. These measurements do not predict the
order-18 peak. Job 33402889 on the previous inputs passed with a reported
727 GB batch peak. Keep its artifacts and the regrouped fallback 33419056.
If the revised reduction still exceeds roughly 256 GB, report its
measurement to ORCH. A possible next split separates the field equations
from the four pressure comparisons, repeating the solve. The pressure
series alone may dominate. Seek the user's decision before further work.

After success, use the matching cache for the [pressure checks](../../lean-pressure/README.md#proof-checks)
on the two unchanged applications and `QS.Isotropic.Check.rigid`.
Carry [AGENTS.md](../../AGENTS.md) forward. ORCH resumes at
[working memory](../ORCH/WORKING_MEM.md), including current user decisions,
repository rules and both complete Lean guides at start and after compaction.
