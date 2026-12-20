#!/usr/bin/env bash
set -euo pipefail
export PATH="$HOME/.elan/bin:$PATH"
if [[ ${1:-} == --small ]]; then
    out=$(mktemp -d "$PWD/lean-pressure/scratch/X315/bench.XXXXXX")
    exec swarm/sw run X315 swarm/X315/cluster/bench.py lean-pressure "$out" --small
fi
root=$PWD/../out/ORCH/checkX261
grep -Fqx 'Integrated check X261 621db2ed122a3fef67b5cd575a0cc8147b8bd3c6 passed.' "$root/slurm-33707756.out"
grep -qx '  PASS' "$root/run-33707756-0/check.log"
cache=$root/run-33707756-0/project/lean-pressure
test -s "$cache/.lake/build/lib/lean/QS/Proofs/PressureRigidity.olean"
out=$PWD/../out/X315/bench
python3 -Bu swarm/X315/cluster/bench.py "$cache" "$out/results"
tar czf "$out/bench.tgz" -C "$out" results
sha256sum "$out/bench.tgz"
