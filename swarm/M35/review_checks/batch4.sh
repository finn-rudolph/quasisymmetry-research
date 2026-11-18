#!/usr/bin/env bash
S=swarm/M35/review_checks
date
echo "== R5 (i) stage 10, (1,6,1/2,-1/3), s0 = 3/2, 65521: lane says NON-unit (2995 elements)"
$S/axr.sh rI10 840 -- --L 10 --mode i --h0=1 --g0=6 --s0=3/2 --p0=1/2 --l0=-1/3 --p 65521
date
