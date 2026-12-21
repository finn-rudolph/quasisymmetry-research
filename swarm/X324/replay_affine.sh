#!/usr/bin/env bash
# From the repository root, after replay_physical.sh.
set -euo pipefail
lane=swarm/X324
if ! test -s "$lane/scratch/FifthActual.olean"; then
  printf 'Run bash %s/replay_physical.sh first.\n' "$lane" >&2
  exit 3
fi
if ! swarm/sw run X324 -u "$lane/emit_affine.py" > "$lane/emit_affine.txt" 2>&1; then
  tail -25 "$lane/emit_affine.txt" | cut -c1-240
  exit 3
fi
bash "$lane/replay_arithmetic.sh" FifthAffine FifthDisk FifthClockTerms FifthVelocity \
  FifthMove1{F,W,U,V} FifthFilled1 FifthMove2{F,W,U,V} FifthFilled2 FifthBase
