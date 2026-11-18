#!/usr/bin/env bash
S=swarm/M35/review_checks
date
echo "== R1 (ii-b) stage 9, fresh slice (3/2,-5,2/5,-3/4) at 32003"
$S/axr.sh rA32003 600 -- --L 9 --mode iib --h0=3/2 --g0=-5 --p0=2/5 --l0=-3/4 --p 32003
echo "== R1b same slice at 65521"
$S/axr.sh rA65521 600 -- --L 9 --mode iib --h0=3/2 --g0=-5 --p0=2/5 --l0=-3/4 --p 65521
echo "== R2 (ii-b) stage 9, fresh slice (-2,7,-1/3,5/2) at 32003"
$S/axr.sh rB32003 600 -- --L 9 --mode iib --h0=-2 --g0=7 --p0=-1/3 --l0=5/2 --p 32003
echo "== R3 vacuum (i) stage 9 at X29's jet (1,-2,3/2): expect NON-unit (M27: stage 9 not enough)"
$S/axr.sh rV9 600 -- --L 9 --mode i --vac 1 --h0=1 --g0=-2 --s0=3/2 --p 65521
echo "== R3b vacuum (i) stage 10 at (5/3,-7/2,2/5): expect unit (M31)"
$S/axr.sh rV10b 600 -- --L 10 --mode i --vac 1 --h0=5/3 --g0=-7/2 --s0=2/5 --p 65521
date
