#!/usr/bin/env bash
# Run from the repository root before rebuilding. Pass the successful build.log.
# Lake times are rounded and overlap. Trace mtimes measure the wall interval
# from the first to the last completion independently of the slot queue.
set -euo pipefail
log=$1
grep -q 'Build completed successfully' "$log"
grep -Eq 'Exit status: 0$' "$log"
grep -E 'Built QS[.]Proofs|Build completed|Command being timed|User time|System time|Elapsed \(wall|Maximum resident|Exit status' "$log"
mapfile -t modules < <(awk '/Built QS[.]Proofs/ {sub(/^QS.Proofs./,"",$4); print $4}' "$log")
echo "Proof modules rebuilt  ${#modules[@]}"
awk '/Built QS[.]Proofs/ {gsub(/[()]/,"",$5); sum += $5 * ($5 ~ /ms$/ ? 0.001 : 1)} END {printf "Sum of rounded Lake module times  %.2f s\n", sum}' "$log"
times=()
for name in "${modules[@]}"; do
  times+=("lean-pressure/.lake/build/lib/lean/QS/Proofs/$name.trace")
done
stat -c %Y "${times[@]}" | awk 'NR==1 || $1<lo {lo=$1} NR==1 || $1>hi {hi=$1} END {print "First to last trace completion  " hi-lo " s"}'
