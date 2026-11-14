#!/bin/bash
# s-gauge calibration chains: es = 0 (contains symmetric jets), 0.05, 1.0; N=4 random starts, then chain to N=8
cd /home/d92/Code/mhd
export SW_TIMEOUT=7200 SW_MEM_GB=4
for es in 0.0 0.05 1.0; do
  swarm/sw run L5 swarm/L5/batch_lm.py 4 1.0 0.7 3 800 gs es=$es > swarm/L5/batch_N4_gs_es$es.txt 2>&1
  f=$(ls swarm/L5/sol_N4_gs_c0.7_s*_es$es.npy 2>/dev/null | head -1)
  [ -n "$f" ] && swarm/sw run L5 swarm/L5/chain.py 4 $f 8 gs$es gs es=$es fev=800 > swarm/L5/chain_gs$es.txt 2>&1
done
