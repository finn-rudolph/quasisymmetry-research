# X309 · Isotropic coefficient check for 13 and 20

**Proved.** Job **33424912** at `2a6e901` verified
[`QS.Isotropic.Check.direct : test = true`](../../lean-pressure/QS/Proofs/AlgIsotropicCheck.lean)
using only `propext` and `Quot.sound`. Lake built the module in **38 s**
compared with **7976 s** for X292's earlier successful run. No mathematical
GAP, new admission or proposed change to any frozen statement.

## What changed

In the Cauchy product, several expressions `n−i` can denote the same
coefficient. Inspecting the natural number before lookup lets the kernel
share that read. X271's private helpers from `AlgStarDirect` at `121be98`
prove the transformation for arbitrary jets. `pick_eq` gives the original
coefficient, `conv_eq` preserves multiplication including the carry checks,
and `applyForm_eq` follows by induction on the formula.

The proof rewrites both the solver and the readout before one
`decide +kernel`. It keeps all six field equations through order 18 and
the four pressure comparisons at 4, 10, 16 and 18 together. The theorem,
hypotheses, scales, applications and input polynomials are unchanged.
There is no new data or import of the signed calculation. The trial jet
is computed directly from the shared field and pressure inputs.

## Cluster measurements

Both successful jobs used `LEAN_NUM_THREADS=1 lake build QS.Proofs.AlgIsotropicCheck`.
The [timings and axiom checks](verified.txt) distinguish Lake's module
time, the timed cached build, and the Slurm batch step. ORCH recorded
the module times in [INBOX](INBOX.md) and the main JOBS register at `55a7f7b`.

| Measurement | X292/tilt 33402889 | X309/reads 33424912 |
|---|---:|---:|
| Source | `a05f818` | `2a6e901` |
| Lake module, s | 7976 | 38 |
| Cached build wall, s | 8014.54 | 106.20 |
| User CPU, s | 5710.98 | 18.59 |
| System CPU, s | 2185.50 | 6.32 |
| Largest process RSS, KiB | 726188160 | 3235072 |
| Slurm batch MaxRSS, KiB | 726725372 | 14373724 |

The two completed jobs ran on different nodes with different upstream
quartic input grouping. X292/grouped at `0607579` retained the original
isotropic check with X262's regrouped inputs. ORCH cancelled that run
(33419056) after a measured 393878304 KiB batch peak. It has no proof
verdict or completion time. X309 used the same regrouped sources and
33417896 cache, changing only `AlgIsotropicCheck.lean` under `QS/`.
The [small comparison](local.txt) also checked the same order-four
example both ways and proved equality of the complete order-18 tests.

## Application checks

Lake accepted the installed artifact at `b0aca9a`, whose pressure tree
matches `2a6e901`. The private cache reused matching modules from X307
at `78a5d06`, including the H1 check, with Lake checking freshness.
All seven [axiom queries](verified.txt) passed with only standard axioms.

| Target | Result |
|---|---|
| `QS.Isotropic.Check.rigid` | Rebuilt `AlgIsotropicRead`. Checked `rigid direct : QS.Isotropic.Rigid` unconditionally. |
| 13 · `QS.RankTransverse.V.Path.iso_limit` | Rebuilt `TransverseIsotropicLimit` and `TransverseInvPath`. Checked both the limit lemma and application. |
| 20 · `QS.ParticularAlg.Fast.Branch.Isotropic.tilt` | Rebuilt `AlgIsotropicLimit`. Checked its limit lemma and the verbatim application in [scratch](audit-inputs.sh). |

The full `AlgFastBranchPoleTests` cache probe reported four stale
dependencies in other directions. The scratch check copies the section,
signature and proof from that file without rebuilding those directions.
The staged build also reports inherited admissions in `Signed.Path.mixed_products`,
`Signed.Path.axis_products`, `Path.no_other` and `Path.fast_center`.
None enters the seven checked results. All other sites remain untouched.

## Integration

Take only `lean-pressure/QS/Proofs/AlgIsotropicCheck.lean` and this lane
folder. Keep the main JOBS register, current applications and 33424912
cache. This report supersedes [the provisional report](result_1.md).
Carry [AGENTS.md](../../AGENTS.md) forward. At restart or compaction ORCH
follows [working memory](../ORCH/WORKING_MEM.md), current user decisions,
repository rules and both complete Lean guides.
