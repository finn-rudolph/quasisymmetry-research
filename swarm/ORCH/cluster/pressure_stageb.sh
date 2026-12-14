#!/usr/bin/env bash
# Diagnostic replay of StageB only, on the same source and built imports.
set -euo pipefail
test -n "${SLURM_JOB_ID:-}"
cd ../out/M213/stages/run-33061312-1/project
cmp cert/M213/StageB.lean ../../../../../in/M213-ef7444c/lean-pressure/cert/M213/StageB.lean
export PATH="$HOME/.elan/bin:$PATH" LEAN_NUM_THREADS=1
lean --version
/usr/bin/time -v lake env lean -DmaxHeartbeats=4000000 cert/M213/StageB.lean
