#!/usr/bin/env bash
# Last updated 2026-11-23 17:54 by the algorithms assessor of round 10 (Claude Opus 5.5)
# msolve 0.11.0 option benchmark on one known UNIT case: (ii-a) chart AN on the line h0 = 1, Kummer weights
# (a2v, a3v, s1v, nr2, nr3) = (2, 4, 1, 1, 2), mod 65521 (M61's input, sha256 893d02e9...; M61 NOTES 09:33: [1] in
# 109.7 s at -t 2 -l 44 -m 300, 920 MB).
# Build the input (4 s):  .venv/bin/python -B swarm/M61/chart61.py --spec h0=1 --chart AN --ratio 1 --p 65521 \
#                          --kummer a2v=2,a3v=4,s1v=1,nr2=1,nr3=2 --outdir $DIR --out lANr_h1_k24112_p65521
# Usage: bash rounds/R10/algorithms/bench_msolve.sh <input.ms> <outdir> <tag> <msolve options...>
# Cores 16-19 are E-cores of an i9-13900H (4.1 GHz): compare options with each other, not with P-core timings.
# Runs on cores 16-19 under a 3 GB address-space limit with OMP_NUM_THREADS set (K31), timeout 900 s.
set -u
IN=$1; OUT=$2; TAG=$3; shift 3
mkdir -p "$OUT"
THR=4
for a in "$@"; do :; done
for ((i=1;i<=$#;i++)); do if [ "${!i}" = "-t" ]; then j=$((i+1)); THR=${!j}; fi; done
export OMP_NUM_THREADS=$THR
# msolve writes its -v 2 log to stderr; GNU time writes to its own file (-o)
( ulimit -v 3000000; /usr/bin/time -v -o "$OUT/$TAG.time" taskset -c 16-19 timeout 900 msolve -f "$IN" \
    -o "$OUT/$TAG.answer" -v 2 "$@" ) > "$OUT/$TAG.log" 2>&1
rc=$?
el=$(grep "Elapsed (wall" "$OUT/$TAG.time" | awk '{print $NF}')
rss=$(grep "Maximum resident" "$OUT/$TAG.time" | awk '{print $NF}')
ans=$(tr -d '\n' < "$OUT/$TAG.answer" 2>/dev/null | grep -o '\[1\]:' | head -1)
st=$(grep -E "^symbolic prep|^update  |^linear algebra  |^#zero reductions|^#pairs reduced|^max. matrix|^overall" "$OUT/$TAG.log" | tr -s ' ' | tr '\n' ';')
echo "$TAG | opts: $* | rc=$rc | wall=$el | maxrss_kb=$rss | answer=${ans:-none} | $st"
