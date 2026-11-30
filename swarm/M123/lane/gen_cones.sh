#!/usr/bin/env bash
# M123: msolve inputs (guards at weight 4) of M119's stage-10 system on planes through the origin ("cones"), written
# as 2-parameter families (h, g, s, eps) = (linear forms in a, eps = c); by the hidden grading a cone family with eps
# free covers the whole plane through the origin (every point with eps = 1/lambda^2 after scaling).
#
# usage (repository root; python with python-flint as PY, default python3):
#   bash swarm/M123/lane/gen_cones.sh OUTDIR PRIME
# writes OUTDIR/full_residuals.txt (sha256 checked) and OUTDIR/<tag>_p<PRIME>_zg4.ms for each plane:
#   cone_hs    h = s        (1, a, 1, c)            guards a, c          contains the line (1, g0, 1)
#   cone_g2h   g = -2h      (1, -2, a, c)           guards a, c          contains (1, -2, s0)   [0ffe66e9]
#   cone_g2hp  g = 2h       (1, 2, a, c)            guards a, c          contains (3, 6, s0)    [7773d0ac]
#   cone_g4h   g = -4h      (1, -4, a, c)           guards a, c          contains (3, -12, s0)  [7773d0ac]
#   cone_3g7h  3g = -7h     (3, -7, a, c)           guards a, c          contains (3, -7, s0)   [1de2d8ff]
#   cone_2h3s  2h = 3s      (3, a, 2, c)            guards a, c          contains (3, g0, 2)    [1de2d8ff]
#   cone_2g7s  2g = -7s     (a, -7, 2, c)           guards a, c          contains (h0, -7, 2)   [1de2d8ff]
#   cone_s2h   s = -2h      (1, a, -2, c)           guards a, c          M119's plane s0 = -2h0
#   cone_v0    v = 0        (1, 4-4a, a, c)         guards 1-a, a, c     g0 - 4h0 + 4s0 = 0, the boundary of D_ell
#   cone_M60   M60's line   (3+5a, -7+2a, 2+11a, c) guards 3+5a, -7+2a, 2+11a, c   contains (3+5t, -7+2t, 2+11t)
set -euo pipefail
OUT=$1; P=$2; PY=${PY:-python3}
bash swarm/M123/lane/gen_residuals.sh "$OUT"
F="$OUT/full_residuals.txt"
gen() {   # tag h g s guards
  local tag=$1
  $PY swarm/M123/lane/param_system.py "$F" a,c "$2" "$3" "$4" c "$OUT/${tag}_p$P.ms" "$P" --guards "$5" > /dev/null
  $PY -B -m qslib.msolve reweight "$OUT/${tag}_p$P.ms" "$OUT/${tag}_p${P}_zg4.ms" --guards 4 | grep -E "^out:"
}
gen cone_hs 1 a 1 a,c
gen cone_g2h 1 "(-2)" a a,c
gen cone_g2hp 1 2 a a,c
gen cone_g4h 1 "(-4)" a a,c
gen cone_3g7h 3 "(-7)" a a,c
gen cone_2h3s 3 a 2 a,c
gen cone_2g7s a "(-7)" 2 a,c
gen cone_s2h 1 a "(-2)" a,c
gen cone_v0 1 "4-4*a" a "1-a,a,c"
gen cone_M60 "3+5*a" "(-7)+2*a" "2+11*a" "3+5*a,(-7)+2*a,2+11*a,c"
