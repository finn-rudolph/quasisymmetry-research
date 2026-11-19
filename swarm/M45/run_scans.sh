#!/usr/bin/env bash
# M45: scans of rho_k(s) for several k (float64 monodromy). Usage: swarm/M45/run_scans.sh
cd "$(dirname "$0")/../.." || exit 1
for k in 4 5 6 1; do
  swarm/sw run M45 swarm/M45/scan.py $k 0.01 0.80 159 > swarm/M45/runs/scan2_k$k.txt 2>&1
done
