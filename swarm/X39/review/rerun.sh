#!/bin/bash
# Last updated 2026-11-21 15:40 by the referee of X39 (Claude Opus 5.5)
# The referee's reruns of X39's scripts and its own checks, from the repository root (a `git archive` copy of HEAD
# 4cbc9c8 was used), on cores 4-7 under 3 GB. Timings and outcomes: review/referee_log.txt.
set -u
PY=.venv/bin/python
export PYTHONPATH="$PWD/swarm/X39:$PWD" MALLOC_ARENA_MAX=2 OMP_NUM_THREADS=1
ulimit -v $((3*1024*1024))
run() { taskset -c 4-7 timeout 3000 $PY "$@"; }
# X39's scripts (logs compared with swarm/X39/runs/*.txt after removing timestamps)
run swarm/X39/defect.py
run swarm/X39/allstage_symbolic.py
run swarm/X39/prior/p1_line_derivative.py 15
run swarm/X39/model_generators.py 30
run swarm/X39/check_admissible.py 17
run swarm/X39/independent_admissible.py 2 3 5 17
run swarm/X39/canonical.py 19
run swarm/X39/moving_triangular.py 2 3 5 9
run swarm/X39/moving_triangular.py 2 3 5 10
run swarm/X39/moving_triangular.py 4 3 -5 10
run swarm/X39/moving_triangular.py 2 3 0 10
# the referee's own engines (no X39 code)
HGS=2,3,5 SEED=1 run swarm/X39/review/ref_pooled.py exact 9 10 11 12 13 14 15 16 17 18 19 20 21 22 25 31
HGS=3,-7,2 SEED=2 run swarm/X39/review/ref_pooled.py exact 9 10 11 12 13 14 15 16 17 18 19 20 27
HGS=-1,6,4 SEED=3 run swarm/X39/review/ref_pooled.py exact 9 10 11 12 13 14 15 16 23
HGS=4,3,-5 SEED=4 run swarm/X39/review/ref_pooled.py exact 9 10 11 12 13 14 15 16 21
HGS=2,4,1 SEED=5 run swarm/X39/review/ref_pooled.py exact 9 10 11 12 13 14 15 16 21
HGS=3,5,3 SEED=6 run swarm/X39/review/ref_pooled.py exact 9 10 11 12 13 14 15 16 21
HGS=2,3,-4 SEED=7 run swarm/X39/review/ref_pooled.py exact 9 10 11 12 13 14 15 16 21
HGS=2,3,0 SEED=8 run swarm/X39/review/ref_pooled.py exact 9 10 11 12 13 14 15 16 21
HGS=1,-5,0 SEED=9 run swarm/X39/review/ref_pooled.py exact 9 10 11 12 13 14 19
HGS=2,3,5 SEED=1 NEG=1 run swarm/X39/review/ref_pooled.py exact 9 13 20
run swarm/X39/review/ref_frozen.py 12 30
