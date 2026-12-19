STATUS 01:35 | now: PAUSED for ORCH cached check at 1c07432 | since last: scoped the rowN simp budgets and verified all generator outputs | next: rerun stage 2 from run-33577967-3 and check Path roots and five inherited obligations

## 2026-12-19 · X261 cluster pin `1c07432fa9167d662bc5356fab7c6c22286f4f49`

[Job 33577967](INBOX.md) on `fc8f27f` passed stage 1 and all twelve
axiom probes. Stage 2 had one failure at `TransverseAlgTaylorRows.lean:1959`.
Only that Lean file and [its generator](../../lean-pressure/gen/transverse/curve/table.py)
changed. ORCH owns the main JOBS and package register. The new draft hash is

```text
7ef7a81032b741794a302f649b184a6a0555a737186a5e4420033098a72288ee  QS/Data/TransverseAlgTaylorRows.lean
```

From the pinned `lean-pressure/` directory on the cluster use the preserved
`run-33577967-3` build in a private cache and let Lake check freshness.
With `out` an existing absolute output directory, rerun stage 2 only.

```bash
set -euo pipefail
export LEAN_NUM_THREADS=16
bash ../swarm/X261/cluster/targets.sh "$out"
```

The [driver](cluster/targets.sh) builds the following targets, including
`QS.Data.TransverseAlgTaylorRows` through its consumers.

```bash
lake build QS.Proofs.TransverseEndFastGlobal QS.Data.TransverseEndForceElimination \
  QS.Proofs.TransverseInvTests QS.Proofs.TransverseKernelRigidity \
  QS.Tests.RankOneInterfaces QS.Tests.RankSliceInterfaces QS.Tests.OneCircleWitness
```

It queries `QS.RankTransverse.V.Path.{zero_bounds,bounded_decay,fast_test,linear_test,lift_test,polar_rows}`
and `QS.TransverseKernelRigidity.proof`, then checks the exact five inherited
names via the single-root dependency traversal. To check the affected row
and its application directly in the same cache after the build, run

```bash
mkdir -p scratch
cat >scratch/X261Taylor.lean <<'LEAN'
module
import QS.Proofs.TransverseAlgTableRows
#print axioms QS.RankTransverse.V.Fast.Rows.rowN
#print axioms QS.RankTransverse.V.Fast.Rows.moments
LEAN
lake lean scratch/X261Taylor.lean | tee "$out/X261-taylor.log"
```

Keep all 290 originals until verification passes. No local Lean ran because
the workstation lacks the matching RawNormal and N prerequisites.
See [result.md](result.md) for reproduction and the status of statement 13,
[result_1.md](result_1.md) for the deferred cleanup and
[result_3.md](result_3.md) for the previous pin.

The one potential saving I see among the checks over 15 minutes is to reuse `Jet.weightC1_eq` and `Jet.weightN1_eq` at `H = E` in ScaledRows for its C and N homogenizations (rescaling by 32/24 and 960/180 respectively), with no measured speedup and no similar shortcut apparent for Origin, Isotropic, SignedForms, the RawNormal successors, ForceN or the other distinct substitutions and bounds.
