STATUS 04:51 | now: PAUSED for ORCH job 33398643 at fbed7e3 | since last: corrected three RawNormal limits and scoped similar downstream cases, verified unchanged calculations | next: await ORCH logs and artifacts

## 2026-12-17 · X261 cluster pin `fbed7e3dc0e0e33127720bdc5f5048423bef99fc`

Job 33362312 on 3187573 found synthesis timeouts in RawNormal and Pole.
This pin includes the pole correction at 0e78989 (ORCH job 33394430) and
the combined X263 inputs. ORCH owns the main JOBS and package register.
ORCH submitted X261/normal as 33398643 with 256 GiB and 24 hours.
The six new hashes are in [result.md](result.md) and [REGISTER.md](REGISTER.md).
Keep all 290 originals until verification succeeds. No local Lean ran.

Use a private matching cache from 33362312 with the pole artifacts from
33394430 when available. Let Lake check freshness. From `lean-pressure/`
on the cluster with `out` an existing absolute output directory, run

```bash
set -euo pipefail
lake build QS.Data.TransverseInvRawNormal QS.Data.TransverseInvRawArea \
  QS.Data.TransverseInvRawR43 QS.Data.TransverseInvN \
  QS.Data.TransverseInvPole QS.Data.TransverseInvIsotropic \
  QS.Data.TransverseInvSignedForms QS.Data.TransverseInvWeights
mkdir -p scratch
cat >scratch/X261Rows.lean <<'LEAN'
module
import QS.Data.TransverseInvN
import QS.Data.TransverseInvIsotropic
import QS.Data.TransverseInvSignedForms
import QS.Data.TransverseInvWeights
#print axioms QS.RankTransverse.V.Flow.val_N31
#print axioms QS.RankTransverse.V.Flow.val_N22
#print axioms QS.RankTransverse.V.Flow.val_L22
#print axioms QS.RankTransverse.V.Flow.val_R43
#print axioms QS.RankTransverse.V.Flow.identity_N
#print axioms QS.RankTransverse.V.map_poleMd
#print axioms QS.RankTransverse.V.map_poleN
#print axioms QS.RankTransverse.V.isoMd
#print axioms QS.RankTransverse.V.isoN
#print axioms QS.RankTransverse.V.Signed.hom_N
#print axioms QS.RankTransverse.V.Signed.top_N
#print axioms QS.RankTransverse.V.Jet.weightN1_eq
LEAN
lake lean scratch/X261Rows.lean | tee "$out/X261-rows.log"
bash ../swarm/X261/cluster/targets.sh "$out"
```

The [driver](cluster/targets.sh) runs this cached build, then checks the
six local Path roots and the top proof's five inherited obligations.

```bash
lake build QS.Proofs.TransverseEndFastGlobal QS.Data.TransverseEndForceElimination \
  QS.Proofs.TransverseInvTests QS.Proofs.TransverseKernelRigidity \
  QS.Tests.RankOneInterfaces QS.Tests.RankSliceInterfaces QS.Tests.OneCircleWitness
```

Report any first error, time, peak memory and the axiom lists. The old
direct attempt 33301253 timed out and 33333295 was cancelled.
See [result_1.md](result_1.md) for the deferred cleanup and
[result_2.md](result_2.md) for the original pole fix.
