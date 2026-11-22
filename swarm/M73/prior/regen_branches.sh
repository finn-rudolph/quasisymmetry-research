#!/bin/bash
# M73 prior-art check: regenerate M70's exact cores and the two Newton branches of E_T from git, in a scratch copy
# (git archive of HEAD), so that nothing is written into the repository.
#   regen_branches.sh REPO_COPY TMP          (REPO_COPY: a `git archive HEAD swarm/M70 swarm/M56 swarm/M40 swarm/M46
#                                             swarm/M21 swarm/M16 swarm/M63 qslib rounds/R8/cluster_out/M43_CORE10`)
# Run under `taskset -c 4-7` with `ulimit -v 3000000`. About 4 min.
# Last updated 2026-11-22 15:36 by the prior-art checker of M73 (Claude Opus 5.5)
set -eu
REPO=$1; TMP=$2
mkdir -p "$TMP"
export M70_TMP="$TMP" OMP_NUM_THREADS=2 MALLOC_ARENA_MAX=2 PYTHONPATH="$REPO"
PY=${PYTHON:-python}
cd "$REPO"
$PY swarm/M70/qmodel.py 15 4
$PY swarm/M70/oddcore_q.py > "$TMP/oddcore_q.txt"
$PY swarm/M70/evencore_q.py > "$TMP/evencore_q.txt"
$PY swarm/M70/evencore_q.py --compose > "$TMP/Ncompose_q.txt"
$PY swarm/M70/cores_summary.py > "$TMP/cores_summary.txt"
# the two branches to t^8192; relation search cut to D <= 2 (the degree bound is M70's, not needed here)
$PY swarm/M70/et_newton.py 43 23,26,11 8192 --Dmax 2
$PY swarm/M70/et_newton.py 53 1,3,39 8192 --Dmax 2
sha256sum "$TMP"/etnewton_*.pkl
