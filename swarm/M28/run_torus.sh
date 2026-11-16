#!/usr/bin/env bash
# R5 experiment chain (run from the repository root): per-torus system, K = 1 (control), 2, 3.
R=swarm/M28/runs
run() { SW_MEM_GB=2 SW_TIMEOUT=$1 swarm/sw run M28 swarm/M28/torus_ode.py $2 $3 $4 $5 $6 600 2>&1 | cut -c1-210 > $R/torus_ode_K$2_$6.txt; }
run 900  1 7 60 11 np
run 1500 2 7 80 11 np
run 900  2 7 30 12 planar_ok
run 2400 3 7 80 11 np
run 1200 3 7 30 12 planar_ok
echo chain finished
