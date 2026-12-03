#!/usr/bin/env bash
cd /home/d92/Code/mhd
O=swarm/X75/review/rerun
run() { name=$1; shift; start=$(date +%s); SW_MEM_GB=3 SW_TIMEOUT=900 swarm/sw run X75 "$@" > $O/$name.txt 2>&1; rc=$?; echo "$name rc=$rc $(( $(date +%s)-start ))s" >> $O/TIMES2.txt; }
: > $O/TIMES2.txt
run height_projections swarm/X75/height_projections.py
run position_projective_positive swarm/X75/height_projections.py --projective 7 --prime 65537
run position_curve swarm/X75/position_curve.py
run regular_position_prime swarm/X75/regular_position_prime.py
run velocity_boundary_hilbert swarm/X75/velocity_boundary_hilbert.py
echo DONE >> $O/TIMES2.txt
