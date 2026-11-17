#!/usr/bin/env bash
# (AX_p) part (ii-b) at stage 9 on pressure slices, two primes.  From the repository root: swarm/M35/ax_sweep.sh
out=swarm/M35/runs/ax_sweep_iib.txt
i=0
for sl in "1 6 1/2 -1/3" "-1 -6 2/3 1/5" "2 10 -1 3/2" "1/2 3 -3/2 1/2" "0 5 1 1" "-1/2 4 1/2 1/2" "1 -16 0 0" "3/4 -16 1/3 1/6" "5 -3 2 -7/3" "1 6 0 1" "1 6 1 0"; do
  set -- $sl
  for p in 65521 32009; do
    i=$((i+1))
    swarm/M35/axrun.sh sw$i 600 2 -- --L 9 --mode iib --h0="$1" --g0="$2" --p0="$3" --l0="$4" --p $p >> $out 2>&1
  done
done
echo "sweep done" >> $out
