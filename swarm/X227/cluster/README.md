# X227 targeted retry of 33144391

ORCH submitted **33272449** on **`15b93956cb982c1c25da8c6de093bde30a0992b2`** for the same two Lake builds and five roots. The only pressure source change from `be732a7` is the adjusted-spin proof in `Matching.chart`. The commands below document the run for reproduction.

## ORCH driver

Use a private copy of `../out/ORCH/targetsX227/run-33144391-0/project/lean-pressure/.lake/build` with the matching packages. Let Lake check freshness. The old run built both raw projections and reached `TransverseEndBounded`. Its allocation was 8 CPUs, 64 GB, 4 hours. There was no memory failure.

The integration drivers at `a2c0299` register `X227:15b9395` for the same case as `X227:be732a7` in `pressure_targets.sh` and select cache job `33144391`, restart `0`, in `pressure_merged.sh`.

Prepare the archive from the repository root and stage it in the usual cluster input directory.

```sh
rev=15b93956cb982c1c25da8c6de093bde30a0992b2
git archive --format=tar -o "/tmp/ORCH-X227-$rev.tar" "$rev" lean-pressure lean/check.py lean/check.sh lean/check_tests
```

Once registered, use the following command in an ORCH shell job with the archive at `../in/ORCH-X227-$rev.tar`.

```sh
swarm/ORCH/cluster/pressure_merged.sh X227 15b93956cb982c1c25da8c6de093bde30a0992b2 targets
```

## Exact targeted checks

These are the equivalent commands from the root of the prepared private tree, independent of the driver's revision dispatch.

```bash
set -euo pipefail
cd lean-pressure
export LEAN_NUM_THREADS=8
lake build QS.Proofs.TransverseEndFastGlobal QS.Proofs.TransverseEndForceLast
lake build QS.Proofs.TransverseInvTests
mkdir -p scratch
roots=(QS.RankTransverse.V.Path.{zero_bounds,bounded_decay,fast_test,linear_test,lift_test})
{
  echo module
  echo 'import QS.Proofs.TransverseInvTests'
  printf '#print axioms %s\n' "${roots[@]}"
} >scratch/TargetAxioms.lean
lake lean scratch/TargetAxioms.lean | tee scratch/X227-axioms.log
for root in "${roots[@]}"; do grep -Fq "'$root'" scratch/X227-axioms.log; done
if grep -q 'sorryAx' scratch/X227-axioms.log; then exit 1; fi
```

Return both build results and the five axiom lists. Only `propext`, `Classical.choice` and `Quot.sound` are allowed. On failure return the first complete Lean error and its target. Keep the private build for a targeted correction.

## Small local reproduction

At the proof pin this reproduces the isolated check of the actual chart and the three available root declarations. It uses no placeholder for an unavailable result. The combined check above is still needed.

```sh
set -eu
f=lean-pressure/QS/Proofs/TransverseEndBounded.lean
g=lean-pressure/QS/Proofs/TransverseInvTests.lean
{
  echo module
  echo 'public import QS.Proofs.TransverseEndTieLast'
  echo 'public import QS.Proofs.TransverseEndBudget'
  sed -n '3,9p;12,14p' "$g"
  sed -n '18,70p' "$f"
  printf '%s\n' '#print axioms Matching.chart' 'end' 'end QS.RankTransverse.V'
  sed -n '21,27p;36,42p;67,73p;81,92p' "$g"
  printf '#print axioms Path.%s\n' zero_bounds linear_test lift_test
  printf '%s\n' 'end' 'end QS.RankTransverse.V'
} >lean-pressure/scratch/X227Chart.lean
SW_MEM_GB=5 SW_TIMEOUT=600 swarm/sw lean-pressure X227 lake lean scratch/X227Chart.lean
```
