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

## targets

Use X261 `47b25b0aa6fc3284fccbee391d707a5358a69bf7` **after direct passes**.
If direct fails, return its first error to the lane before scheduling targets.
All fourteen core modules are byte-identical to `2e3e3c4`. Reuse the matching
private build cache from job 33301253 and allow Lake to check freshness.
Requested allocation is 16 cores, 256 GB, 6 hours. Preserve the build cache
between attempts.

The input archive needs `lean-pressure`, `lean/check.py` and
`swarm/X261/cluster/targets.sh`. In the private project's `lean-pressure/`
directory the ORCH target case can call

```bash
export LEAN_NUM_THREADS=16
bash ../swarm/X261/cluster/targets.sh "$out"
```

[targets.sh](targets.sh) runs exactly

```bash
lake build QS.Proofs.TransverseEndFastGlobal QS.Data.TransverseEndForceElimination \
  QS.Proofs.TransverseInvTests QS.Proofs.TransverseKernelRigidity \
  QS.Tests.RankOneInterfaces QS.Tests.RankSliceInterfaces QS.Tests.OneCircleWitness
```

It queries the five local ends and `Path.polar_rows`, and compares the top
proof's dependencies with the original five obligations using the existing
checker traversal for this root only. No audit or comparator. Preserve the
290 historical modules until these targets pass. They have no importer in
the target graph. Return status, elapsed time, memory, the axiom lists and
the `PROOF` line. On failure return the first complete error for each failing
module from `X261-build.log` and any error in `X261-roots.log`.
