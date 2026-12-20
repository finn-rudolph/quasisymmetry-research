#!/bin/bash
# Referee batch for jet_indep.py (decisive cases of M281 linear.md Sec. 5). Run from the repository root.
for args in "sol 1 48 2 0.03 1.3 1.8" \
            "sol 2 32 1 0.03 1.3 1.8" "sol 2 48 1 0.03 1.3 1.8" "sol 2 64 1 0.03 1.3 1.8" "sol 2 80 1 0.03 1.3 1.8" \
            "sol 2 32 2 0.03 1.3 1.8" "sol 2 48 2 0.03 1.3 1.8" "sol 2 64 2 0.03 1.3 1.8" "sol 2 80 2 0.03 1.3 1.8" \
            "sol 3 48 2 0.03 1.3 1.8" "sol 3 64 2 0.03 1.3 1.8" "sol 4 48 2 0.03 1.3 1.8" "sol 4 64 2 0.03 1.3 1.8" \
            "sol 6 64 2 0.03 1.3 1.8" "sol 6 80 2 0.03 1.3 1.8"; do
  SW_CORES=14-15 SW_THREADS=2 SW_TIMEOUT=900 swarm/sw run M281 swarm/M281/review/jet_indep.py $args
done
