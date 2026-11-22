#!/bin/bash
# Referee of M73: the commands behind review/*.txt, in a scratch copy of the repository (git archive of HEAD 5cced4a of
# swarm/M70 M56 M40 M46 M21 M16 M63, qslib, rounds/R8/cluster_out/M43_CORE10; swarm/M73/prior and swarm/M73/review
# copied in, M73 being untracked at that commit), one core, 3 GB.  About 25 min in all on one core.
#   rerun.sh REPO_COPY TMP
# Last updated 2026-11-22 16:20 by the referee of M73 (Claude Opus 5.5)
set -u
REPO=$1; TMP=$2
export M73_TMP="$TMP" OMP_NUM_THREADS=1 MALLOC_ARENA_MAX=2 PYTHONPATH="$REPO:$REPO/swarm/M63"
ulimit -v 3000000
PY=${PYTHON:-python}; RUN="taskset -c 9 $PY"
cd "$REPO"
P=swarm/M73/prior; R=swarm/M73/review
# T0 (8.5 min on one core) -> ref_t0_regen.txt
taskset -c 9 bash $P/regen_branches.sh "$REPO" "$TMP"
# T1 (M73's four calls + the mod-53 pair control) and T2 (M73's four + pair control + three perturbed jets) -> ref_t1_t2.txt
$RUN $P/t1_points.py 43 23 26 11 "$TMP/etnewton_43_23_26_11_K8192.pkl"
$RUN $P/t1_points.py 53 1 3 39 "$TMP/etnewton_53_1_3_39_K8192.pkl"
$RUN $P/t1_points.py 43 2 26 17; $RUN $P/t1_points.py 43 12 2 2; $RUN $P/t1_points.py 53 1 20 22
for a in "43 23 26 11 23 7" "53 1 3 39 49 4" "43 2 26 17 12 0" "43 12 2 2 12 19" "53 1 20 22 19 14" \
         "43 23 26 11 24 7" "53 1 3 39 50 4" "43 23 26 11 23 8"; do $RUN $P/t2_core10.py $a; done
# M63's two-engine identification at the E_T slices -> ref_e4_e5.txt; then ref_f_from_core10.txt
for a in "43 23 26 11" "53 1 3 39"; do set -- $a
  $RUN swarm/M63/e4_functions.py $a --save "$TMP/e4_$1.json"; $RUN swarm/M63/e5_core10_match.py "$TMP/e4_$1.json"; done
# (outside the copy) python swarm/M73/review/ref_f_from_core10.py ref_e4_e5.txt ref_t1_t2.txt
# T3 (4 min) -> ref_t3.txt; mismatches -> ref_mismatch.txt; double points -> ref_double_point.txt
$RUN $P/t3_triples.py 43 23 26 11 ET 23 7 53 1 3 39 ET 49 4 31 13 28 6 B 37 6 16 31 A 37 11 17 15 B 41 3 3 40 A \
  43 12 2 2 B 47 3 8 25 B 67 17 6 45 B 67 18 13 6 A 67 19 62 62 B 67 21 47 25 B 67 25 19 25 B 71 4 20 40 A \
  71 29 33 50 B 97 23 5 37 B 103 24 64 73 A 107 45 52 8 A 113 50 87 59 A
$RUN $R/ref_mismatch.py 71 29 33 50 107 45 52 8 31 13 28 6
$RUN $R/ref_double_point.py 71 29 33 50 21 29 107 45 52 8 81 67 43 23 26 11 23 7 53 1 3 39 49 4
$RUN $R/ref_double_control.py 71 29 33 50; $RUN $R/ref_double_control.py 107 45 52 8
