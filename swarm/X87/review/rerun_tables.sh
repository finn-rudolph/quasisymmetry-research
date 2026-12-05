#!/usr/bin/env bash
# Rerun X87's place certificates on a copy (fresh scratch/), transcripts into swarm/X87/review/.
cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)" || exit 1
out=swarm/X87/review
for job in "zero_table.py --build" "pole_table.py --build" "zero_face.py"; do
  name=$(echo "$job" | tr ' .-' '___')
  t0=$(date +%s)
  SW_CORES=8-11 SW_MEM_GB=4 SW_TIMEOUT=3000 swarm/sw run X87 /tmp/claude-1000/s/095860134357/scratchpad/x87copy/$job > "$out/rerun_$name.txt" 2>&1
  echo "$job: exit $?, $(( $(date +%s) - t0 )) s" >> "$out/rerun_tables_times.txt"
done
echo ALLDONE >> "$out/rerun_tables_times.txt"
