#!/usr/bin/env bash
# Referee: alt-1 (hF != 0) Puiseux denominators not singled out by the lane's indicial analysis, tested directly
# in the referee's engine with all powers of s = t^(1/d) (sample check of the indicial step). Mod 65521.
cd /home/d92/Code/mhd
O=swarm/X75/review; S=/tmp/claude-1000/s/095860134357/scratchpad/x75ms; P=65521
log=$O/denominators.log; : > $log
r() { out=$1; shift; SW_MEM_GB=3 SW_TIMEOUT=900 swarm/sw run X75 $O/alt1_frenet.py "$@" --prime $P --msolve $S/$out.ms > $O/${out}.txt 2>&1; grep -v "^row" $O/${out}.txt | grep -E "msolve char|CONSTANT|killed|Error" | cut -c1-300 >> $log; }
r den_sqrt_R2_Zfree_d2_N8 sqrt 2 8 --d 2
r den_sqrt_R2_Z2_d3_N12 sqrt 2 12 --d 3 --Z 2
r den_sqrt_R2_Z1_d3_N12 sqrt 2 12 --d 3 --Z 1
r den_sqrt_R43_Z2_d2_N8 sqrt 4/3 8 --d 2 --Z 2
r den_bounded_R1_d2_N10 bounded 1 10 --d 2
r den_bounded_R2_d2_N10 bounded 2 10 --d 2
echo DONE >> $log
