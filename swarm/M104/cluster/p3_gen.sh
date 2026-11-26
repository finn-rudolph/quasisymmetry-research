#!/usr/bin/env bash
# M104 generator for the cluster request M104/P3 (swarm/M104/cluster/README.md).
# Last updated 2026-11-26 15:44 by lane M104 (Claude Opus 5.5)
# usage (from the repository root): bash swarm/M104/cluster/p3_gen.sh <OUT dir>
# 1. M61's generator (swarm/M61/cluster/gen.sh 65521 <OUT>; read-only use): (ii-a)'s first target, chart AN, stage 10,
#    on the (h0, g0)-plane at x2 = (a2v, a3v, s1v, nr2, nr3) = (4,8,2,2,4), guard zt weight 1 -> <OUT>/iiaW_65521_AN.ms
#    (the input of M61/IIA10W and M84/MPLANE; its sha256 8b94098f... is checked here; gen.sh checks the core's);
# 2. re-weights the guard with swarm/M104/prof104.py --rekummer (Kummer substitution, K70; sound for [1]):
#      <OUT>/iiaW_65521_AN_x2g4.ms   zt -> zt^4
#      <OUT>/iiaW_65521_AN_x2g8.ms   zt -> zt^8
# 3. lints both and checks their sha256 against the workstation's (26 Nov 15:4x); exit 1 on any difference.
set -euo pipefail
OUT=$1
mkdir -p "$OUT"
OUT=$(cd "$OUT" && pwd)
PY=${PYTHON:-python3}
export PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH="$(pwd)${PYTHONPATH:+:$PYTHONPATH}"
PYTHON="$PY" bash swarm/M61/cluster/gen.sh 65521 "$OUT" | sed "s#$OUT/##" | cut -c1-300
check() {
  local got
  got=$(sha256sum "$OUT/$1" | cut -c1-64)
  [ "$got" = "$2" ] || { echo "INPUT HASH MISMATCH $1: got $got, expected $2"; exit 1; }
  echo "$1 sha256 $got OK"
}
check iiaW_65521_AN.ms 8b94098febad31757b74c1fcae30f852bd4a932d7b76c53264f2d7fb5b4ad2a2
for g in 4 8; do
  "$PY" -B swarm/M104/prof104.py "$OUT/iiaW_65521_AN.ms" --par h0,g0 --rekummer "$OUT/iiaW_65521_AN_x2g$g.ms" \
    --w zt=$g | sed "s#$OUT/##"
done
"$PY" -m qslib.msolve lint "$OUT/iiaW_65521_AN_x2g4.ms" "$OUT/iiaW_65521_AN_x2g8.ms" | sed "s#$OUT/##" | tail -2
check iiaW_65521_AN_x2g4.ms 795a9829ab4761a2884970647dd2fe1d90a7a81552253f7eedb8a29921e7641f
check iiaW_65521_AN_x2g8.ms 9492698d2810f6d62091fa6bfeb5c76b4c7f9ffea6b0922697ebfc50e4549d43
echo "p3_gen: OK"
