#!/usr/bin/env bash
# args of jets3d.py: K n nstarts seed fix class level pinorm defl isodefl [hset]
cd "$(dirname "$0")/../.." || exit 1
run() { out=$1; shift; SW_TIMEOUT=1700 swarm/sw run C5 swarm/C5/jets3d.py "$@" > "swarm/C5/$out" 2>&1; }
# class II, K=3 (first degree where field lines on a surface need not be congruent), levels 1 (strong) and 0 (weak)
run j3_c2_K3_n3_lev1_pi+1.txt 3 3 50 31 0 2 1 1 0.05 0.05
run j3_c2_K3_n3_lev1_pi-1.txt 3 3 50 32 0 2 1 -1 0.05 0.05
run j3_c2_K3_n3_lev0_pi+1.txt 3 3 50 33 0 2 0 1 0.05 0.05
run j3_c2_K3_n3_lev0_pi-1.txt 3 3 50 34 0 2 0 -1 0.05 0.05
# class I, harmonics {1,3} and {2,3} only, weakest level 3
run j3_c1_K3_h13_n3_lev3_pi+1.txt 3 3 40 35 1 1 3 1 0 0.05 1,3
run j3_c1_K3_h13_n3_lev3_pi-1.txt 3 3 40 36 1 1 3 -1 0 0.05 1,3
run j3_c1_K3_h23_n3_lev3_pi+1.txt 3 3 40 37 1 1 3 1 0 0.05 2,3
run j3_c1_K3_h23_n3_lev3_pi-1.txt 3 3 40 38 1 1 3 -1 0 0.05 2,3
# polynomial Cartesian fields with Killing and isodynamic deflation
for d in 2 3; do
  SW_TIMEOUT=1700 swarm/sw run C5 swarm/C5/poly_solver.py $d 150 swarm/C5/poly_d${d}_defl.json 1 qs 0.05 0.05 > swarm/C5/poly_d${d}_defl.txt 2>&1
done
echo finished > swarm/C5/queue3.done
