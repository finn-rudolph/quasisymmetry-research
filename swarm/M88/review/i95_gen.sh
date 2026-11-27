#!/usr/bin/env bash
# Last updated 2026-11-26 20:16 by the I95 checker (Claude Opus 5.5) (swarm/M88/review/I95_CHECK.md)
# usage (from the repository root): bash swarm/M88/review/i95_gen.sh <prime> <OUT dir>
# R11 I95: (AX)(i) at stage 11 on the guard plane h0 = 0 by M60's pipeline (recipe of swarm/M88/REVIEW.md Open ends 2),
# regenerated independently of the referee's scripts, with its controls:
# 1. raw export exp60.py 11 0 sym sym (exact over Q, about 26 s), once into <OUT>/raw_L11_0ss.json;
# 2. the plane core core60 (0, t, u) --order lin and its weighted input (ms60 --wsub, level weights)
#      <OUT>/h0p_wlev_<P>.ms        the plane h0 = 0, g0 s0 != 0 (expected [1]; msolve -g 2 -l 44 -m 300)
# 3. on the generic line g0 = 44669 + 3566 T, s0 = 34119 + 19859 T (swarm/M88/review/i95_line.py):
#      <OUT>/l11w_<P>.ms            the stage-11 plane core on the line, weighted (expected [1]; -l 44)
#      <OUT>/l11wp_<P>.sing         the same rows, unsubstituted, Singular std in wp(level weights) (expected unit)
#      <OUT>/ctl9_<P>.ms            positive control: core60 --stages 5,...,9 on the plane, on the line, DRL,
#                                   unweighted (expected NON-unit, -l 2: the line meets M70's curve C0)
#      <OUT>/ctl9wp_<P>.sing        the same control in Singular, wp(level weights), unsubstituted (expected non-unit)
#      <OUT>/ctl9g_<P>.ms           the control on the axis-parallel line g0 = T, s0 = 34119 (lower degree in T;
#                                   expected NON-unit, -l 2)
# 4. lints the msolve inputs, prints sha256 and compares them with the table below (exit 1 on a difference).
set -euo pipefail
P=$1; OUT=$2
mkdir -p "$OUT"
OUT=$(cd "$OUT" && pwd)
PY=${PYTHON:-python3}
export PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH="$(pwd)${PYTHONPATH:+:$PYTHONPATH}"
W="s1v=3,s2v=5,nr2=2,nr3=4,nr4=6,nr5=8,nr6=10,nr7=12,ni2=3,ni3=5,ni4=7,ni5=9,ni6=11,ni7=13"
LINE="44669 3566 34119 19859"
RAW="$OUT/raw_L11_0ss.json"
if [ ! -s "$RAW" ]; then
  "$PY" -B swarm/M60/exp60.py 11 0 sym sym "$RAW.tmp" | grep -E '^EXPORTED' | sed "s#$OUT/##"
  mv "$RAW.tmp" "$RAW"
fi
echo "raw sha256 $(sha256sum "$RAW" | cut -c1-64)"
"$PY" -B swarm/M60/core60.py "$RAW" "$P" - t u "$OUT/core_h0_$P.pkl" --order lin | grep -E '^core' | sed -E 's/tdeg .*guards/... guards/'
"$PY" -B swarm/M60/core60.py "$RAW" "$P" - t u "$OUT/core9_h0_$P.pkl" --order lin --stages 5,6,7,8,9 | grep -E '^core' | sed -E 's/tdeg .*guards/... guards/'
M60_SCR="$OUT" "$PY" -B swarm/M60/ms60.py "$OUT/core_h0_$P.pkl" "h0p_wlev_$P" --wsub "$W" --write-only 1 | sed "s#$OUT/##"
"$PY" -B swarm/M88/review/i95_line.py "$OUT/core_h0_$P.pkl" "$OUT/l11w_$P" $LINE --wsub "$W" | sed "s#$OUT/##"
"$PY" -B swarm/M88/review/i95_line.py "$OUT/core_h0_$P.pkl" "$OUT/l11wp_$P" $LINE --wsub "$W" --sing wp --ms 0 | sed "s#$OUT/##"
"$PY" -B swarm/M88/review/i95_line.py "$OUT/core9_h0_$P.pkl" "$OUT/ctl9_$P" $LINE | sed "s#$OUT/##"
"$PY" -B swarm/M88/review/i95_line.py "$OUT/core9_h0_$P.pkl" "$OUT/ctl9wp_$P" $LINE --wsub "$W" --sing wp --ms 0 | sed "s#$OUT/##"
"$PY" -B swarm/M88/review/i95_line.py "$OUT/core9_h0_$P.pkl" "$OUT/ctl9g_$P" 0 1 34119 0 | sed "s#$OUT/##"
"$PY" -m qslib.msolve lint "$OUT/h0p_wlev_$P.ms" "$OUT/l11w_$P.ms" "$OUT/ctl9_$P.ms" "$OUT/ctl9g_$P.ms" | sed "s#$OUT/##" | tail -2
cd "$OUT"
sha256sum h0p_wlev_$P.ms l11w_$P.ms ctl9_$P.ms l11wp_$P.sing ctl9wp_$P.sing ctl9g_$P.ms
# inputs regenerated on the workstation by the I95 checker (26 Nov), the planes equal to the referee's
# (swarm/M88/review/ref_runs.txt Sec. 8)
declare -A EXP
EXP[65521]="f508553aa1a0abd844dc7343bb11cfbaba809f98fa659e9e9a15540e4c067f7e d6616d8f4e82f62d292e2d332137910745e7dfebbcd6c4377ac5b52d07a2c297 612136ec63b07975af015ad2db612d10da0f939ed5716954142b221ee1dbcab0 50b6fe6d47eb80aa7a8cb4b406414a0f81da21ff3d37cf4d702eda9c148e5f6b 39cfcbf524829f9f1e546d19072423c776c32ea0f68804b7c5791671522ce18b 83be3cbcba8c1f17cb97808ffc95d58cee0a63b2a608889e9162a1ef89ea965d"
EXP[65519]="03f243130bfa99b7a80205cbd4cbe6e568b4f737aa01ffddcbb3ca8d3c932762 b740d68096bc040e1aeab9c2f5358bcadc47dd33f11c69fbed5782aa46076942 c58b1ba2e48043dceec013bf8a8d0fbb8081241e4ff8b47626b648842af13c87 309149f407c33e5aa56f6357ea5732dbfbc8e15f08ee3c9b56a67fcd9f5a37a6 293c6ccaed13d745e5ce7bc5cf5e89425c07772eb1690d246e075a3952474556 32fcf88f6631253f27fe7a9efb541e1276412e3e447f9ae4c9dc2f05edab90fc"
if [ -n "${EXP[$P]:-}" ]; then
  read -r e1 e2 e3 e4 e5 e6 <<< "${EXP[$P]}"
  got=($(sha256sum h0p_wlev_$P.ms l11w_$P.ms ctl9_$P.ms l11wp_$P.sing ctl9wp_$P.sing ctl9g_$P.ms | cut -c1-64))
  if [ "${got[0]}" = "$e1" ] && [ "${got[1]}" = "$e2" ] && [ "${got[2]}" = "$e3" ] && [ "${got[3]}" = "$e4" ] \
     && [ "${got[4]}" = "$e5" ] && [ "${got[5]}" = "$e6" ]; then
    echo "input hashes as tested on the workstation (plane, line, two controls, two Singular scripts): OK"
  else
    echo "input hashes DIFFER from the workstation's: stop"; exit 1
  fi
fi
