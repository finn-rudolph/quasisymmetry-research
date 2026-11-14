#!/bin/bash
cd /home/d92/Code/mhd
export SW_TIMEOUT=10800 SW_MEM_GB=4
swarm/sw run L5 swarm/L5/chain.py 6 swarm/L5/chain_h8_N6.npy 10 hh8 homo=10 fev=800 > swarm/L5/chain_hh8.txt 2>&1
