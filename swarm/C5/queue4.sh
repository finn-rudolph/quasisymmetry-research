#!/usr/bin/env bash
# args of jets3d.py: K n nstarts seed fix class level pinorm defl isodefl [hset]
cd "$(dirname "$0")/../.." || exit 1
run() { out=$1; shift; SW_TIMEOUT=1700 swarm/sw run C5 swarm/C5/jets3d.py "$@" > "swarm/C5/$out" 2>&1; }
# class II (finite Fourier along B), deflation = base-line congruence defect k00 (low degree) + isodynamic
run j3v2_c2_K2_n3_lev1_pi+1.txt 2 3 60 41 0 2 1 1 0.05 0.05
run j3v2_c2_K2_n3_lev1_pi-1.txt 2 3 60 42 0 2 1 -1 0.05 0.05
run j3v2_c2_K2_n3_lev0_pi+1.txt 2 3 60 43 0 2 0 1 0.05 0.05
run j3v2_c2_K2_n3_lev0_pi-1.txt 2 3 60 44 0 2 0 -1 0.05 0.05
run j3v2_c2_K3_n3_lev1_pi+1.txt 3 3 60 45 0 2 1 1 0.05 0.05
run j3v2_c2_K3_n3_lev1_pi-1.txt 3 3 60 46 0 2 1 -1 0.05 0.05
run j3v2_c2_K3_n3_lev0_pi+1.txt 3 3 60 47 0 2 0 1 0.05 0.05
run j3v2_c2_K3_n3_lev0_pi-1.txt 3 3 60 48 0 2 0 -1 0.05 0.05
# class I, harmonics {1,3} and {2,3} only, weakest level 3 (implies all stronger levels)
run j3v2_c1_h13_n3_lev3_pi+1.txt 3 3 40 51 1 1 3 1 0 0.05 1,3
run j3v2_c1_h13_n3_lev3_pi-1.txt 3 3 40 52 1 1 3 -1 0 0.05 1,3
run j3v2_c1_h23_n3_lev3_pi+1.txt 3 3 40 53 1 1 3 1 0 0.05 2,3
run j3v2_c1_h23_n3_lev3_pi-1.txt 3 3 40 54 1 1 3 -1 0 0.05 2,3
run j3v2_c1_h123_n3_lev3_pi+1.txt 3 3 40 55 1 1 3 1 0 0.05
run j3v2_c1_h123_n3_lev3_pi-1.txt 3 3 40 56 1 1 3 -1 0 0.05
echo finished > swarm/C5/queue4.done
