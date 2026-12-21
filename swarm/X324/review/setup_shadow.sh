#!/usr/bin/env bash
# Referee setup for replay_shadow*.sh: a shadow copy of the lane at HEAD and the frozen statement modules.
# Run from the repository root:  bash swarm/X324/review/setup_shadow.sh
set -euo pipefail
ROOT=$(git -C "$(dirname "$0")" rev-parse --show-toplevel)
T=/tmp/claude-1000/s/540343430912/scratchpad/tree
L=$ROOT/lean-pressure
rm -rf "$T"; mkdir -p "$T/swarm"
git -C "$ROOT" archive HEAD swarm/X324 | tar -x -C "$T"          # tracked lane files only, no scratch
for d in X313 M330 M329 X312; do ln -sfn "$ROOT/swarm/$d" "$T/swarm/$d"; done
ln -sfn "$L" "$T/lean-pressure"
# Merged olean tree: the main cache by symlinks, plus the frozen modules that the cache lacks.
mkdir -p "$T/out"; cp -rs "$L/.lake/build/lib/lean/QS" "$T/out/QS"
for m in Defs/ConicFifthValues Defs/PressureFifthSlots Statements/ConicFifthSlots \
         Statements/FullSpeedTest Statements/HalfSpeedTest; do
  rm -f "$T/out/QS/$m".*
  bash swarm/X324/review/lean1.sh "$L" "$L/QS/$m.lean" "$T/out/QS/$m.olean"
done
echo "shadow ready at $T"
