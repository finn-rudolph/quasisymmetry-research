#!/bin/bash
# Referee: J^1, J^2 (second engine) at the two further k = 2 exceptional tori of Solov'ev (1.3, 1.8) (m45_root2.txt).
cd "$(dirname "$0")/../../.."
R="env SW_CORES=14-15 SW_THREADS=2 SW_TIMEOUT=900 swarm/sw run M281 swarm/M281/review/jet_indep.py"
for p in 0.0273086053 0.0159407170; do
  $R sol 2 48 1 $p 1.3 1.8
  $R sol 2 48 2 $p 1.3 1.8
  $R sol 2 64 2 $p 1.3 1.8
done
