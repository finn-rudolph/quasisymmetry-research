#!/usr/bin/env bash
# From the repository root, after replay_lower.sh. No data are read outside the checkout.
set -euo pipefail
lane=swarm/X324
if ! test -s "$lane/scratch/FifthFromSources.olean"; then
  printf 'Run bash %s/replay_lower.sh first.\n' "$lane" >&2
  exit 3
fi
if ! swarm/sw run X324 -u "$lane/emit_source.py" > "$lane/emit_source.txt" 2>&1; then
  tail -25 "$lane/emit_source.txt" | cut -c1-240
  exit 3
fi
bash "$lane/replay_arithmetic.sh" FifthSourceJet FifthAngles \
  FifthSrc1{Raw,Profiles,Particular,Wave,Finish} \
  FifthSrc2{Raw,Profiles,Particular,Wave,Finish} FifthVerified
