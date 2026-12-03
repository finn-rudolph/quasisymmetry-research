#!/usr/bin/env bash
# Referee's alternative-1 runs (sequential). Outputs in swarm/X75/review/.
cd /home/d92/Code/mhd
O=swarm/X75/review
r() { out=$1; shift; SW_MEM_GB=2 SW_TIMEOUT=900 swarm/sw run X75 swarm/X75/review/alt1_frenet.py "$@" > $O/$out.txt 2>&1; grep -v "^row" $O/$out.txt | grep -E "msolve char|CONSTANT|char 0|killed|Error" | cut -c1-300 >> $O/alt1_runs.log; }
: > $O/alt1_runs.log
r alt1_bounded_R2_N6 bounded 2 6 --prime 65521 --msolve $O/scratch/a1_b2.ms
r alt1_sqrt_R43_Z2_N6 sqrt 4/3 6 --Z 2 --prime 65521 --msolve $O/scratch/a1_s43.ms
r alt1_sqrt_R43_Zm2_N6 sqrt 4/3 6 --Z -2 --prime 65521 --msolve $O/scratch/a1_s43m.ms
r alt1_sqrt_R2_Zfree_N5 sqrt 2 5 --prime 65521 --msolve $O/scratch/a1_s2.ms
r alt1_sqrt_R2_Z1_d2_N8 sqrt 2 8 --d 2 --Z 1 --prime 65521 --msolve $O/scratch/a1_s2z1.ms
r alt1_sqrt_R2_Zm1_d2_N8 sqrt 2 8 --d 2 --Z -1 --prime 65521 --msolve $O/scratch/a1_s2zm1.ms
echo DONE >> $O/alt1_runs.log
