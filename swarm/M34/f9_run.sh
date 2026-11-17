#!/usr/bin/env bash
# fully symbolic tables for M = 2..5 and their staircase assertions (about 10 minutes; sympy is the slow part)
cd "$(dirname "$0")/../.."
for M in 2 3 4 5; do
  K=$((2*M+2)); NA=$((2*M+6)); f=swarm/M34/runs/s${M}full_M${M}_K${K}_C${K}_NA${NA}.pkl
  [ -f $f ] || SW_TIMEOUT=1700 SW_MEM_GB=2 swarm/sw run M34 swarm/M34/f0_fuchs.py --M $M --K $K --C $K --NA $NA --tag s${M}full --quiet 1 --eqs R1_im,T11_re,T11_im > /dev/null 2>&1
  SW_TIMEOUT=3000 SW_MEM_GB=2 swarm/sw run M34 swarm/M34/f9_assertM.py $f 2>&1 | grep -v '^\[sw' | cut -c1-150
done
