#!/usr/bin/env bash
cd "$(git rev-parse --show-toplevel)"
R=swarm/M293/review
SW_MEM_GB=3 SW_TIMEOUT=2400 timeout 2500 swarm/sw run M293 $R/hybrid.py 15 1800 0 > $R/hybrid_15.txt 2>&1; echo "EXIT $?" >> $R/hybrid_15.txt
SW_MEM_GB=3 SW_TIMEOUT=3000 timeout 3100 swarm/sw run M293 $R/ind.py -1/6 6 0 2700 > $R/ind_m1_6_L6.txt 2>&1; echo "EXIT $?" >> $R/ind_m1_6_L6.txt
