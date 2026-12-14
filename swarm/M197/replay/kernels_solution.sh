#!/usr/bin/env bash
# M197: time every kernel on the full solution export written by replay/export.sh (one process per kernel,
# --jobs=1 for con-*), with swarm/M191/replay/kernels.py. SW_MEM_GB=8 because `swarm/sw run` caps address
# space (ulimit -v); at 4 GB Lean paranoid and con-leche abort with "INTERNAL PANIC: out of memory".
# Run from the checkout root:  bash swarm/M197/replay/kernels_solution.sh <ID> [export]
set -uo pipefail
id=${1:?usage: kernels_solution.sh <ID> [export]}
exp=${2:-lean-pressure/scratch/M197_replay/solution.export}
abs=$(cd "$(dirname "$exp")" && pwd)/$(basename "$exp")
M191_JOBS=1 SW_MEM_GB=8 SW_TIMEOUT=1800 swarm/sw run "$id" swarm/M191/replay/kernels.py "$abs" 2>&1 \
  | grep -v '^\[sw\]' | sed "s#$PWD/##g"  # no absolute paths in the committed log
