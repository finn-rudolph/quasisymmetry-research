#!/bin/bash
# M120, part (i): pure degree of the target on a line (a, b, g) = s (A, B1, B0) of the system RAW (with a = -2 s0 kept):
# the forms phi(kappa, s) of degree D with phi in the ideal (mod p), for D = D0, D0+1, .. until some exist or D1.
# Usage: swarm/M120/lane/iprobe.sh NAME A:B1:B0 D0 D1 [RAW] [MEM_GB]     (output swarm/M120/scratch/lane/i/NAME_D*.log)
cd "$(dirname "$0")/../../.." || exit 2
NAME=$1; LINE=$2; D0=$3; D1=$4; RAW=${5:-swarm/M120/lane/raw_i_m6.json}; MEM=${6:-1.5}
O=swarm/M120/scratch/lane/i
for D in $(seq $D0 $D1); do
  SW_TIMEOUT=3500 SW_MEM_GB=$MEM swarm/sw run M120 swarm/M120/lane/univ_probe.py $D $O/${NAME}_forms_D$D.txt --line=$LINE --raw $RAW --mult 1 \
    --lm-out $O/${NAME}_lm_D$D.txt --timeout 3400 --mem $MEM > $O/${NAME}_D$D.log 2>&1 || { echo "D=$D failed" >> $O/${NAME}_D$D.log; exit 1; }
  grep -q "K_D: dimension 0 " $O/${NAME}_D$D.log || exit 0
done
