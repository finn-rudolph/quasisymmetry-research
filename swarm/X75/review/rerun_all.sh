#!/usr/bin/env bash
# Referee rerun of the lane's certificates, sequentially, outputs into swarm/X75/review/rerun/.
cd /home/d92/Code/mhd
O=swarm/X75/review/rerun
run() { name=$1; shift; start=$(date +%s); SW_TIMEOUT=${T:-900} swarm/sw run X75 "$@" > $O/$name.txt 2>&1; rc=$?; echo "$name rc=$rc $(( $(date +%s)-start ))s" >> $O/TIMES.txt; }
: > $O/TIMES.txt
run alt2_certificate swarm/X75/alt2_certificate.py
run alt1_r1q swarm/X75/alt1_jets.py 1 3 --time 30
run alt1_r2q swarm/X75/alt1_jets.py 2 3 --time 30
run alt1_s43n6 swarm/X75/alt1_jets.py 4/3 6 --fast --time 30
run alt1_s2q4 swarm/X75/alt1_jets.py 2 4 --fast --time 20
run alt1_s2frac2 swarm/X75/alt1_jets.py 2 8 --fast --den 2 --Z 1 --time 30
run alt1_s2frac5 swarm/X75/alt1_jets.py 2 20 --fast --den 5 --Z 2 --time 30
run alt1_indicial1 swarm/X75/alt1_indicial.py --R 1
run alt1_indicial2 swarm/X75/alt1_indicial.py --R 2
run alt1_fastspin43 swarm/X75/alt1_fastspin.py 4/3
run alt1_fastspin2 swarm/X75/alt1_fastspin.py 2
run alt1_zero_faces swarm/X75/alt1_zero_faces.py
run alt1_zero_slow_cert swarm/X75/alt1_zero_slow_cert.py
run alt1_zero_corner swarm/X75/alt1_zero_corner.py
run alt1_half swarm/X75/alt1_half.py
run alt1_rone_cert swarm/X75/alt1_rone_cert.py
run alt3_certificate swarm/X75/alt3_certificate.py --row all --order 3 --concise
run psi_certificate swarm/X75/psi_certificate.py
echo DONE >> $O/TIMES.txt
