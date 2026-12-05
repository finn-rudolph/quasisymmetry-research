#!/usr/bin/env bash
# Rerun the lane's key scripts; transcripts and times into swarm/X87/review/.
cd "$(dirname "$0")/../../.." || exit 1
out=swarm/X87/review
for job in "rank_check.py" "controls.py helix" "controls.py g0" "controls.py double"; do
  name=$(echo "$job" | tr ' .' '__')
  t0=$(date +%s)
  SW_CORES=8-11 SW_MEM_GB=3 SW_TIMEOUT=1800 swarm/sw run X87 swarm/X87/$job > "$out/rerun_$name.txt" 2>&1
  st=$?
  echo "$job: exit $st, $(( $(date +%s) - t0 )) s" >> "$out/rerun_times.txt"
done
echo ALLDONE >> "$out/rerun_times.txt"
