#!/bin/bash
# M127: the odd-degree P probes (targets eps^A s^C r2 and eps^A b^I g^C r2 with C, I + C odd). From the repo root.
cd "$(dirname "$0")/../.."
p(){ tag=$1; shift; ( time M127_MAXGB=3.1 SW_CORES=16-19 SW_MEM_GB=4 SW_TIMEOUT=3000 swarm/sw run M127 swarm/M127/pprobe.py "$@" --parity 1 --threads 4 ) > swarm/M127/logs/$tag.txt 2>&1; echo "== $tag"; grep "RESULT\|real\|failed\|Killed\|rror" swarm/M127/logs/$tag.txt | cut -c1-330; }
for N in 21 23 25 27; do p P_line11_N$N 1:1 $N; done
for N in 21 23 25 27; do p P_line01_N$N 0:1 $N; done
Z=t2j1,t3j1,t4j1,t5j1,t6j1
for N in 21 23 25; do p P_model_allt0_line01_N$N 0:1 $N --raw swarm/M120/lane/raw29.json --zero $Z; done
for N in 27 29 31; do p P_model_allt0_univ_N$N univ $N --raw swarm/M120/lane/raw29.json --zero $Z; done
Z=t2j1,t3j1
for N in 23 25 27 29; do p P_model_t23_line01_N$N 0:1 $N --raw swarm/M120/lane/raw29.json --zero $Z; done
for N in 29; do p P_model_t23_univ_N$N univ $N --raw swarm/M120/lane/raw29.json --zero $Z; done
p P_univ_N25 univ 25
