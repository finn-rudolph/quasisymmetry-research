#!/usr/bin/env bash
# From the repository root, after replay_affine.sh. Use one process at a time.
set -euo pipefail
lane=swarm/X324
if ! test -s "$lane/scratch/FifthBase.olean"; then
  printf 'Run bash %s/replay_affine.sh first.\n' "$lane" >&2
  exit 3
fi
if ! swarm/sw run X324 -u "$lane/emit_lower.py" > "$lane/emit_lower.txt" 2>&1; then
  tail -25 "$lane/emit_lower.txt" | cut -c1-240
  exit 3
fi
bash "$lane/replay_arithmetic.sh" FifthNull FifthStep FifthStart \
  FifthSeed1 FifthStage1{2,3,4} FifthBuild1 \
  FifthSeed2 FifthStage2{2,3,4} FifthBuild2 FifthFromSources
