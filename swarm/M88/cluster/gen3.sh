#!/usr/bin/env bash
# M88 generator for T3 (the brief's "Scope added 25 Nov"): the plane s0 = 2 (step 1) and the three-parameter run of
# (AX)(i) at stage 11 with its calibration line and plane (step 2). swarm/M88/cluster/README.md, sections W11S2, W11ALL.
# Last updated 2026-11-25 11:53 by M88 (Claude Opus 5.5)
# usage (from the repository root): bash swarm/M88/cluster/gen3.sh <prime> <OUT dir> [<kummer weights of step 2>]
# 1. the raw stage-11 export with (h0, g0, s0) all symbolic, exact over Q (M31's qexp via swarm/M60/exp60.py; about
#    100 s locally); written once into <OUT>/raw_L11_sss.json;
# 2. M60's three-parameter core mod <prime> (swarm/M60/core60.py --order lin with (h0, g0, s0) = (t, u, v): linear
#    elimination with parameter-monomial pivots, so the guards are h0, g0, s0 only; 52 polys expected);
# 3. from that core, by substitution (swarm/M60/spec60.py; valid because every pivot is a monomial in h0, g0, s0):
#      the calibration plane (h0, g0, s0) = (3, a, b)              -> core3p_<prime>.pkl
#      the calibration line  (h0, g0, s0) = (3, 2a - 7, 2 + 11a)   -> core3l_<prime>.pkl  (W11H3L's line)
# 4. the msolve inputs in one weighted order (Kummer substitution, K70; swarm/M60/ms60.py --wsub ... --write-only 1;
#    guard h0 g0 s0 times the pivot guards, one Rabinowitsch inverse):
#      <OUT>/w11all_<prime>.ms   all three parameters (variables zg0, s1v, nr2, nr3, ni2, ni3, t, u, v)
#      <OUT>/w11allp_<prime>.ms  the plane h0 = 3 from the three-parameter core (same weights)
#      <OUT>/w11alll_<prime>.ms  the line (same weights)
#    default weights (s1v, nr2, nr3, ni2, ni3) = (3, 2, 4, 3, 5) (M60's covering vector of the three-parameter core,
#    parameters weight 1); the third argument overrides them;
# 5. step 1, as T1 (core60 directly on the plane, from the same raw export): the plane (h0, g0, s0) = (t, u, 2) and
#    its in-plane line (3 + 5t, 2t - 7, 2), weights (2, 1, 3, 2, 4) (M60's vector for s0 = 2):
#      <OUT>/w11s2_<prime>.ms, <OUT>/w11s2l_<prime>.ms   (guard h0 g0 times the pivot guards)
# 6. lints the five inputs and prints their sha256; at 65521 and 65519 with the default weights compares them with
#    the inputs tested on the workstation and exits 1 on a difference (fail-closed, as gen.sh).
set -euo pipefail
P=$1; OUT=$2; W=${3:-s1v=3,nr2=2,nr3=4,ni2=3,ni3=5}
mkdir -p "$OUT"
OUT=$(cd "$OUT" && pwd)
PY=${PYTHON:-python3}
export PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH="$(pwd)${PYTHONPATH:+:$PYTHONPATH}"
RAW="$OUT/raw_L11_sss.json"
if [ ! -s "$RAW" ]; then
  "$PY" -B swarm/M60/exp60.py 11 sym sym sym "$RAW.tmp" | grep -E '^EXPORTED' | sed "s#$OUT/##"
  mv "$RAW.tmp" "$RAW"
fi
echo "raw sha256 $(sha256sum "$RAW" | cut -c1-64)"
"$PY" -B swarm/M60/core60.py "$RAW" "$P" t u v "$OUT/core3_$P.pkl" --order lin | grep -E '^core' | cut -c1-400
"$PY" -B swarm/M60/spec60.py "$OUT/core3_$P.pkl" "$OUT/core3p_$P.pkl" 3 a b | tail -1 | cut -c1-200
"$PY" -B swarm/M60/spec60.py "$OUT/core3_$P.pkl" "$OUT/core3l_$P.pkl" 3 '2*a-7' '2+11*a' | tail -1 | cut -c1-200
M60_SCR="$OUT" "$PY" -B swarm/M60/ms60.py "$OUT/core3_$P.pkl" "w11all_$P" --wsub "$W" --write-only 1 | sed "s#$OUT/##"
M60_SCR="$OUT" "$PY" -B swarm/M60/ms60.py "$OUT/core3p_$P.pkl" "w11allp_$P" --wsub "$W" --write-only 1 | sed "s#$OUT/##"
M60_SCR="$OUT" "$PY" -B swarm/M60/ms60.py "$OUT/core3l_$P.pkl" "w11alll_$P" --wsub "$W" --write-only 1 | sed "s#$OUT/##"
W2=s1v=2,nr2=1,nr3=3,ni2=2,ni3=4
"$PY" -B swarm/M60/core60.py "$RAW" "$P" t u 2 "$OUT/core_s2_$P.pkl" --order lin | grep -E '^core' | cut -c1-300
"$PY" -B swarm/M60/core60.py "$RAW" "$P" '3+5*t' '2*t-7' 2 "$OUT/core_s2l_$P.pkl" --order lin | grep -E '^core' | cut -c1-300
M60_SCR="$OUT" "$PY" -B swarm/M60/ms60.py "$OUT/core_s2_$P.pkl" "w11s2_$P" --wsub "$W2" --write-only 1 | sed "s#$OUT/##"
M60_SCR="$OUT" "$PY" -B swarm/M60/ms60.py "$OUT/core_s2l_$P.pkl" "w11s2l_$P" --wsub "$W2" --write-only 1 | sed "s#$OUT/##"
T="w11all_$P.ms w11allp_$P.ms w11alll_$P.ms w11s2_$P.ms w11s2l_$P.ms"
(cd "$OUT" && "$PY" -m qslib.msolve lint $T)
(cd "$OUT" && sha256sum $T)
if [ $# -lt 3 ]; then
  case $P in
    65521) EXP="2e0d72b8faac39f0ce8ccdd61994ef8e05cce13733116130e06aab567b9a9717 842fc11e60b1b2e35b12b4fe71f47fb062f7e8093f21510afb730fb9fc7a73a8 0897fd379453df314057716cde6cba16f90cd50635d4c51db9da4392aa52cb68 aa262267b16aac1be68e8b4810f9b45ffeb67f8db6896dda76fd6d3429f598e2 43b9711c7266d4e3517a1e90f990f5b8a7911129c05211ff10c0375d23809697" ;;
    65519) EXP="99d7d4b05a89baf7f6dce4f8bd0292bee8f161fd04c42f466e68a17585af753e 17352d7766476bda897ee75c6fdc73c013f85e7d191d2dfb4cad59c68f07de0e e95d82b627efd366a94b1dad249efb88b4f9de7b64c1984666b13c550081b4c6 83ffb0cd97e8f94ca02b62cd67982a0d127d59ae377d253c35fccf3b993e7d28 48fd88d4bf94280d54e52d51cce21315309788be7ab1391da24b560abaef6f5f" ;;
    *) EXP="" ;;
  esac
  if [ -n "$EXP" ]; then
    GOT=$(cd "$OUT" && sha256sum $T | cut -c1-64 | tr '\n' ' ' | sed 's/ $//')
    [ "$GOT" = "$EXP" ] || { echo "INPUT HASH MISMATCH at $P: got $GOT, expected $EXP"; exit 1; }
    echo "input hashes as tested on the workstation (all, allp, alll, s2, s2l): OK"
  fi
fi
