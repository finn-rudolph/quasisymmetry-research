#!/usr/bin/env bash
# M123 referee: points of M123's lines and rays decided at stage 10 by M119's REFEREE's direct engine
# (swarm/M119/review/direct_engine.py: T and D built from statements/AX.md's definitions, no M119 elimination),
# then an exact Macaulay certificate (swarm/M119/review/macaulay_cert.py, degree 18). A second derivation of the
# equations, at sample points only (one point per family, a second on the M112 ray and the (3, 6, s) line).
# usage (repository root): bash swarm/M123/review/direct_points.sh OUTDIR     (PY = python with python-flint)
set -u
OUT=$1; PY=${PY:-python3}; mkdir -p "$OUT"
pts=(
  "3 6 1 line36s"          "3 6 2 line36s_DEll"     "3 -12 1 line3m12s"   "3 -7 1 line3m7s"    "1 -2 1 line1m2s"
  "-2 4 -1 ray112_t2"      "1/2 -1 1/4 ray112_tm1o2" "6 -14 4 ray3m72_t2"  "-3 -3 -3 ray111_tm3" "2 -4 3 ray1m2x_t2"
  "2 2 3/2 ray11v_t2"      "-1 -1 2 ray11m2_tm1"    "2 6 4 ray132_t2"     "2 -5 -1 raym251_tm1"
)
for p in "${pts[@]}"; do
  read -r h g s tag <<< "$p"
  f="$OUT/$tag.sing"
  $PY swarm/M119/review/direct_engine.py 10 "$h" "$g" "$s" --python-linear --out "$f" > "$OUT/$tag.engine.log" 2>&1
  r=$?
  if [ $r -ne 0 ]; then echo "== ($h, $g, $s) $tag: direct engine failed (exit $r)"; continue; fi
  echo "== ($h, $g, $s) $tag"
  $PY swarm/M119/review/macaulay_cert.py "$f" 18 | sed 's/^/   /'
done
