#!/usr/bin/env bash
# M123: regenerate M119's ten stage-10 residual numerators (swarm/M119/review/gen_full.py, run in a copy of
# swarm/M119/lane/) into OUTDIR/full_residuals.txt and check the pinned sha256 (f75c7748...). About 10 s, Singular.
# usage (repository root): bash swarm/M123/lane/gen_residuals.sh OUTDIR      [PY=python with python-flint]
set -euo pipefail
OUT=$1; PY=${PY:-python3}
ROOT=$(pwd)
mkdir -p "$OUT/m119"
cp swarm/M119/lane/* "$OUT/m119/"
( cd "$OUT/m119" && $PY "$ROOT/swarm/M119/review/gen_full.py" )
echo "f75c7748523b1cda42d96e7c05761142d43a24e9b91af806558f1510d9db8528  $OUT/m119/full_residuals.txt" | sha256sum -c -
cp "$OUT/m119/full_residuals.txt" "$OUT/full_residuals.txt"
