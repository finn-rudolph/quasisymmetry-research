#!/usr/bin/env bash
cd "$(dirname "$0")/../.." || exit 1
until [ -f swarm/C5/queue5.done ]; do sleep 10; done
run() { out=$1; shift; SW_TIMEOUT=2400 swarm/sw run C5 swarm/C5/jets3d.py "$@" > "swarm/C5/$out" 2>&1; }
# class II K=4 (oscillator-type patterns with frequency 4, e.g. N=3 field-period content), weakest level
run j3v2_c2_K4_n3_lev0_pi+1.txt 4 3 40 61 0 2 0 1 0.05 0.05
run j3v2_c2_K4_n3_lev0_pi-1.txt 4 3 40 62 0 2 0 -1 0.05 0.05
# class I harmonics {1,4}, {3,4} at weakest level
run j3v2_c1_h14_n3_lev3_pi+1.txt 4 3 30 63 1 1 3 1 0 0.05 1,4
run j3v2_c1_h34_n3_lev3_pi+1.txt 4 3 30 64 1 1 3 1 0 0.05 3,4
SW_TIMEOUT=3000 swarm/sw run C5 swarm/C5/poly_solver.py 4 60 swarm/C5/poly_d4_defl.json 3 qs 0.05 0.05 > swarm/C5/poly_d4_defl.txt 2>&1
echo finished > swarm/C5/queue6.done
