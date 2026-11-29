#!/usr/bin/env bash
# Rerun of M119's generic stage-10 proof (AX_GENERIC_DUALS.md, Reproduction), run inside a copy of swarm/M119/lane/.
# usage (from the repository root): swarm/sw run M119 swarm/M119/review/incopy.py <copy> bash <this script>
set -u
PY=${PY:-python3}
t() { local s=$(date +%s); echo "== $*"; "$@"; echo "== exit $? after $(( $(date +%s) - s )) s"; }
t $PY -B generic_residuals.py
echo "== geometry"; s=$(date +%s); $PY -B alg_generic_geometry.py generic_layers.txt | Singular -q; echo "== exit $? after $(( $(date +%s) - s )) s"
echo "== local length"; s=$(date +%s); $PY -B alg_local_length.py generic_layers.txt | Singular -q; echo "== exit $? after $(( $(date +%s) - s )) s"
t $PY -B alg_generic_witness.py generic_layers.txt
t $PY -B generic_residuals.py --fiber 1 1 -2
t $PY -B generic_residuals.py --fiber 1 1 3/4
