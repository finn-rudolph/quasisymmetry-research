#!/usr/bin/env bash
# From the repository root, after replay_lean.sh. Rebuild only ignored scratch objects.
set -euo pipefail
lane=swarm/X324
mkdir -p "$lane/scratch"
if ! test -s "$lane/scratch/FifthTransfer.olean"; then
  printf 'Run bash %s/replay_lean.sh first.\n' "$lane" >&2
  exit 3
fi
if test "$#" -eq 0; then
  if ! swarm/sw run X324 -u "$lane/emit_arithmetic.py" > "$lane/emit_arithmetic.txt" 2>&1; then
    head -60 "$lane/emit_arithmetic.txt"
    exit 3
  fi
  set -- FifthCheck FifthArithmetic FifthSlots2 FifthSumB FifthSlots1 FifthSumH FifthSumL FifthCombined
fi
for module in "$@"; do
  dir="../$lane/scratch"
  case "$module" in
    FifthArithmetic|FifthCombined|FifthProducts|FifthAssembly|FifthSparse|FifthFromSparse|FifthArc|FifthHomogeneous|FifthAffine|FifthDisk|FifthClockTerms|FifthVelocity|FifthBase|FifthNull|FifthStep|FifthStart|FifthFromSources|FifthAngles|FifthSourceJet|FifthVerified) dir="../$lane";;
  esac
  name="${module#Fifth}"
  logfile="$lane/${name,,}_lean.txt"
  printf '%s\n' "$module"
  if ! LEAN_PATH="$PWD/$lane/scratch" swarm/sw lean-pressure X324 lake env lean -R "$dir" \
      -o "../$lane/scratch/$module.olean" "$dir/$module.lean" > "$logfile" 2>&1; then
    head -80 "$logfile" | cut -c1-240
    printf 'Failed to elaborate %s\n' "$module" >&2
    exit 3
  fi
  if grep -Eq 'sorryAx|declaration uses .sorry.|error:' "$logfile"; then
    printf 'Unexpected hole or error in %s\n' "$module" >&2
    exit 3
  fi
  grep -E 'depends on|warning:' "$logfile" || true
done
printf 'PASS. All requested arithmetic modules elaborated.\n'
