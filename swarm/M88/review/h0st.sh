#!/usr/bin/env bash
# Last updated 2026-11-26 18:05 by the referee of M88 (Claude Opus 5.5)
# run from the repository root through swarm/sw run M88 swarm/M88/review/runsh.py swarm/M88/review/h0st.sh <args>
# referee of M88: the h0 = 0 core restricted to stages <= L (core60 --stages), plane or line, level weights, msolve
set -euo pipefail
P=$1; OUT=$2; ST=$3; TAG=$4; G0=$5; S0=$6; LINALG=${7:-44}; PY=${PYTHON:-python3}
export PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$(pwd)${PYTHONPATH:+:$PYTHONPATH}"
RAW=$OUT/raw_L11_0ss.json
"$PY" -B swarm/M60/core60.py $RAW $P - "$G0" "$S0" $OUT/core_$TAG.pkl --order lin --stages $ST | grep -E '^core' | sed -E 's/tdeg .*guards/... guards/' | cut -c1-600
W="s1v=3,s2v=5,nr2=2,nr3=4,nr4=6,nr5=8,nr6=10,nr7=12,ni2=3,ni3=5,ni4=7,ni5=9,ni6=11,ni7=13"
WU=$("$PY" -c "import pickle,sys; D=pickle.load(open('$OUT/core_$TAG.pkl','rb')); n=set(D['names']); print(','.join(x for x in '$W'.split(',') if x.split('=')[0] in n))")
M60_SCR=$OUT "$PY" -B swarm/M60/ms60.py $OUT/core_$TAG.pkl $TAG --wsub $WU --write-only 1 | sed "s#$OUT/##"
"$PY" -B swarm/M88/review/msrun.py $OUT/$TAG.ms $LINALG 300 4 900
