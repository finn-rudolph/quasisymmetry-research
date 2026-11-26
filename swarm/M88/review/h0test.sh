#!/usr/bin/env bash
# Last updated 2026-11-26 18:05 by the referee of M88 (Claude Opus 5.5)
# run from the repository root through swarm/sw run M88 swarm/M88/review/runsh.py swarm/M88/review/h0test.sh <args>
# referee of M88: does M60's pipeline give a stage-11 core on the guard plane h0 = 0? (export, core on the plane and a line)
set -euo pipefail
P=$1; OUT=$2; PY=${PYTHON:-python3}
export PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$(pwd)${PYTHONPATH:+:$PYTHONPATH}"
RAW=$OUT/raw_L11_0ss.json
[ -s $RAW ] || "$PY" -B swarm/M60/exp60.py 11 0 sym sym $RAW | grep -E '^EXPORTED'
echo "raw sha256 $(sha256sum $RAW | cut -c1-64)"
"$PY" -B swarm/M60/core60.py $RAW $P - t u $OUT/core_h0_$P.pkl --order lin | grep -E '^core' | cut -c1-3000
"$PY" -B swarm/M60/core60.py $RAW $P - '2*t-7' '2+11*t' $OUT/core_h0l_$P.pkl --order lin | grep -E '^core' | cut -c1-3000
