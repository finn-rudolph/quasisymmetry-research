#!/bin/bash
cd /home/d92/Code/mhd
for sd in 2 3 4; do
  M18_FIXCROSS=1 SW_TIMEOUT=1500 swarm/sw run M18 swarm/M18/inv_cont.py $sd 10 4 > swarm/M18/runs/inv_cont_s${sd}.txt 2>&1
  SW_TIMEOUT=900 swarm/sw run M18 swarm/M18/trace_inv.py swarm/M18/runs/inv_s${sd}_L10.npy 0.01 0 -1 r11_s${sd} > swarm/M18/runs/r11_s${sd}.txt 2>&1
done
