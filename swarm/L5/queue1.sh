#!/bin/bash
cd /home/d92/Code/mhd
# Raychaudhuri added explicitly: N=3 (save), N=4
SW_TIMEOUT=2400 swarm/sw run L5 swarm/L5/batch_lm.py 3 1.0 0.7 6 800 ray > swarm/L5/batch_N3_ray.txt 2>&1
SW_TIMEOUT=2400 swarm/sw run L5 swarm/L5/batch_lm.py 4 1.0 0.7 6 800 ray > swarm/L5/batch_N4_ray.txt 2>&1
SW_TIMEOUT=2400 swarm/sw run L5 swarm/L5/batch_lm.py 4 1.0 0.7 6 800 ray from:3:swarm/L5/sol_N3_ge_cCVAL_sSEED_ray.npy > swarm/L5/batch_N4_ray_cont.txt 2>&1
# s-gauge
for N in 4 5; do
  SW_TIMEOUT=2400 swarm/sw run L5 swarm/L5/batch_lm.py $N 1.0 0.7 5 800 gs > swarm/L5/batch_N${N}_gs.txt 2>&1
  SW_TIMEOUT=2400 swarm/sw run L5 swarm/L5/batch_lm.py $N 1.0 0.7 5 800 gs es=1.0 > swarm/L5/batch_N${N}_gs_es1.txt 2>&1
done
# plain system: N=4 solutions saved, then continuation to N=5 with C(0) fixed
SW_TIMEOUT=2400 swarm/sw run L5 swarm/L5/batch_lm.py 4 1.0 0.7 10 800 > swarm/L5/batch_N4_plain_save.txt 2>&1
SW_TIMEOUT=2400 swarm/sw run L5 swarm/L5/batch_lm.py 5 1.0 0.7 10 1500 from:4:swarm/L5/sol_N4_ge_cCVAL_sSEED.npy > swarm/L5/batch_N5_cont.txt 2>&1
# box-bounded LM (no escape to infinity)
SW_TIMEOUT=2400 swarm/sw run L5 swarm/L5/batch_lm.py 4 1.0 0.7 8 800 box=3 > swarm/L5/batch_N4_box.txt 2>&1
SW_TIMEOUT=2400 swarm/sw run L5 swarm/L5/batch_lm.py 5 1.0 0.7 8 1000 box=3 > swarm/L5/batch_N5_box.txt 2>&1
SW_TIMEOUT=3000 swarm/sw run L5 swarm/L5/batch_lm.py 6 1.0 0.7 5 1000 gs es=1.0 > swarm/L5/batch_N6_gs_es1.txt 2>&1
SW_TIMEOUT=3000 swarm/sw run L5 swarm/L5/batch_lm.py 6 1.0 0.7 4 1000 gs > swarm/L5/batch_N6_gs.txt 2>&1
for es in 0.05 0.2 0.5; do
  SW_TIMEOUT=3000 swarm/sw run L5 swarm/L5/batch_lm.py 5 1.0 0.7 4 1000 gs es=$es > swarm/L5/batch_N5_gs_es$es.txt 2>&1
done
SW_TIMEOUT=3000 swarm/sw run L5 swarm/L5/batch_lm.py 5 1.0 0.7 6 1500 ray from:4:swarm/L5/sol_N4_ge_cCVAL_sSEED_ray.npy > swarm/L5/batch_N5_ray_cont.txt 2>&1
