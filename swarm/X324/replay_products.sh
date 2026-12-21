#!/usr/bin/env bash
# From the repository root, after replay_arithmetic.sh.
set -euo pipefail
lane=swarm/X324
if ! test -s "$lane/scratch/FifthCombined.olean"; then
  printf 'Run bash %s/replay_arithmetic.sh first.\n' "$lane" >&2
  exit 3
fi
if ! swarm/sw run X324 -u "$lane/emit_products.py" > "$lane/emit_products.txt" 2>&1; then
  tail -25 "$lane/emit_products.txt" | cut -c1-240
  exit 3
fi
bash "$lane/replay_arithmetic.sh" FifthProducts \
  FifthCatalog2 FifthBlock2{C,E,G,J01,J23} FifthBank2 \
  FifthCatalog1 FifthBlock1{C0,C1,C23,E,G,J01,J2,J34} FifthBank1 FifthAssembly
