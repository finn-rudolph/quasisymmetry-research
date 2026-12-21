#!/usr/bin/env bash
# M330: alternate builds of two versions of some files, A = the committed one (HEAD), B = the working copy, and time
# the given modules after each (peak.sh: wall, peak, CPU), so that both versions see the same machine load. Give the
# imports first, so that each step builds one module. Restores B at the end.
#   swarm/M330/ab.sh ROUNDS FILE[,FILE...] MODULE...      (FILE relative to the checkout root)
# Runs of 21 Dec: `ab.sh 2 lean-pressure/QS/Lib/CertProducts.lean QS.Lib.CertProducts QS.Lib.CertStep ...`
# (the checker, B = the shorter operand outer) and `ab.sh 2 <the two evaluators> QS.Data.ConicFifthSlotsFull
# QS.Data.ConicFifthSlotsHalf` (the data, B = linters off).
root=$(cd "$(dirname "$0")/../.." && pwd)
n=$1; IFS=, read -ra files <<< "$2"; shift 2
keep=$(mktemp -d)
for f in "${files[@]}"; do mkdir -p "$keep/$(dirname "$f")"; cp "$root/$f" "$keep/$f"; done
for r in $(seq "$n"); do
  for v in A B; do
    for f in "${files[@]}"; do
      if [ $v = A ]; then git -C "$root" show "HEAD:$f" > "$root/$f"; else cp "$keep/$f" "$root/$f"; fi
    done
    echo "## round $r, version $v, $(date +%T), load $(cut -d' ' -f1 /proc/loadavg)"
    "$root/swarm/M330/peak.sh" "$@"
  done
done
for f in "${files[@]}"; do cp "$keep/$f" "$root/$f"; done
rm -r "$keep"
