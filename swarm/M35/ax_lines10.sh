#!/usr/bin/env bash
# (AX_p) part (ii-b) at STAGE 10 on one-parameter lines through (h0,g0,p0,l0) = (1,6,1/2,-1/3) (one parameter symbolic,
# --pelim), and on the guard points of the p0-line (numeric slices).  From the repository root.  Appends to
# swarm/M35/runs/ax_lines10.txt
out=swarm/M35/runs/ax_lines10.txt
run() { swarm/M35/axrun.sh "$1" 900 2 -- --L 10 --mode iib --pelim 1 "${@:2}" >> $out 2>&1; }
run L10_p0_32009 --h0=1 --g0=6 --p0 sym --l0=-1/3 --p 32009
run L10_l0_65521 --h0=1 --g0=6 --p0=1/2 --l0 sym --p 65521
run L10_h0_65521 --h0 sym --g0=6 --p0=1/2 --l0=-1/3 --p 65521
run L10_g0_65521 --h0=1 --g0 sym --p0=1/2 --l0=-1/3 --p 65521
for p0 in -29/12 -5/3 -49/24; do
  run G10_65521 --h0=1 --g0=6 --p0=$p0 --l0=-1/3 --p 65521
done
echo "lines10 done" >> $out
