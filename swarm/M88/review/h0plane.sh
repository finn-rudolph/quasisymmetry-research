#!/usr/bin/env bash
# Last updated 2026-11-26 18:05 by the referee of M88 (Claude Opus 5.5)
# run from the repository root through swarm/sw run M88 swarm/M88/review/runsh.py swarm/M88/review/h0plane.sh <args>
# referee of M88: the plane h0 = 0 at stage 11 with M60's pipeline at prime P (export reused if present), level weights
set -euo pipefail
P=$1; OUT=$2; PY=${PYTHON:-python3}
export PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$(pwd)${PYTHONPATH:+:$PYTHONPATH}"
RAW=$OUT/raw_L11_0ss.json
[ -s $RAW ] || "$PY" -B swarm/M60/exp60.py 11 0 sym sym $RAW | grep -E '^EXPORTED'
echo "raw sha256 $(sha256sum $RAW | cut -c1-64)"
[ -s $OUT/core_h0_$P.pkl ] || "$PY" -B swarm/M60/core60.py $RAW $P - t u $OUT/core_h0_$P.pkl --order lin | grep -E '^core' | sed -E 's/tdeg .*guards/... guards/'
W="s1v=3,s2v=5,nr2=2,nr3=4,nr4=6,nr5=8,nr6=10,nr7=12,ni2=3,ni3=5,ni4=7,ni5=9,ni6=11,ni7=13"
M60_SCR=$OUT "$PY" -B swarm/M60/ms60.py $OUT/core_h0_$P.pkl h0p_wlev_$P --wsub $W --write-only 1 | sed "s#$OUT/##"
"$PY" -m qslib.msolve lint $OUT/h0p_wlev_$P.ms | sed "s#$OUT/##" | tail -2
"$PY" -B swarm/M88/review/msrun.py $OUT/h0p_wlev_$P.ms 44 300 4 1500
