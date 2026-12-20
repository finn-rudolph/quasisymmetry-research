#!/usr/bin/env bash
cd "$(git rev-parse --show-toplevel)"
R=swarm/M293/review
SW_MEM_GB=3 SW_TIMEOUT=1800 timeout 1900 swarm/sw run M293 $R/hybrid_lin.py 12 900 0 > $R/hybrid_lin_12.txt 2>&1; echo "EXIT $?" >> $R/hybrid_lin_12.txt
SW_MEM_GB=3 SW_TIMEOUT=3500 timeout 3550 swarm/sw run M293 $R/ind.py -1/6 6 0 3300 > $R/ind_m1_6_L6.txt 2>&1; echo "EXIT $?" >> $R/ind_m1_6_L6.txt
