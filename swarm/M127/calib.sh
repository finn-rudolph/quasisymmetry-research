#!/bin/bash
# M127: calibration runs (the D controls reproduce M120's P3; the P model lines at even degrees) and the size scans.
# From the repo root: bash swarm/M127/calib.sh > swarm/M127/logs/calib_summary.txt
cd "$(dirname "$0")/../.."
p(){ tag=$1; shift; ( time M127_MAXGB=3.1 SW_CORES=16-19 SW_MEM_GB=4 SW_TIMEOUT=3000 swarm/sw run M127 swarm/M127/pprobe.py "$@" --threads 4 ) > swarm/M127/logs/$tag.txt 2>&1; echo "== $tag"; grep " rows\|RESULT\|real\|failed\|Killed\|rror" swarm/M127/logs/$tag.txt | sed 's/.*parity/parity/' | cut -c1-300; }
R29=swarm/M120/lane/raw29.json
Z1=t2j1,t3j1,t4j1,t5j1,t6j1
Z2=t2j1,t3j1
# D controls (M120 P3: model lines first at 14 (all t = 0) and 15 (t2 = t3 = 0))
p D_model_allt0_line01_N13 0:1 13 --raw $R29 --grading D --zero $Z1
p D_model_allt0_line01_N14 0:1 14 --raw $R29 --grading D --zero $Z1
p D_model_t23_line01_N14 0:1 14 --raw $R29 --grading D --zero $Z2
p D_model_t23_line01_N15 0:1 15 --raw $R29 --grading D --zero $Z2
# P model lines, even degrees
for N in 20 22 24 26; do p P_model_allt0_line01_N$N 0:1 $N --raw $R29 --zero $Z1 --parity 0; done
for N in 24 26 28; do p P_model_t23_line01_N$N 0:1 $N --raw $R29 --zero $Z2 --parity 0; done
# sizes (no elimination)
s(){ tag=$1; shift; echo "== $tag"; SW_CORES=16-19 SW_MEM_GB=4 SW_TIMEOUT=3000 swarm/sw run M127 swarm/M127/pprobe.py "$@" --sizes 2>&1 | grep " rows" | sed 's/.*parity/parity/' | cut -c1-200; }
s D_model_allt0_univ_N17 univ 17 --raw $R29 --grading D --zero $Z1
s D_model_t23_univ_N18 univ 18 --raw $R29 --grading D --zero $Z2
s D_line11_N18 1:1 18 --grading D
for N in 18 19 20 21; do s D_univ_N$N univ $N --grading D --parity 1; done
for N in 29 30; do s P_line11_N$N 1:1 $N --parity $((N%2)); done
for N in 26 27 28 29 30 31 32 33; do s P_univ_N$N univ $N --parity $((N%2)); done
