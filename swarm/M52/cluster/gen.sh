#!/usr/bin/env bash
# M52 generator for the cluster request IIA10 (swarm/M52/cluster/README.md).
# Last updated 2026-11-19 09:35 by M52 (Claude Opus 5.5)
# usage (from the repository root): bash swarm/M52/cluster/gen.sh <prime> <OUT dir> [<rows B> [<rows AN>]]   (rows: all | c0,c1,...)
# 1. builds the stage-10 (AX)(ii-a) core over Q with (h0, g0) symbolic (swarm/M52/core.py: M31's exporter qexp with
#    s0 = 0, top-down linear elimination with pivots const x h0^a g0^b (8h0 + g0)^c; about 50 s, 0.5 GB; the JSON is
#    deterministic, sha256 f45b0a4a...);
# 2. writes the two plane charts (swarm/M52/chart.py --ratio 1: nr2 promoted, a6v row dropped, a4v, a5v eliminated,
#    s1v -> nr2 s1v and nr3 -> nr2 nr3, split on L = nr2 L'):
#      <OUT>/iia_<prime>_B.ms   chart B : L' = 0 (s1v eliminated through it), inverse zt nr2 h0 g0 (8h0 + g0) - 1
#      <OUT>/iia_<prime>_AN.ms  chart AN: L' != 0, inverse zt nr2 h0 g0 (8h0 + g0) L' - 1
#    each restricted to the given core rows (all, or a comma list of core labels c0..c26 as printed by
#    chart.py; a subset is sound for a [1]); written and lint-checked by qslib.msolve.write_input;
#      <OUT>/iia_<prime>_AN_h1.ms  calibration: chart AN with the same rows on the line h0 = 1 (g0 symbolic).
set -euo pipefail
P=$1; OUT=$2; SB=${3:-all}; SA=${4:-all}
mkdir -p "$OUT" swarm/M52/work
PY=${PYTHON:-python3}
CORE=swarm/M52/work/core_iia_L10_nr2_top_allow.json
if [ ! -s "$CORE" ]; then
  "$PY" -B swarm/M52/core.py 10 nr2 | grep -E '^(raw|guards|done)'
fi
sha256sum "$CORE"
KB=(); [ "$SB" = all ] || KB=(--keep_labels "$SB")
KA=(); [ "$SA" = all ] || KA=(--keep_labels "$SA")
"$PY" -B swarm/M52/chart.py --spec plane --chart B --ratio 1 --p "$P" ${KB[@]+"${KB[@]}"} --out "iia_${P}_B" | cut -c1-2000
"$PY" -B swarm/M52/chart.py --spec plane --chart AN --ratio 1 --p "$P" ${KA[@]+"${KA[@]}"} --out "iia_${P}_AN" | cut -c1-2000
"$PY" -B swarm/M52/chart.py --spec h0=1 --chart AN --ratio 1 --p "$P" ${KA[@]+"${KA[@]}"} --out "iia_${P}_AN_h1" | cut -c1-2000
mv "swarm/M52/work/iia_${P}_B.ms" "swarm/M52/work/iia_${P}_AN.ms" "swarm/M52/work/iia_${P}_AN_h1.ms" "$OUT/"
sha256sum "$OUT/iia_${P}_B.ms" "$OUT/iia_${P}_AN.ms" "$OUT/iia_${P}_AN_h1.ms"
