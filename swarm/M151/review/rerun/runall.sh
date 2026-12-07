#!/bin/bash
cd /home/d92/Code/mhd
for s in c3_vs_q2 boozer_level3 boozer_gauge degrees jsl_vs_c3 jsl_derive jsl_compare jsl_converse; do
  t0=$(date +%s)
  SW_CORES=0-3 SW_MEM_GB=2 swarm/sw run M151 swarm/M151/review/rerun/$s.py > swarm/M151/review/rerun/$s.out 2>&1
  rc=$?
  t1=$(date +%s)
  echo "$s rc=$rc time=$((t1-t0))s" >> swarm/M151/review/rerun/timing.txt
done
echo ALLDONE >> swarm/M151/review/rerun/timing.txt
