#!/usr/bin/env bash
S=swarm/M35/review_checks
cd $S/repo; date
for sl in "G 2/3 -5 1/4 3/2" "H0 -1 3 1 1" "C16 1/2 -16 1 0" "C32 0 -16 1/2 1/2" "C80 -1/5 -8 1 0"; do
  set -- $sl
  rm -f $S/msF/*
  ( ulimit -v 3000000; PYTHONPATH=swarm/M35 timeout 900 taskset -c 16-19 .venv/bin/python swarm/M35/ref_lemF_pointwise.py 10 65521 $S/msF $1 "$2" "$3" "$4" "$5" 2>&1 )
  for f in $S/msF/*.ms; do $S/msw.sh $f 300 -g 2; done
done
date
