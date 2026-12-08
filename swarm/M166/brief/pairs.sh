#!/usr/bin/env bash
# All 15 coordinate-pair cuts of Z(kappa) (pair.py), one line each.  Usage (from the repository root):
#   swarm/M166/brief/pairs.sh SPEC [p] [seed] [timeout_per_pair]
# Single guard row (GUARD1=1), msolve -l 44, at most 1000 pairs per F4 step, cap 2.8 GB.  Exit 3 if any pair did not finish.
SPEC="$1"; P="${2:-65521}"; SEED="${3:-1}"; TMO="${4:-300}"
st=0
date
for pr in "t c" "t d" "t a" "t u" "t v" "c d" "c a" "c u" "c v" "d a" "d u" "d v" "a u" "a v" "u v"; do
  set -- $pr
  out=$(GUARD1=1 PAIRS=1000 MAXGB=2.8 SW_MEM_GB=3 SW_TIMEOUT=$((TMO+60)) swarm/sw run M166 swarm/M166/brief/pair.py "$SPEC" $1 $2 "$P" "$SEED" raw "$TMO" 4 2>&1)
  r=$(echo "$out" | grep -E "^RESULT|^NOT FINISHED" | head -1)
  m=$(echo "$out" | grep -oE "[0-9.]+ s; peak [0-9.]+ GB" | head -1)
  [ -z "$r" ] && r="ERROR: $(echo "$out" | tail -1)"
  echo "$r  [$m]"
  echo "$r" | grep -q "UNIT (cut empty)" || st=3
done
date
exit $st
