#!/bin/bash
# Last updated 2026-11-22 15:56 by the batch referee of M68, M69, M73 (Claude Opus 5.5)
# The referee's runs for swarm/M68/REVIEW.md, from a scratch copy of the repository:
#   git archive HEAD swarm/M68 swarm/M46 swarm/M40 qslib rounds/R8/cluster_out/M43_CORE10 | tar -x -C $SCR
# Usage: bash swarm/M68/review/rerun.sh SCR   (SCR: that copy; PY: python of the repository's .venv)
set -eu
SCR=${1:?scratch copy}; PY=${PY:-python}; cd "$SCR"
ulimit -v 3000000; export OMP_NUM_THREADS=1 PYTHONPATH="$SCR"
cp -r "$OLDPWD/swarm/M68/review" review68 2>/dev/null || true
mkdir -p w rerun
# M68's own scripts, unchanged (logs compared with the committed ones: review/rerun_compare.txt)
for s in top_layers m40_census_cycles line_trace_planes; do taskset -c 10 $PY swarm/M68/prior/$s.py > rerun/$s.txt; done
for s in h_points scaling_check_b plane_candidates; do taskset -c 10 $PY swarm/M68/prior/$s.py w > rerun/$s.txt; done
taskset -c 10 $PY swarm/M68/prior/frob.py 32003 200 11 1 w > review68/frob_p32003.jsonl        # fresh prime and seed, 232 s
# the referee's legs
taskset -c 10 $PY review68/ref_frob.py swarm/M68/prior/frob_p{65521,65519,1009,47,43}.jsonl > review68/ref_frob.txt
taskset -c 10 $PY review68/ref_frob.py review68/frob_p32003.jsonl | head -1 > review68/ref_frob_p32003.txt
taskset -c 10 $PY review68/ref_cone.py w > review68/ref_cone.txt                               # 17 rays, about 2 min
taskset -c 10 $PY review68/ref_trace_recon.py swarm/M68/prior/line_trace_p65521.json > review68/ref_trace_recon.txt
taskset -c 10 $PY review68/ref_grading.py > review68/ref_grading.txt
taskset -c 10 $PY review68/ref_singular_cycles.py swarm/M68/prior/frob_p65521.jsonl 3 > review68/ref_singular_cycles.txt
taskset -c 10 $PY review68/ref_singular_cycles.py swarm/M68/prior/frob_p43.jsonl 2 >> review68/ref_singular_cycles.txt
# witness elements (chosen greedily from M68's records: transitivity, one prime cycle > n/2, both signs)
taskset -c 10 $PY review68/ref_singular_cycles.py review68/witness_p65521.jsonl 4 > review68/ref_singular_witness.txt
taskset -c 10 $PY review68/ref_singular_cycles.py review68/witness_p43.jsonl 3 >> review68/ref_singular_witness.txt
