#!/usr/bin/env bash
# Rerun the lane's session-2 scripts on a clean copy of the committed files (/tmp/x87s2, from git archive HEAD).
# Transcripts and times into swarm/X87/review/s2/.
cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)" || exit 1
out=swarm/X87/review/s2
src=/tmp/x87s2/swarm/X87
: > "$out/rerun_times.txt"
for job in "bounded_residues.py" "bounded_one.py" "jet_precision.py" "bounded_six.py" "half_m23.py" "half_control.py" \
           "g0_local.py" "fast_indicial.py" "spin_edge.py" "reduced_m23.py" "reduced_pole_faces.py" "fast_pole.py 7 --order 4"; do
  name=$(echo "$job" | tr ' .-' '___')
  t0=$(date +%s)
  SW_CORES=8-11 SW_MEM_GB=3 SW_TIMEOUT=2400 swarm/sw run X87 $src/$job > "$out/rerun_$name.txt" 2>&1
  st=$?
  echo "$job: exit $st, $(( $(date +%s) - t0 )) s" >> "$out/rerun_times.txt"
done
echo ALLDONE >> "$out/rerun_times.txt"
