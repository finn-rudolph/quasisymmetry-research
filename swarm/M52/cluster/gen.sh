#!/usr/bin/env bash
# M52 generator for the cluster request(s) in swarm/M52/cluster/README.md.
# Last updated 2026-11-19 08:50 by M52 (Claude Opus 5.5)
# usage (from the repository root): bash swarm/M52/cluster/gen.sh <prime> <OUT dir> [<chart B subset> <chart AN subset>]
# 1. builds the stage-10 (AX)(ii-a) core over Q with (h0, g0) symbolic (swarm/M52/core.py: M31's exporter with s0 = 0,
#    top-down elimination, pivots const x h0^a g0^b (8h0 + g0)^c; about 50 s, 0.5 GB; deterministic, sha256 of the
#    JSON f45b0a4a...);
# 2. writes the two plane charts (swarm/M52/chart.py; nr2 promoted, a6v row dropped, a4v, a5v eliminated, split on L):
#      <OUT>/iia_<prime>_B.ms   chart B : L = 0, inverse zt * nr2 h0 g0 (8h0 + g0) - 1
#      <OUT>/iia_<prime>_AN.ms  chart AN: L != 0, inverse zt * nr2 h0 g0 (8h0 + g0) L - 1
#    each restricted to the given subset of chart polynomials (indices as printed by chart.py; a subset is sound
#    for a [1]); lint-checked by qslib.msolve.write_input.
set -euo pipefail
P=$1; OUT=$2; SB=${3:-}; SA=${4:-}
mkdir -p "$OUT"
PY=${PYTHON:-python3}
if [ ! -s swarm/M52/work/core_iia_L10_nr2_top_allow.json ]; then
  "$PY" -B swarm/M52/core.py 10 nr2 | grep -E '^(raw|guards|done)'
fi
sha256sum swarm/M52/work/core_iia_L10_nr2_top_allow.json
"$PY" -B swarm/M52/chart.py --spec plane --chart B --p "$P" ${SB:+--keep "$SB"} --out "iia_${P}_B" | cut -c1-1500
"$PY" -B swarm/M52/chart.py --spec plane --chart AN --p "$P" ${SA:+--keep "$SA"} --out "iia_${P}_AN" | cut -c1-1500
mv "swarm/M52/work/iia_${P}_B.ms" "swarm/M52/work/iia_${P}_AN.ms" "$OUT/"
sha256sum "$OUT/iia_${P}_B.ms" "$OUT/iia_${P}_AN.ms"
