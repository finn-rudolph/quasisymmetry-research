#!/usr/bin/env bash
# R5 experiment chain 2 (rank guard 'rk'): K = 1 control, K = 2, K = 3; run from the repository root.
R=swarm/M28/runs
run() { SW_MEM_GB=2 SW_TIMEOUT=$1 swarm/sw run M28 swarm/M28/torus_ode.py $2 $3 $4 $5 rk 600 2>&1 | cut -c1-230 > $R/torus_ode_K$2_rk.txt; }
run 600  1 7 40 21
run 1500 2 7 80 21
run 3000 3 7 100 21
echo chain finished
