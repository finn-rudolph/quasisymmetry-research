#!/usr/bin/env bash
# nonlinear checks of the M = 1 table and remainders: j = 2..7, two seeds, stages 0..3
cd "$(dirname "$0")/../.."
for j in 2 3 4 5 6 7; do for seed in 1 2; do for st in 0 1 2 3; do
  SW_MEM_GB=2 swarm/sw run M34 swarm/M34/f4_check.py swarm/M34/runs/s1_M1_K5_C5_NA4.pkl $j $seed $st 2>&1 | grep -v '^\[sw\]'
done; done; done
