#!/usr/bin/env bash
# usage (from the repository root): swarm/M35/axrun.sh <tag> [timeout s] [max GB] -- [ax1.py options]
# generates the msolve inputs of one (AX_p) slice with ax1.py (under swarm/sw run) and solves them from the plain shell.
tag=$1; to=${2:-600}; gb=${3:-2}; shift 3; [ "${1:-}" = "--" ] && shift
SW_MEM_GB=2 SW_TIMEOUT=3000 swarm/sw run M35 swarm/M35/ax1.py --tag "$tag" "$@" 2>&1 | grep -v "written\|^\[sw\]"
for f in swarm/M35/runs/${tag}_*.ms; do
  [ -f "$f" ] || continue
  swarm/M35/msrun.sh "$f" "$to" "$gb" 2 3 13-15 | sed 's/^msrun: /   /'
  rm -f "$f" "$f.out"
done
