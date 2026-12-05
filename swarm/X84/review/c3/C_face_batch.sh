#!/usr/bin/env bash
cd "$(dirname "$0")/../../../.." || exit 1
D=swarm/X84/review/c3
run() { local t0=$(date +%s); env SW_CORES=6-7 SW_MEM_GB=1 SW_TIMEOUT=1800 swarm/sw run X84 $D/C_face.py "$@" > $D/C_face_$1_$2_$3_$6.txt 2>&1; echo "C_face $* rc=$? $(( $(date +%s)-t0 ))s" >> $D/C_face_times.txt; }
: > $D/C_face_times.txt
run 1 2 3 1 6 general
run 1 3 5 2 10 general
run 1 2 4 2 10 general
run 2 1 4 2 10 general
run 1 1 2 1 6 general
run 1 2 3 1 6 omF4
run 1 1 2 1 6 omF4
run 1 2 4 2 10 omF4
run 2 2 6 3 15 general
run 2 2 6 3 15 omF4
echo done >> $D/C_face_times.txt
