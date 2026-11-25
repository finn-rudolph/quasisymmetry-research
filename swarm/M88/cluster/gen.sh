#!/usr/bin/env bash
# M88 generator for the cluster requests M88/GEN, M88/W11H3L, M88/W11H3 (swarm/M88/cluster/README.md).
# Last updated 2026-11-25 08:58 by M88 (Claude Opus 5.5)
# usage (from the repository root): bash swarm/M88/cluster/gen.sh <prime> <OUT dir> [<kummer weights>]
# (AX)(i) at nominal stage 11 on the plane h0 = 3, M60's core, weighted F4 by the Kummer substitution (K70):
# 1. the raw stage-11 export with h0 = 3 and (g0, s0) symbolic, exact over Q (M31's qexp via swarm/M60/exp60.py,
#    about 50 s, under 2 GB); written once into <OUT>/raw_L11_3ss.json and reused for the second prime;
# 2. M60's core mod <prime> (swarm/M60/core60.py --order lin: linear elimination with parameter-monomial pivots,
#    guards = the irreducible factors of the pivots):
#      plane   (h0, g0, s0) = (3, t, u)                  -> <OUT>/core_h3_<prime>.pkl   (50 polys expected)
#      line    (h0, g0, s0) = (3, 2t - 7, 2 + 11t)        -> <OUT>/core_h3l_<prime>.pkl  (48 polys at 65521, 53 at
#              65519: the greedy pivot rows differ by prime, the pivots are g0^a s0^b in both; the in-plane
#              generic line of swarm/M88/prior/line_calibration.txt)
# 3. the msolve inputs (swarm/M60/ms60.py --wsub ... --write-only 1, written by qslib.msolve.write_input; guard
#    h0 g0 s0 times the pivot guards, as polynomials in t (u), Kummer-substituted too; one Rabinowitsch inverse):
#      <OUT>/w11h3_<prime>.ms    the plane, variables s1v nr2 nr3 ni2 ni3 t u + the inverse
#      <OUT>/w11h3l_<prime>.ms   the line
#    weights (s1v, nr2, nr3, ni2, ni3) = (2, 1, 3, 2, 5) (M60's plane vector; I75 tested x2, x3: slower on the line);
#    the third argument overrides them (e.g. s1v=4,nr2=2,nr3=6,ni2=4,ni3=10);
# 4. lints both inputs (python -m qslib.msolve lint; exit 1 on an error; the plane has two exact duplicate rows, M60
#    Sec. 4: lint warns, harmless) and prints their sha256;
# 5. at 65521 and 65519 with the default weights: compares both sha256 with the inputs tested on the workstation
#    (swarm/M88/cluster/README.md) and exits 1 on a difference (fail-closed: gen_solve then exits 2, and a plane job
#    queued with afterok does not start on an input nobody has seen).
set -euo pipefail
P=$1; OUT=$2; W=${3:-s1v=2,nr2=1,nr3=3,ni2=2,ni3=5}
mkdir -p "$OUT"
OUT=$(cd "$OUT" && pwd)
PY=${PYTHON:-python3}
export PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH="$(pwd)${PYTHONPATH:+:$PYTHONPATH}"
RAW="$OUT/raw_L11_3ss.json"
if [ ! -s "$RAW" ]; then
  "$PY" -B swarm/M60/exp60.py 11 3 sym sym "$RAW.tmp" | grep -E '^EXPORTED' | sed "s#$OUT/##"
  mv "$RAW.tmp" "$RAW"
fi
echo "raw sha256 $(sha256sum "$RAW" | cut -c1-64)"
"$PY" -B swarm/M60/core60.py "$RAW" "$P" - t u "$OUT/core_h3_$P.pkl" --order lin | grep -E '^core' | cut -c1-600
"$PY" -B swarm/M60/core60.py "$RAW" "$P" - '2*t-7' '2+11*t' "$OUT/core_h3l_$P.pkl" --order lin | grep -E '^core' | cut -c1-600
M60_SCR="$OUT" "$PY" -B swarm/M60/ms60.py "$OUT/core_h3_$P.pkl" "w11h3_$P" --wsub "$W" --write-only 1 | sed "s#$OUT/##"
M60_SCR="$OUT" "$PY" -B swarm/M60/ms60.py "$OUT/core_h3l_$P.pkl" "w11h3l_$P" --wsub "$W" --write-only 1 | sed "s#$OUT/##"
"$PY" -m qslib.msolve lint "$OUT/w11h3_$P.ms" "$OUT/w11h3l_$P.ms" | sed "s#$OUT/##"
sha256sum "$OUT/w11h3_$P.ms" "$OUT/w11h3l_$P.ms" | sed "s#$OUT/##"
if [ $# -lt 3 ]; then
  case $P in
    65521) EXP="83fe83654e8671c817177894e71217107a3f48cc08b377ce59001c3c19f66e4e b46b622785a2240d9c501ba27b337051372602c10f9fba3b878e07a1d36cc0b4" ;;
    65519) EXP="f85dbd2ea5ad7fcab3c5ac671903948d320cbf79d029213dc64b40282f430303 8611574d6a439863102a53256103f143fa59d3d0a065af966a2b8a703c7e0e87" ;;
    *) EXP="" ;;
  esac
  if [ -n "$EXP" ]; then
    GOT="$(sha256sum "$OUT/w11h3_$P.ms" | cut -c1-64) $(sha256sum "$OUT/w11h3l_$P.ms" | cut -c1-64)"
    [ "$GOT" = "$EXP" ] || { echo "INPUT HASH MISMATCH at $P: got $GOT, expected $EXP"; exit 1; }
    echo "input hashes as tested on the workstation (plane, line): OK"
  fi
fi
