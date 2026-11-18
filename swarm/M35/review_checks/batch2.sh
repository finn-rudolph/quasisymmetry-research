#!/usr/bin/env bash
S=swarm/M35/review_checks
date
echo "== R7 (ii-b) stage 9 at the F_p-rational exceptional p0 = 19007 (65521) on the p0-line: expect nr3, ni3 non-unit"
$S/axr.sh rE9 600 -- --L 9 --mode iib --h0=1 --g0=6 --p0=19007 --l0=-1/3 --p 65521
echo "== R7b same at stage 10: expect [1]"
$S/axr.sh rE10 600 -- --L 10 --mode iib --h0=1 --g0=6 --p0=19007 --l0=-1/3 --p 65521
echo "== R6 p0-line stage 9, nr3 target, eliminant in p0 (msolve -e)"
cd $S/repo
( ulimit -v 3000000; PYTHONPATH=swarm/M35 timeout 900 taskset -c 16-19 .venv/bin/python swarm/M35/ax1.py --L 9 --mode iib --pelim 1 --plast 1 --h0=1 --g0=6 --p0 sym --l0=-1/3 --tag rx9 2>&1 | grep -v written )
f=swarm/M35/runs/rx9_nr3.ms; nv=$(head -1 $f | tr ',' '\n' | wc -l); echo "   variables: $nv"
$S/msw.sh $f 800 -e $((nv-1)) -g 2
head -c 600 $f.out; echo
rm -f swarm/M35/runs/rx9_*
echo "== R4 p0-line stage 10 (65521), --pelim"
$S/axr.sh rL10p0 600 -- --L 10 --mode iib --pelim 1 --h0=1 --g0=6 --p0 sym --l0=-1/3 --p 65521
date
