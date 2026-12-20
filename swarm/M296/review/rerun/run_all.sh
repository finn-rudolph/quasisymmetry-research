#!/usr/bin/env bash
# Referee rerun of M296's key scripts on a copy (scratch paths redirected to scratch/M296_review).
cd "$(git rev-parse --show-toplevel)"
L=swarm/M296/review/rerun
for s in zeromode sixrow_lin symbol_rank frames rawcols gop def_lin def_lin2 def_rank; do
  t0=$(date +%s)
  SW_CORES=2-3 SW_MEM_GB=3 SW_TIMEOUT=1500 swarm/sw run M296 $L/$s.py > $L/$s.out 2>&1
  st=$?
  echo "$s status=$st time=$(( $(date +%s)-t0 ))s" >> $L/times.txt
done
t0=$(date +%s); SW_CORES=2-3 SW_MEM_GB=3 SW_TIMEOUT=1500 swarm/sw run M296 $L/second.py V > $L/second_V.out 2>&1; echo "second V status=$? time=$(( $(date +%s)-t0 ))s" >> $L/times.txt
t0=$(date +%s); SW_CORES=2-3 SW_MEM_GB=3 SW_TIMEOUT=1500 swarm/sw run M296 $L/second.py D > $L/second_D.out 2>&1; echo "second D status=$? time=$(( $(date +%s)-t0 ))s" >> $L/times.txt
echo ALLDONE >> $L/times.txt
