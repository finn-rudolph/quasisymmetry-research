#!/bin/bash
cd /home/d92/Code/mhd
export SW_TIMEOUT=7200 SW_MEM_GB=4
swarm/sw run L5 swarm/L5/chain.py 5 swarm/L5/sol_N5_ge_c0.7_s8.npy 6 h8 homo=10 fev=800 > swarm/L5/chain_h8.txt 2>&1
swarm/sw run L5 swarm/L5/chain.py 7 swarm/L5/chain_s4_N7.npy 8 h4 homo=10 fev=1000 > swarm/L5/chain_h4.txt 2>&1
bash swarm/L5/queue4.sh
