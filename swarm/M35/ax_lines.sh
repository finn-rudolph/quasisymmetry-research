#!/usr/bin/env bash
# (AX_p) part (ii-b) at stage 9 on ONE-PARAMETER LINES through the slice (h0,g0,p0,l0) = (1,6,1/2,-1/3): one parameter
# symbolic, elimination with parameter pivots (guards printed, saturated).  From the repository root.
out=swarm/M35/runs/ax_lines_iib.txt
p=${1:-65521}
swarm/M35/axrun.sh ln_p0_$p 900 2 -- --L 9 --mode iib --pelim 1 --h0=1 --g0=6 --p0 sym --l0=-1/3 --p $p >> $out 2>&1
swarm/M35/axrun.sh ln_l0_$p 900 2 -- --L 9 --mode iib --pelim 1 --h0=1 --g0=6 --p0=1/2 --l0 sym --p $p >> $out 2>&1
swarm/M35/axrun.sh ln_h0_$p 900 2 -- --L 9 --mode iib --pelim 1 --h0 sym --g0=6 --p0=1/2 --l0=-1/3 --p $p >> $out 2>&1
swarm/M35/axrun.sh ln_g0_$p 900 2 -- --L 9 --mode iib --pelim 1 --h0=1 --g0 sym --p0=1/2 --l0=-1/3 --p $p >> $out 2>&1
echo "lines done $p" >> $out
