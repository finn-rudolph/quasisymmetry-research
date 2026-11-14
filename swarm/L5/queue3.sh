#!/bin/bash
cd /home/d92/Code/mhd
export SW_TIMEOUT=7200 SW_MEM_GB=4
for sd in 8 1 7; do
  swarm/sw run L5 swarm/L5/chain.py 5 swarm/L5/sol_N5_ge_c0.7_s$sd.npy 8 s$sd fev=800 > swarm/L5/chain_s$sd.txt 2>&1
done
