#!/usr/bin/env bash
set -euo pipefail
export PATH="$HOME/.elan/bin:$PATH"
if [[ ${1:-} == --small ]]; then
    mkdir -p lean-pressure/scratch/X315
    out=$(mktemp -d "$PWD/lean-pressure/scratch/X315/families.XXXXXX")
    exec swarm/sw run X315 swarm/X315/cluster/families.py lean-pressure "$out" --small
fi
root=$PWD/../out/ORCH/checkX261
grep -Fqx 'Integrated check X261 621db2ed122a3fef67b5cd575a0cc8147b8bd3c6 passed.' "$root/slurm-33707756.out"
grep -qx '  PASS' "$root/run-33707756-0/check.log"
cache=$root/run-33707756-0/project/lean-pressure
rev=2df7ddd7e6916ed4586db056f5026955ad5a0a98
test "$(git get-tar-commit-id < "../in/ORCH-X315-$rev.tar")" = "$rev"
out=$PWD/../out/X315/families
python3 -Bu swarm/X315/cluster/families.py "$cache" "$out/results"
tar czf "$out/families.tgz" -C "$out" results
sha256sum "$out/families.tgz"
