#!/usr/bin/env bash
# args of jets3d.py: K n nstarts seed fix class level pinorm defl isodefl [hset]
cd "$(dirname "$0")/../.." || exit 1
run() { out=$1; shift; SW_TIMEOUT=1700 swarm/sw run C5 swarm/C5/jets3d.py "$@" > "swarm/C5/$out" 2>&1; }
# class I, K=2, weakest closed-line level (C, D, Jacobian per line): answers C3's ASK for u-orbits of degree 2
run j3_c1_K2_n3_lev3_pi+1.txt 2 3 60 21 1 1 3 1 0 0.05
run j3_c1_K2_n3_lev3_pi-1.txt 2 3 60 22 1 1 3 -1 0 0.05
# class II (finite Fourier along B, closed isochronous lines), K=2, Killing + isodynamic deflation, levels 1, 0
run j3_c2_K2_n3_lev1_pi+1.txt 2 3 60 25 0 2 1 1 0.05 0.05
run j3_c2_K2_n3_lev1_pi-1.txt 2 3 60 26 0 2 1 -1 0.05 0.05
run j3_c2_K2_n3_lev0_pi+1.txt 2 3 60 29 0 2 0 1 0.05 0.05
run j3_c2_K2_n3_lev0_pi-1.txt 2 3 60 30 0 2 0 -1 0.05 0.05
# class I, K=1, deep jets, weakest level: are there non-Killing solutions at n=6?
run j3_c1_K1_n6_lev3_pi+1.txt 1 6 30 23 0 1 3 1 0 0.05
run j3_c1_K1_n6_lev3_pi-1.txt 1 6 30 24 0 1 3 -1 0 0.05
echo finished > swarm/C5/queue2.done
