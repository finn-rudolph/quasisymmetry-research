#!/usr/bin/env bash
# sequential queue of jets3d searches; args of jets3d.py: K n nstarts seed fix class strong pinorm defl isodefl
cd "$(dirname "$0")/../.." || exit 1
run() { out=$1; shift; SW_TIMEOUT=1700 swarm/sw run C5 swarm/C5/jets3d.py "$@" > "swarm/C5/$out" 2>&1; }
run j3_c1_K1_n4_weak_pi+1.txt 1 4 40 11 0 1 0 1 0 0.05
run j3_c1_K1_n4_weak_pi-1.txt 1 4 40 12 0 1 0 -1 0 0.05
run j3_c1_K2_n3_weak_pi+1.txt 2 3 60 13 1 1 0 1 0 0.05
run j3_c1_K2_n3_weak_pi-1.txt 2 3 60 14 1 1 0 -1 0 0.05
run j3_c1_K3_n3_strong_pi+1.txt 3 3 40 15 1 1 1 1 0 0.05
run j3_c1_K3_n3_strong_pi-1.txt 3 3 40 16 1 1 1 -1 0 0.05
echo finished > swarm/C5/queue1.done
