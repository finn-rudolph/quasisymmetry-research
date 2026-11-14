#!/bin/bash
# Priority queue (do not edit while running). Results in swarm/L5/batch_*.txt
cd /home/d92/Code/mhd
R="swarm/sw run L5 swarm/L5/batch_lm.py"
export SW_TIMEOUT=3000
$R 4 1.0 0.7 10 800 > swarm/L5/batch_N4_plain_save.txt 2>&1
$R 5 1.0 0.7 10 1500 from:4:swarm/L5/sol_N4_ge_cCVAL_sSEED.npy > swarm/L5/batch_N5_cont.txt 2>&1
$R 5 1.0 0.7 6 1500 ray from:4:swarm/L5/sol_N4_ge_cCVAL_sSEED_ray.npy > swarm/L5/batch_N5_ray_cont.txt 2>&1
$R 5 1.0 0.7 4 1000 gs > swarm/L5/batch_N5_gs.txt 2>&1
for es in 1.0 0.2 0.05; do
  $R 5 1.0 0.7 4 1000 gs es=$es > swarm/L5/batch_N5_gs_es$es.txt 2>&1
done
$R 5 1.0 0.7 6 1000 box=3 > swarm/L5/batch_N5_box.txt 2>&1
