#!/bin/bash
# Referee rerun of every M137 transcript, from the copy in swarm/M137/review/rerun (run from the repo root).
set -u
D=swarm/M137/review/rerun
start=$(date +%s)
for f in B B0 U2b U2u U2b0 U2u0 U U1 U10 B2b B2u B2b0 B2u0; do
  s=$(date +%s); SW_MEM_GB=3 SW_TIMEOUT=3000 swarm/sw run M137 $D/a_fam.py $f > $D/a_$f.txt 2>&1; echo "a_$f $? $(( $(date +%s)-s ))s"
done
s=$(date +%s); SW_MEM_GB=3 SW_TIMEOUT=600 swarm/sw run M137 $D/a_coroll.py > $D/a_coroll.txt 2>&1; echo "a_coroll $? $(( $(date +%s)-s ))s"
s=$(date +%s); SW_MEM_GB=3 SW_TIMEOUT=900 swarm/sw run M137 $D/b_cert.py > $D/b_cert.txt 2>&1; echo "b_cert $? $(( $(date +%s)-s ))s"
s=$(date +%s); SW_MEM_GB=3 SW_TIMEOUT=900 swarm/sw run M137 $D/b_zero.py > $D/b_zero.txt 2>&1; echo "b_zero $? $(( $(date +%s)-s ))s"
for f in C1 CU CU1 CU10 CU2b CU2u CU2b0 CU2u0 CB CB0 CB2b CB2u CB2b0 CB2u0 CB3b CB3u CB4b CB4u CB4b0 CB4u0; do
  s=$(date +%s); SW_MEM_GB=3 SW_TIMEOUT=3000 swarm/sw run M137 $D/c_fam.py $f > $D/c_$f.txt 2>&1; echo "c_$f $? $(( $(date +%s)-s ))s"
done
for f in CU2b CU2u CU2b0 CU2u0; do
  s=$(date +%s); SW_MEM_GB=3 SW_TIMEOUT=3000 swarm/sw run M137 $D/c_fam.py $f --omG0 > $D/c_${f}_g0.txt 2>&1; echo "c_${f}_g0 $? $(( $(date +%s)-s ))s"
done
echo "total $(( $(date +%s)-start ))s"
