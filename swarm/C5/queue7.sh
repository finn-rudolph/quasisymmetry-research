#!/usr/bin/env bash
# polynomial fields with corrected Killing deflation, then degree-4 harmonics / class II K=4
cd "$(dirname "$0")/../.." || exit 1
for d in 2 3; do
  rm -f swarm/C5/poly_d${d}_defl.json
  SW_TIMEOUT=2400 swarm/sw run C5 swarm/C5/poly_solver.py $d 150 swarm/C5/poly_d${d}_defl.json 1 qs 0.05 0.05 > swarm/C5/poly_d${d}_defl.txt 2>&1
done
rm -f swarm/C5/poly_d2_nodefl.json
SW_TIMEOUT=2400 swarm/sw run C5 swarm/C5/poly_solver.py 2 100 swarm/C5/poly_d2_nodefl.json 2 qs 0 0 > swarm/C5/poly_d2_nodefl.txt 2>&1
echo finished > swarm/C5/queue7a.done
run() { out=$1; shift; SW_TIMEOUT=2400 swarm/sw run C5 swarm/C5/jets3d.py "$@" > "swarm/C5/$out" 2>&1; }
run j3v2_c2_K4_n3_lev0_pi+1.txt 4 3 40 61 0 2 0 1 0.05 0.05
run j3v2_c1_h14_n3_lev3_pi+1.txt 4 3 30 63 1 1 3 1 0 0.05 1,4
run j3v2_c1_h34_n3_lev3_pi+1.txt 4 3 30 64 1 1 3 1 0 0.05 3,4
rm -f swarm/C5/poly_d4_defl.json
SW_TIMEOUT=3000 swarm/sw run C5 swarm/C5/poly_solver.py 4 60 swarm/C5/poly_d4_defl.json 3 qs 0.05 0.05 > swarm/C5/poly_d4_defl.txt 2>&1
echo finished > swarm/C5/queue7.done
