#!/usr/bin/env bash
# Referee of M63 (2026-11-21): the reruns of the review, from a `git archive HEAD` copy of swarm/M16 M21 M40 M46 M52
# M63, qslib, rounds/R8/cluster_out/M43_CORE10 (HEAD 899776e; M63's files unchanged since f308f0b), run from the copy's
# root on cores 12-15 under `ulimit -v` 3 GB with OMP_NUM_THREADS=1 and PYTHONPATH=<copy>/swarm/M63:<copy>.
# M52's symbolic core (not in git) was read from the workstation: swarm/M52/work/core_iia_L10_nr2_top_allow.json,
# sha256 f45b0a4a... (the hash in swarm/M52/NOTES.md). Timings and results: review/referee_log.txt.
set -e
PY=${PY:-.venv/bin/python}
CORE52=${CORE52:-swarm/M52/work/core_iia_L10_nr2_top_allow.json}
mkdir -p swarm/M63/work swarm/M63/prior/work
# --- the lane's runs, reproduced
$PY swarm/M63/e3_freeblock.py 67108859 0 0 0 1                       # = runs/e3_sym_p67108859.txt
$PY swarm/M63/e3_freeblock.py 67108837 0 0 0 1                       # = runs/e3_sym_p67108837.txt
$PY swarm/M63/e7_indep.py                                            # = runs/e7_indep.txt
$PY swarm/M63/e8_indep3.py 6 7                                       # points 0-4 = runs/e8_indep3.txt (seed 7, not recorded); point 5 new
$PY swarm/M63/e8_indep3.py 5                                         # seed 1: five other points (review/e8_seed1.txt)
$PY swarm/M63/e4_functions.py 65521 3 5 7 --save swarm/M63/work/F_3_5_7_p65521.json.out
$PY swarm/M63/e5_core10_match.py swarm/M63/work/F_3_5_7_p65521.json.out
$PY swarm/M63/e9_theta.py 65521 3 5 7
$PY swarm/M63/prior/chart_m52.py --core $CORE52 --spec plane --chart AN --ratio 1 --at h0=1,g0=6 --p 65521 --out an_1_6
$PY swarm/M63/e4_functions.py 65521 1 6 0 --c 0 --save swarm/M63/work/F_1_6_0_p65521.json.out
$PY swarm/M63/e10_m52_match.py swarm/M63/prior/work/an_1_6.ms swarm/M63/work/F_1_6_0_p65521.json.out
# --- fresh fibres and primes (referee)
$PY swarm/M63/e4_functions.py 65497 61513 34525 11447 --save swarm/M63/work/F_fresh_p65497.json.out   # review/e4_fresh_p65497.txt
$PY swarm/M63/e5_core10_match.py swarm/M63/work/F_fresh_p65497.json.out                               # review/e5_fresh_p65497.txt
$PY swarm/M63/prior/chart_m52.py --core $CORE52 --spec plane --chart AN --ratio 1 --at h0=1,g0=7 --p 65519 --out an_1_7
$PY swarm/M63/e4_functions.py 65519 1 7 0 --c 0 --save swarm/M63/work/F_1_7_0_p65519.json.out          # review/e4_1_7_0_p65519.txt
$PY swarm/M63/review/e10_fresh.py swarm/M63/prior/work/an_1_7.ms swarm/M63/work/F_1_7_0_p65519.json.out  # review/e10_fresh_1_7_0_p65519.txt
# --- the referee's own engine and checks
$PY swarm/M63/review/ref_engine.py                                   # review/ref_engine.txt
$PY swarm/M63/review/ref_stages.py 9 10 11                           # review/ref_stages.txt
$PY swarm/M63/review/ref_census_pts.py 43 24,11,20,8 38,12,7,17 38,12,7,5 24,11,20,5   # review/ref_census_pts.txt
