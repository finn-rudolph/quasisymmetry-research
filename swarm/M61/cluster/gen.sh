#!/usr/bin/env bash
# M61 generator for the cluster request IIA10W (swarm/M61/cluster/README.md).
# Last updated 2026-11-21 10:45 by M61 (Claude Opus 5.5)
# usage (from the repository root): bash swarm/M61/cluster/gen.sh <prime> <OUT dir>
# 1. builds the stage-10 (AX)(ii-a) core over Q with (h0, g0) symbolic into <OUT> (swarm/M61/core61.py = M52's core.py
#    with a configurable output directory; about 30-50 s, 0.5 GB) and checks its sha256 (f45b0a4a..., the core of
#    M52's IIA10); stops with status 1 if it differs;
# 2. writes, with swarm/M61/chart61.py (M52's chart.py --ratio 1 plus a line restriction and a Kummer substitution):
#      <OUT>/iiaW_<prime>_l1.ms   chart AN on the generic line (h0, g0) = (1234 + 567t, 891 + 2345t) (calibration)
#      <OUT>/iiaW_<prime>_AN.ms   chart AN on the (h0, g0)-plane
#    both in the weighted order (a2v, a3v, s1v, nr2, nr3) = (2, 4, 1, 1, 2) by the Kummer substitution
#    a2v -> a2v^2, a3v -> a3v^4, nr3 -> nr3^2 (knowledge K70; sound for a [1]); inverse
#    zt nr2 h0 g0 (8h0 + g0) L' - 1 (L' substituted too); written and lint-checked by qslib.msolve.write_input;
# 3. prints the sha256 of both inputs (to compare with the README's table) and the split factor E0 / L' of each chart.
set -euo pipefail
P=$1; OUT=$2
mkdir -p "$OUT"
PY=${PYTHON:-python3}
CORE="$OUT/core_iia_L10_nr2_top_allow.json"
if [ ! -s "$CORE" ]; then
  M61_CORE_DIR="$OUT" "$PY" -B swarm/M61/core61.py 10 nr2 | grep -E '^(raw|guards|done)'
fi
SHA=$(sha256sum "$CORE" | cut -c1-64)
echo "core sha256 $SHA"
[ "$SHA" = f45b0a4addfcc69e47d261dca819be583bfeb567cdff5633518649a6302a5ce6 ] || { echo "core differs from M52's IIA10 core"; exit 1; }
K=a2v=2,a3v=4,nr3=2
"$PY" -B swarm/M61/chart61.py --core "$CORE" --line 1234,567,891,2345 --chart AN --ratio 1 --p "$P" --kummer "$K" --outdir "$OUT" --out "iiaW_${P}_l1" | cut -c1-1500
"$PY" -B swarm/M61/chart61.py --core "$CORE" --spec plane --chart AN --ratio 1 --p "$P" --kummer "$K" --outdir "$OUT" --out "iiaW_${P}_AN" | cut -c1-1500
sha256sum "$OUT/iiaW_${P}_l1.ms" "$OUT/iiaW_${P}_AN.ms"
