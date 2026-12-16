# X261 · Statement 13

## direct

Run on X261 `2e3e3c460bf64946da04a22e27e5ca90ca0a64dc` in a private cached pressure
tree, e.g. from a recent merged job. Use 8 CPUs, 192 GB, 4 hours. The old
workstation split was made at 4 GB. Test the whole rows first. This
intermediate revision has both old and new sources, so build only this
target. From the prepared project root run

```bash
set -euo pipefail
cd lean-pressure
export LEAN_NUM_THREADS=8
/usr/bin/time -v lake build QS.Data.TransverseInvN
mkdir -p scratch
cat >scratch/X261direct.lean <<'LEAN'
module
import QS.Data.TransverseInvN
#print axioms QS.RankTransverse.V.Flow.val_R43
#print axioms QS.RankTransverse.V.Flow.identity_N
LEAN
lake lean scratch/X261direct.lean
```

Return build status, time, peak, both axiom lists and any first complete
error in the logs for X261/direct. Keep this cache for the subsequent end
checks. Success means both unsplit identities check with only the three
standard axioms. A resource failure supplies the first actual obstacle
to the direct calculation. Resume from matching artifacts after preemption.
