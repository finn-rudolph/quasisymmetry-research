#!/usr/bin/env bash
# Referee reruns of the lane's scripts (cores 10-11). Output: swarm/M295/review/rerun.log
cd "$(dirname "$0")/../../.."
L=swarm/M295/review/rerun.log
: > $L
run() { echo "=== $* ===" >> $L; s=$(date +%s); SW_CORES=10-11 SW_TIMEOUT=900 swarm/sw run M295 "$@" >> $L 2>&1; echo "[exit $? in $(( $(date +%s) - s )) s]" >> $L; }
run swarm/M295/k1_check.py
run swarm/M295/k2_check.py
for f in F1 F2 F3a F3b F3c F3d; do run swarm/M295/k3_lines.py $f; done
run swarm/M295/k3_shape.py
run swarm/M295/k3_circle.py
run swarm/M295/k3_circle2.py
for K in 2 3 4 5; do run swarm/M295/circle_general.py $K; done
run swarm/M295/tower.py
for f in quad cubic1 x141ray circle; do run swarm/M295/exclude.py $f; done
run swarm/M295/k3_classify_check.py
echo "ALL RERUNS DONE" >> $L
