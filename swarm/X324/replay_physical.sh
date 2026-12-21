#!/usr/bin/env bash
# From the repository root, after replay_sparse.sh.
set -euo pipefail
lane=swarm/X324
if ! test -s "$lane/scratch/FifthArc.olean"; then
  printf 'Run bash %s/replay_sparse.sh first.\n' "$lane" >&2
  exit 3
fi
if ! swarm/sw run X324 -u "$lane/emit_physical.py" > "$lane/emit_physical.txt" 2>&1; then
  tail -25 "$lane/emit_physical.txt" | cut -c1-240
  exit 3
fi
bash "$lane/replay_arithmetic.sh" FifthHomogeneous FifthEntries FifthActual
