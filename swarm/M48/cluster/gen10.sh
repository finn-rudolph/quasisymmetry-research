#!/usr/bin/env bash
# M48 generator for the cluster request C10SYM (swarm/M48/cluster/README.md).
# Last updated 2026-11-19 05:05 by M48 (Claude Opus 5.5)
# usage (from the repository root): bash swarm/M48/cluster/gen10.sh <prime> <OUT dir>
# Builds the stage-10 (AX0)(i) core with (h, s, g1) ALL symbolic mod <prime> (model J, g1 promoted to a parameter,
# top-down elimination with pivots = constant x monomial in h, s, g1; about 90 s, 150 MB) and writes the two chart
# inputs (all 17 core equations; lint-checked by qslib.msolve.write_input):
#   <OUT>/C10_<prime>_B.ms   chart B : core + Q = 0           guard h*s*g1      (one Rabinowitsch variable zg0)
#   <OUT>/C10_<prime>_AN.ms  chart AN: core                   guard h*s*g1*Q
# Q = the non-monomial factor of the k3v1-coefficient of the smallest core equation (degree 4, linear in g1).
set -euo pipefail
P=$1; OUT=$2
mkdir -p "$OUT"
PY=${PYTHON:-python3}
"$PY" -B swarm/M48/core.py --stage 10 --prime "$P" --tag "c10sym_p$P" | grep -E '^(RAW|CORE)' | cut -c1-600
for C in B AN; do
  "$PY" -B swarm/M48/chart.py --core "c10sym_p$P" --chart $C --dry 1 --tagout "C10_${P}_$C" | cut -c1-1500
  mv "swarm/M48/runs/C10_${P}_$C.ms" "$OUT/C10_${P}_$C.ms"
done
sha256sum "$OUT/C10_${P}_B.ms" "$OUT/C10_${P}_AN.ms"
