#!/usr/bin/env bash
cd "$(git rev-parse --show-toplevel)"
for g in -3 7/5 -1/7 -1 -1/13 -29/16; do
  f=swarm/M293/review/ind_$(echo $g | tr '/-' '_m')_L6.txt
  SW_MEM_GB=3 SW_TIMEOUT=1500 timeout 1600 swarm/sw run M293 swarm/M293/review/ind.py $g 6 0 900 > $f 2>&1; echo "EXIT $?" >> $f
done
