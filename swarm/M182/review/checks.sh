#!/bin/bash
# From repository root, with the public inputs in M182/scratch/public.
set -euo pipefail
export SW_MEM_GB=2 SW_THREADS=1 SW_CORES=0-3 MALLOC_ARENA_MAX=2
d=swarm/M182/review
{ time bash "$d"/replay.sh; } > "$d"/replay.txt 2>&1
for test in topology bounce decisions diagnostics; do
  if [[ "$test" == diagnostics ]]; then export SW_THREADS=4; fi
  { time swarm/sw run M182 -u "$d/$test.py"; } > "$d/$test.txt" 2>&1
done
echo "Checks finished"
