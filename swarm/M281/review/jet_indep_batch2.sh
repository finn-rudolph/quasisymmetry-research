#!/bin/bash
# Referee batch 2 for jet_indep.py: coordinate centre, other families, near axis, force-free, high n. From repo root.
run() { SW_CORES=14-15 SW_THREADS=2 SW_TIMEOUT=900 swarm/sw run M281 swarm/M281/review/jet_indep.py "$@"; }
for RC in 1.00 1.10; do run sol 2 48 1 0.03 1.3 1.8 $RC; run sol 2 48 2 0.03 1.3 1.8 $RC; run sol 1 48 2 0.03 1.3 1.8 $RC; done
run sol 2 48 1 0.03 1.0 1.0; run sol 2 48 2 0.03 1.0 1.0
run sol 2 48 1 0.03 1.8 2.6; run sol 2 48 2 0.03 1.8 2.6; run sol 3 48 2 0.06 1.8 2.6
run sol 2 48 2 0.005 1.3 1.8 1.02; run sol 2 64 2 0.005 1.3 1.8 1.02; run sol 1 64 2 0.005 1.3 1.8 1.02
run ff 1 48 2 0.02 1.0; run ff 2 48 1 0.02 1.0; run ff 2 64 1 0.02 1.0; run ff 2 48 2 0.02 1.0; run ff 2 64 2 0.02 1.0
run sol 10 64 1 0.03 1.3 1.8; run sol 10 80 1 0.03 1.3 1.8; run sol 10 64 2 0.03 1.3 1.8; run sol 10 80 2 0.03 1.3 1.8
SW_CORES=14-15 SW_THREADS=2 SW_TIMEOUT=900 swarm/sw run M281 swarm/M281/review/jet_indep_res.py 2 48 2 3 1.3 1.8 0.04 0.075
