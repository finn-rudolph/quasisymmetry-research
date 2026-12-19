STATUS 06:10 | now: COMPLETE at 34751fe | since last: stage 2 passed, retired 290 originals and verified all 116 regenerated outputs and 93 hashes | next: ORCH joint cached audit and merge

## 2026-12-19 · Statement 13

Integration pin `34751fe453a2dcd8f96df20c4d9f761a30cc47ab` includes
the X263 inputs already on this branch. See [result.md](result.md) and
[the verification record](integration.txt) for the retirement and precise
scope of the two cluster stages. All retained Lean files match `1c07432`.
Only the five inherited obligations remain. No review referral is needed.

[Stage 1](INBOX.md) passed in job 33577967 at `fc8f27f`. After the
TaylorRows step-limit fix, job 33677465 at
`1c07432fa9167d662bc5356fab7c6c22286f4f49` passed stage 2 on
`run-33577967-3`. ORCH can reuse the resulting cache from
`run-33677465-0` for the combined audit. The [package register](../../lean-pressure/STATEMENTS.md)
now matches all 93 [X261 rows](REGISTER.md). The status of frozen files
and aggregate project counts is for ORCH's joint audit.

## Completed stage-2 checks

The cached run in `lean-pressure/` used the following commands.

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

No new run is pending for X261. The original comparison is in
[result_1.md](result_1.md), and the previous reports describe the fixes
for [Pole](result_2.md), [RawNormal](result_3.md) and [TaylorRows](result_4.md).
