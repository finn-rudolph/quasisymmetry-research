#!/usr/bin/env bash
# M141 late referee: p-adic lifts (lane/lift.py p 40 k) of census leftovers, in chunks of 24 points (memory).
# Usage: lift_runs.sh c17b | c13off | c13q | c11b     (cores 12-15, one thread; 1-8 min per chunk)
#   c17b   all 944 C17b leftovers to 17^4  -> lift_c17b_all.txt (the 5 Dec run was stopped after 276 points)
#   c13off the 96 C13b T-varying leftovers off the quartic to 13^3 -> lift_c13b_offquartic_all.txt
#   c13q   the 296 C13b T-varying leftovers on the quartic to 13^3 -> lift_c13b_Tvar_quartic_all.txt
#   c11b   all 1008 C11b leftovers to 11^3 -> lift_c11b_all.txt
# Inputs c13b_Tvar_offquartic.json, c13b_Tvar_quartic.json: pattern.py's split of review/c13b_other_kvar_Tvar.json
# by 4 nu^2 k0^2 + 1 = 0 mod 13.
set -u
cd "$(dirname "$0")/../../../.."
L=swarm/M141/review/late
case $1 in
  c17b) P=17; K=4; IN=rounds/R16/cluster_out/M141_C17b/C17b2_merged_other.json; OUT=$L/lift_c17b_all.txt ;;
  c13off) P=13; K=3; IN=$L/c13b_Tvar_offquartic.json; OUT=$L/lift_c13b_offquartic_all.txt ;;
  c13q) P=13; K=3; IN=$L/c13b_Tvar_quartic.json; OUT=$L/lift_c13b_Tvar_quartic_all.txt ;;
  c11b) P=11; K=3; IN=rounds/R16/cluster_out/M141_C11b/merged_other.json; OUT=$L/lift_c11b_all.txt ;;
  *) echo "usage: $0 c17b|c13off|c13q|c11b"; exit 2 ;;
esac
TMP=$(mktemp -d)
python3 -I -c "
import json, sys
d = json.load(open('$IN')); S = d['survivors']
for i in range(0, len(S), 24):
    json.dump({'p': d['p'], 'survivors': S[i:i + 24]}, open('$TMP/c_%03d.json' % (i // 24), 'w'))
"
for f in "$TMP"/c_*.json; do
  SW_CORES=12-15 SW_THREADS=1 SW_TIMEOUT=1800 swarm/sw run M141 swarm/M141/lane/lift.py $P 40 $K 24 "$f" 2>&1
done > "$OUT"
echo DONE >> "$OUT"
rm -r "$TMP"
