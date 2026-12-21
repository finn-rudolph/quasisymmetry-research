#!/usr/bin/env bash
# From the repository root, after replay_products.sh.
set -euo pipefail
lane=swarm/X324
if ! test -s "$lane/scratch/FifthAssembly.olean"; then
  printf 'Run bash %s/replay_products.sh first.\n' "$lane" >&2
  exit 3
fi
if ! swarm/sw run X324 -u "$lane/emit_sparse.py" > "$lane/emit_sparse.txt" 2>&1; then
  tail -25 "$lane/emit_sparse.txt" | cut -c1-240
  exit 3
fi
bash "$lane/replay_arithmetic.sh" FifthSparse FifthFromSparse \
  FifthForms2 FifthMatch2{C,E,G,J01,J23} FifthFilters2 \
  FifthForms1 FifthMatch1{C0,C1,C23,E,G,J01,J2,J34} FifthFilters1 FifthArc
