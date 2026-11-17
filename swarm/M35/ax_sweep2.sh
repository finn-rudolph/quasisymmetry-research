#!/usr/bin/env bash
# (AX_p): (ii-b) at stage 10 on the slices of the line 16 hh + g0 = 0 (undecided at stage 9), then part (i) at stage 10.
out=swarm/M35/runs/ax_sweep2.txt
until grep -q "sweep done" swarm/M35/runs/ax_sweep_iib.txt; do sleep 10; done
i=0
for sl in "1 -16 0 0" "3/4 -16 1/3 1/6"; do
  set -- $sl
  for p in 65521 32009; do
    i=$((i+1))
    swarm/M35/axrun.sh t$i 900 2 -- --L 10 --mode iib --h0="$1" --g0="$2" --p0="$3" --l0="$4" --p $p >> $out 2>&1
  done
done
swarm/M35/axrun.sh t9 900 2 -- --L 10 --mode i --h0=1 --g0=6 --s0=3/2 --p0=1/2 --l0=-1/3 --p 65521 >> $out 2>&1
echo "sweep2 done" >> $out
