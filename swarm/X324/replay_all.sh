#!/usr/bin/env bash
# Run from the repository root. Every computation is wrapped, one at a time.
# Evidence is refreshed in the lane. All build products stay in ignored scratch.
set -euo pipefail
lane=swarm/X324
mkdir -p "$lane/scratch"
for test in emit_values chain_check adjoint valuation raw_contract factors pole direct_check jet_check; do
  printf '%s\n' "$test"
  if ! swarm/sw run X324 -u "$lane/$test.py" > "$lane/$test.txt" 2>&1; then
    tail -25 "$lane/$test.txt" | cut -c1-200
    printf 'Failed to run %s.py\n' "$test" >&2
    exit 3
  fi
  tail -1 "$lane/$test.txt" | cut -c1-220
done
for step in lean arithmetic products sparse physical affine; do
  printf '%s\n' "$step"
  if ! bash "$lane/replay_$step.sh" > "$lane/replay_$step.txt" 2>&1; then
    tail -30 "$lane/replay_$step.txt" | cut -c1-200
    printf 'Failed at replay_%s.sh\n' "$step" >&2
    exit 3
  fi
  tail -1 "$lane/replay_$step.txt"
done
printf 'PASS. All generic, pivot, rational and scratch Lean checks completed.\n'
