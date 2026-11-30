#!/usr/bin/env bash
# M123: exact ray certificates one after another (lane/run_family.sh; each run < 1 h under swarm/sw run).
# usage (repository root): bash swarm/M123/lane/ray_queue.sh "TAG|e Qh Qg Qs e" ["TAG|..." ...]
#   e.g. bash swarm/M123/lane/ray_queue.sh "ray11m2|e 1 1 (-2) e" "ray132|e 1 3 2 e"
# Writes scratch/lane/cert/TAG_run.txt per ray and prints the result lines.
set -u
for spec in "$@"; do
  TAG=${spec%%|*}; FAM=${spec#*|}
  SW_MEM_GB=5 bash swarm/M123/lane/run_family.sh "$TAG" 22 "$FAM" --weights 4,3,2,2,1,1 --solve --s32 --lean --batch 400 \
      > swarm/M123/scratch/lane/cert/${TAG}_run.txt 2>&1
  echo "== $TAG"
  grep -E "RESULT|EXACT|CERTIFICATE OK|FAILED" swarm/M123/scratch/lane/cert/${TAG}_run.txt | cut -c1-200
done
