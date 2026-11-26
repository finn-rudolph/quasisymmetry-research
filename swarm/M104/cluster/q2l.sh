#!/usr/bin/env bash
# M104 cluster request Q2L (swarm/M104/cluster/README.md): the calibration tool on lines of M77's Q2PLANE input.
# Last updated 2026-11-26 16:25 by lane M104 (Claude Opus 5.5)
# usage (from the repository root): [DRY=1] bash swarm/M104/cluster/q2l.sh <OUT dir> <threads>   (DRY: no msolve runs)
# 1. M77's generator (read-only use; as in swarm/ORCH/cluster/submit_M77.sh): swarm/M77/prior/q2build.py 10 (about
#    20 s), then q2ms.py ... 65521 sym sym with NORUN=1 -> <OUT>/q2_plane_65521.ms, checked against Q2PLANE's target
#    sha256 591c2339... (swarm/M77/MISSION.md); exit 1 on a difference;
# 2. swarm/M104/cal104.py on that plane restricted to two lines: M77's coordinate line h0 = 1 (g0 = t; DRL died at
#    2.5 GB on the workstation) and a random generic line (seed 104); scales 1 (DRL), 2 and 3 (= lambda*), guard tg
#    weights 1, 2, 4, 8 (doubled while the heaviest is best) at the best scales; msolve -g 1 -l 44, no pair cap
#    (Q2PLANE's flags); each variant stopped at 3x the best wall time on its line, or 3000 s; memory cap 150 GB.
set -euo pipefail
OUT=$1; THR=$2
mkdir -p "$OUT"
OUT=$(cd "$OUT" && pwd)
PY=${PYTHON:-python3}
export PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH="$(pwd)${PYTHONPATH:+:$PYTHONPATH}"
"$PY" -B swarm/M77/prior/q2build.py 10 "$OUT/q2_L10.pkl" | tail -2 | cut -c1-200
NORUN=1 MSPATH="$OUT/q2_plane_65521.ms" "$PY" -B swarm/M77/prior/q2ms.py "$OUT/q2_L10.pkl" 65521 sym sym | tail -2 \
  | cut -c1-200
EXP=591c2339b6f77ba2d079290686057ceffd23cddc141d0995b30859bf8ba35aa2
got=$(sha256sum "$OUT/q2_plane_65521.ms" | cut -c1-64)
[ "$got" = "$EXP" ] || { echo "INPUT HASH MISMATCH: got $got, expected $EXP"; exit 1; }
echo "q2_plane_65521.ms sha256 $got OK (Q2PLANE's target)"
"$PY" -B swarm/M104/cal104.py "$OUT/q2_plane_65521.ms" --par h0,g0 --guard tg --line 1,0,0,1 --line random \
  --scales 1,2,3 --mode g1 --pairs 0 --threads "$THR" --timeout 3000 --cap 150 --slack 3 --out "$OUT" --tag q2l \
  ${DRY:+--dry}
