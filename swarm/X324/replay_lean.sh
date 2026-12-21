#!/usr/bin/env bash
# Run from repository root with bash swarm/X324/replay_lean.sh.
# All build products stay in ignored local scratch. One Lean module at a time.
set -euo pipefail
lane=swarm/X324
mkdir -p "$lane/scratch"
if ! swarm/sw run X324 -u "$lane/prepare_draft.py" > "$lane/prepare_draft.txt" 2>&1; then
  cat "$lane/prepare_draft.txt"
  exit 3
fi
if ! swarm/sw run X324 -u "$lane/emit_stencil.py" > "$lane/emit_stencil.txt" 2>&1; then
  cat "$lane/emit_stencil.txt"
  exit 3
fi
if test "$#" -eq 0; then
  set -- ConicFifthValues FifthDraft FifthFree FifthLinear FifthSpace FifthColumns FifthResponse FifthPhases FifthTables \
    FifthStencilH FifthStencilL FifthStencilB FifthTransfer
fi
for module in "$@"; do
  dir="../$lane"
  name="${module#Fifth}"
  logfile="$lane/${name,,}_lean.txt"
  if test "$module" = FifthDraft; then dir="$dir/scratch"; fi
  if test "$module" = ConicFifthValues; then logfile="$lane/lean_values.txt"; fi
  printf '%s\n' "$module"
  if ! LEAN_PATH="$PWD/$lane/scratch" swarm/sw lean-pressure X324 lake env lean -R "$dir" \
      -o "../$lane/scratch/$module.olean" "$dir/$module.lean" > "$logfile" 2>&1; then
    head -80 "$logfile"
    printf 'Failed to elaborate %s\n' "$module" >&2
    exit 3
  fi
  if grep -Eq 'sorryAx|declaration uses .sorry.|error:' "$logfile"; then
    printf 'Unexpected hole or error in %s\n' "$module" >&2
    exit 3
  fi
  grep -E 'depends on|warning:' "$logfile" || true
done
printf 'PASS. All requested Lean files elaborated.\n'
