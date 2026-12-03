#!/usr/bin/env bash
# Referee: second-prime reruns of the mod-p checks (alt 1, alt 2 direct). Outputs in swarm/X75/review/.
cd /home/d92/Code/mhd
O=swarm/X75/review; S=/tmp/claude-1000/s/095860134357/scratchpad/x75ms; P=65519
log=$O/second_prime.log; : > $log
SW_MEM_GB=3 SW_TIMEOUT=1500 swarm/sw run X75 $O/alt2_direct_modp.py $P $S > $O/alt2_direct_modp_$P.txt 2>&1
grep -- "->" $O/alt2_direct_modp_$P.txt | cut -c1-300 >> $log
r() { out=$1; shift; SW_MEM_GB=3 SW_TIMEOUT=900 swarm/sw run X75 $O/alt1_frenet.py "$@" --prime $P --msolve $S/$out.ms > $O/${out}.txt 2>&1; grep -v "^row" $O/${out}.txt | grep -E "msolve char|CONSTANT|killed|Error" | cut -c1-300 >> $log; }
r alt1_bounded_R1_N6_p$P bounded 1 6
r alt1_bounded_R2_N6_p$P bounded 2 6
r alt1_sqrt_R43_Z2_N6_p$P sqrt 4/3 6 --Z 2
r alt1_sqrt_R43_Zm2_N6_p$P sqrt 4/3 6 --Z -2
r alt1_sqrt_R2_Zfree_N4_p$P sqrt 2 4
r alt1_sqrt_R2_Z1_d2_N8_p$P sqrt 2 8 --d 2 --Z 1
r alt1_sqrt_R2_Zm1_d2_N8_p$P sqrt 2 8 --d 2 --Z -1
r alt1_sqrt_R2_Z2_d5_N20_p$P sqrt 2 20 --d 5 --Z 2
r alt1_sqrt_R2_Zm2_d5_N20_p$P sqrt 2 20 --d 5 --Z -2
r alt1_zero_half_X_p$P zero 0 7 --p 1 --XL X
r alt1_zero_half_L_p$P zero 0 7 --p 1 --XL L
r alt1_zero_rone_X_p$P zero 0 6 --p 2 --XL X
r alt1_zero_rone_L_p$P zero 0 6 --p 2 --XL L
echo DONE >> $log
