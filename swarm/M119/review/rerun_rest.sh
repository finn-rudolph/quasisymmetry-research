#!/usr/bin/env bash
# Rerun of M119's remaining verifiers, inside a copy of swarm/M119/lane/ (commands as in the lane's .md files).
# usage (from the repository root): PY=.venv/bin/python swarm/sw run M119 swarm/M119/review/incopy.py <copy> bash <this>
set -u
PY=${PY:-python3}
t() { local s=$(date +%s); echo "== $*"; "$@"; echo "== exit $? after $(( $(date +%s) - s )) s"; }
for family in regular zero-h resonant; do
  echo "== stage eight: $family"; s=$(date +%s)
  $PY -B alg_jets.py 8 --stage-eight "$family" | Singular -q
  echo "== exit $? after $(( $(date +%s) - s )) s"
done
t $PY -B check_parameter_line.py
t $PY -B check_zero_sample.py
t $PY -B check_sheet_generic.py
t $PY -B check_sheet_diagonal.py
t $PY -B verify_sheet_zero.py
t Singular -q check_sphere_curvature.sing
t Singular -q check_homogeneous.sing
t Singular -q check_sheet_similarity.sing
