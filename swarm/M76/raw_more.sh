#!/bin/bash
# Last updated 2026-11-23 08:59 by M76 (Claude Opus 5.5)
# Footing, second batch: stage 1 at K+1 (seeds 0,1) on g/h = -8, 8 and h0 = 0 (K = 6, 6, 5), then g = 2h
# (stage 1 at K = 9 and K = 10, seeds 0,1; stage 2 at K = 1, seeds 0-3). Run from the repository root after raw_all.sh.
T15=s1v,s2v,s3v,s4v,s5v,nr2,nr3,nr4,nr5,nr6,ni2,ni3,ni4,ni5,ni6
R6=s6v,s7v,nr7,nr8,ni7,ni8
T13=s1v,s2v,s3v,s4v,nr2,nr3,nr4,nr5,nr6,ni2,ni3,ni4,ni5
S=swarm/M76/scratch
SW_TIMEOUT=2000 swarm/sw run M76 swarm/M76/uelim2.py raw:g_m8 6 0,1 $T15 - > $S/raw_g_m8_st1_K6_0-1.log 2>&1
SW_TIMEOUT=2000 swarm/sw run M76 swarm/M76/uelim2.py raw:g_8 6 0,1 $T15 - > $S/raw_g_8_st1_K6_0-1.log 2>&1
SW_TIMEOUT=2000 swarm/sw run M76 swarm/M76/uelim2.py raw:hzero 5 0,1 $T13 - > $S/raw_hzero_st1_K5_0-1.log 2>&1
SW_TIMEOUT=2000 swarm/sw run M76 swarm/M76/uelim2.py raw:g_2 1 0,1,2,3 $R6 $T15 > $S/raw_g_2_st2_0-1-2-3.log 2>&1
SW_TIMEOUT=3000 swarm/sw run M76 swarm/M76/uelim2.py raw:g_2 10 0,1 $T15 - > $S/raw_g_2_st1_K10_0-1.log 2>&1
SW_TIMEOUT=3000 swarm/sw run M76 swarm/M76/uelim2.py raw:g_2 9 0,1 $T15 - > $S/raw_g_2_st1_K9_0-1.log 2>&1
