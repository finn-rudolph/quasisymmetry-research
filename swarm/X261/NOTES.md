STATUS 08:42 | now: join261 ready at 1d57250 | since last: repaired six failures and four more uses, verified the row expressions and scanned the join | next: ORCH cached joint audit on run-33701935-0

## 2026-12-19 · Joint audit of statement 13

Audit `1d57250189528213fd192ae0f5bcf1daed442ccc` on `join261` using
the preserved build of `run-33701935-0`. The [failed audit](INBOX.md)
at `375a79e` stopped during the build. ORCH owns the rerun, including the
downstream roots `QS.Proofs.TransverseKernelRigidity` and
`QS.Proofs.PressureRigidity`, the axiom audit and the dependency report.
The [join report](result.md) records the static checks. No separate job
was requested.

The six failed modules were

```text
QS.Proofs.TransverseCenterWeight
QS.Proofs.TransverseGradingRows
QS.Proofs.TransverseIsolatedRows
QS.Proofs.TransverseLargeTiltRowsInputs
QS.Proofs.TransverseSmallConicRows
QS.Proofs.TransverseVerticalLineRows
```

The join scan found four more modules with the same issue

```text
QS.Proofs.AngularHOneVBand
QS.Proofs.TransverseCenterM
QS.Proofs.TransverseIsolatedPressure
QS.Proofs.TransverseSeventhRead
```

## 2026-12-19 · Before the join, on the X261 branch

Integration pin `34751fe453a2dcd8f96df20c4d9f761a30cc47ab` includes
the X263 inputs already on that branch. See [result_5.md](result_5.md) and
[the verification record](integration.txt) for the retirement and precise
scope of the two cluster stages. All retained Lean files matched `1c07432`.
The five obligations from that check have proof bodies in the join.

[Stage 1](INBOX.md) passed in job 33577967 at `fc8f27f`. After the
TaylorRows step-limit fix, job 33677465 at
`1c07432fa9167d662bc5356fab7c6c22286f4f49` passed stage 2 on
`run-33577967-3`. The [package register](../../lean-pressure/STATEMENTS.md)
matches all 93 [X261 rows](REGISTER.md). The status of frozen files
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
