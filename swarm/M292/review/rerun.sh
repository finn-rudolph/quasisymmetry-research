#!/usr/bin/env bash
# Referee rerun of M292's scripts (from the repository root), one at a time on core 4.
# Output: swarm/M292/review/rerun/<name>.txt, then diff against the lane's transcript.
cd "$(dirname "$0")/../../.." || exit 1
out=swarm/M292/review/rerun
for s in "$@"; do
  n=$(basename "$s" .py); args=""
  case $n in meetings) args=400 ;; esac
  t0=$(date +%s)
  if [ "$n" = edge ]; then to=1500; else to=900; fi
  SW_CORES=4 SW_THREADS=1 SW_TIMEOUT=$to swarm/sw run M292 swarm/M292/$s $args > $out/$n.txt 2> $out/$n.err
  st=$?
  t1=$(date +%s)
  ref=swarm/M292/${s%.py}.txt
  if cmp -s $out/$n.txt $ref; then d=identical; else d="differs ($(diff $out/$n.txt $ref | grep -c '^[<>]') lines)"; fi
  echo "$s status=$st time=$((t1-t0))s vs transcript: $d" >> $out/SUMMARY.txt
done
