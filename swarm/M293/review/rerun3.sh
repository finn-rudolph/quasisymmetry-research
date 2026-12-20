#!/usr/bin/env bash
cd "$(git rev-parse --show-toplevel)"
R=swarm/M293/review
SW_MEM_GB=3 SW_TIMEOUT=2400 timeout 2500 swarm/sw run M293 $R/hybrid.py 15 1800 0 > $R/hybrid_15.txt 2>&1; echo "EXIT $?" >> $R/hybrid_15.txt
SW_MEM_GB=3 SW_TIMEOUT=1800 timeout 1900 swarm/sw run M293 $R/ind2.py -1/4 6 2 0 1200 > $R/ind2_m1_4_den2.txt 2>&1; echo "EXIT $?" >> $R/ind2_m1_4_den2.txt
SW_MEM_GB=3 SW_TIMEOUT=1800 timeout 1900 swarm/sw run M293 $R/ind.py -1/6 6 32003 1200 > $R/ind_m1_6_L6_p32003.txt 2>&1; echo "EXIT $?" >> $R/ind_m1_6_L6_p32003.txt
