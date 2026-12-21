#!/usr/bin/env bash
# Referee helper: elaborate one module against the merged olean tree of the shadow copy.
# usage: lean1.sh <root dir> <source file> <olean out>   (run from the repository root)
set -uo pipefail
T=/tmp/claude-1000/s/540343430912/scratchpad/tree
P=$(git -C "$(dirname "$0")" rev-parse --show-toplevel)/lean-pressure/.lake/packages
LP=""
for p in Cli batteries Qq aesop proofwidgets importGraph LeanSearchClient plausible mathlib; do LP="$LP$P/$p/.lake/build/lib/lean:"; done
export LEAN_PATH="${LP}$T/out:$T/swarm/X324/scratch"
mkdir -p "$(dirname "$3")"
exec swarm/sw lean-pressure X324 lean -R "$1" -o "$3" "$2"
