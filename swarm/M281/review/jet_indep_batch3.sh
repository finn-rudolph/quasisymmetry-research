#!/bin/bash
# Referee batch 3: residual-grid check (NTH) and a J^1 / J^2 scan across the (1.3, 1.8) shell at n = 2. From repo root.
run() { SW_CORES=14-15 SW_THREADS=2 SW_TIMEOUT=900 swarm/sw run M281 swarm/M281/review/jet_indep.py "$@"; }
run sol 2 48 2 0.03 1.3 1.8 1.05 768
run sol 2 48 1 0.03 1.3 1.8 1.05 768
for p in 0.010 0.015 0.020 0.025 0.035 0.040 0.045 0.050 0.055 0.060 0.065 0.070; do run sol 2 48 1 $p 1.3 1.8; run sol 2 48 2 $p 1.3 1.8; done
# force-free and (1.0, 1.0): convergence of J^1 in M (the lane's J^1 at M <= 48 was not converged for ff)
run ff 2 80 1 0.02 1.0; run ff 2 96 1 0.02 1.0; run ff 2 80 2 0.02 1.0; run ff 2 96 2 0.02 1.0; run ff 1 80 2 0.02 1.0
run sol 2 64 1 0.03 1.0 1.0; run sol 2 80 1 0.03 1.0 1.0; run sol 2 80 2 0.03 1.0 1.0
run sol 2 64 1 0.03 1.8 2.6; run sol 2 80 1 0.03 1.8 2.6; run sol 2 80 2 0.03 1.8 2.6
