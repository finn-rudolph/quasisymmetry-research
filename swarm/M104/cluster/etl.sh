#!/usr/bin/env bash
# M104 cluster request ETL (swarm/M104/cluster/README.md): the calibration tool on ET0's generic line.
# Last updated 2026-11-26 15:13 by lane M104 (Claude Opus 5.5)
# usage (from the repository root): bash swarm/M104/cluster/etl.sh <OUT dir> <threads>
# 1. the input: M88's ET0 on the generic line (g, s) = (5 + 3t, 2 + 7t) of h0 = 0, weights WP (M88/ET0L's target,
#    ../out/M88/ET0_65521/et0_gl_w_65521.ms, sha256 04445ffc...); if it is gone, M88's generator
#    (swarm/M88/cluster/gen_et0.sh 65521 <OUT>/gen, hash-checked, about 3 min) rebuilds it; sha256 checked either way;
# 2. swarm/M104/cal104.py on it, every (scale, guard weight) pair: scales 1 (WP) and 2 (x2 = lambda*), guard z weight
#    1, 2, 4 and the median unknown weight (4 at WP, 8 at x2); msolve -g 2 -l 44 -m 300 (ET0L's mode); a variant is
#    stopped at 3x the best wall time so far (reported unfinished, '>').
set -euo pipefail
OUT=$1; THR=$2
mkdir -p "$OUT"
PY=${PYTHON:-python3}
EXP=04445ffc50f9ccffb831df3a3d46fc3ecb639c952be5b2b23e392dacb9a1c321
IN=../out/M88/ET0_65521/et0_gl_w_65521.ms
if [ ! -s "$IN" ]; then
  echo "etl: $IN missing: rebuilding with M88's gen_et0.sh into $OUT/gen"
  PYTHON="$PY" bash swarm/M88/cluster/gen_et0.sh 65521 "$OUT/gen" | tail -3
  IN="$OUT/gen/et0_gl_w_65521.ms"
fi
got=$(sha256sum "$IN" | cut -c1-64)
[ "$got" = "$EXP" ] || { echo "INPUT HASH MISMATCH: got $got, expected $EXP"; exit 1; }
echo "input et0_gl_w_65521.ms sha256 $got OK"
"$PY" -B swarm/M104/cal104.py "$IN" --par t --guard z --grid --scales 1,2 --guards 1,2,4,M --mode g2 --pairs 300 \
  --threads "$THR" --timeout 3000 --cap 60 --slack 3 --out "$OUT" --tag et0gl
