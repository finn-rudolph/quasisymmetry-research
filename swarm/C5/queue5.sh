#!/usr/bin/env bash
cd "$(dirname "$0")/../.." || exit 1
until [ -f swarm/C5/queue4.done ]; do sleep 10; done
for d in 2 3; do
  SW_TIMEOUT=2400 swarm/sw run C5 swarm/C5/poly_solver.py $d 150 swarm/C5/poly_d${d}_defl.json 1 qs 0.05 0.05 > swarm/C5/poly_d${d}_defl.txt 2>&1
done
SW_TIMEOUT=2400 swarm/sw run C5 swarm/C5/poly_solver.py 2 100 swarm/C5/poly_d2_nodefl.json 2 qs 0 0 > swarm/C5/poly_d2_nodefl.txt 2>&1
echo finished > swarm/C5/queue5.done
