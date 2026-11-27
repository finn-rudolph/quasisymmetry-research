#!/usr/bin/env bash
# M105 prior-art check: test of the proposed segment-marker fix (prior/segment_marker.patch) on a synthetic
# two-segment log: segment 0 killed inside a line (msolve's log is block-buffered), segment 1 from scratch.
# Last updated 2026-11-26 19:43 by the prior-art check of M105 (Claude Opus 5.5)
# usage (from the repository root; sw run starts Python, which starts bash):
#   swarm/sw run M105 -c "import subprocess,sys; sys.exit(subprocess.call(['bash','swarm/M105/prior/marker_test.sh',
#       '<msolve -v 2 log>','<dir>']))"   (run with swarm/M105/scratch/cal/g0e/g0e_L0_k1_g1.log, swarm/M105/scratch/patch)
#   <dir> holds a/ (the files as committed) and b/ (patched); the driver's mark() is taken from b/'s driver text.
set -euo pipefail
LOG=$1; D=$2; W=$(mktemp -d)
n=$(wc -c < "$LOG"); cut=$((n / 2))
# old driver: segment 0's cut log, then the marker appended by echo (glued to the cut line), then segment 1
{ echo "== segment 0: launch on nodeA 2026-11-26T00:00:00"; head -c $cut "$LOG"; } > "$W/old.log"
echo "== segment 1: launch on nodeB 2026-11-26T01:00:00" >> "$W/old.log"; cat "$LOG" >> "$W/old.log"
# new driver: the same, with the patched mark() (extracted from the patched driver)
OUT=$W; TAG=new; N=0; hostname() { echo nodeA; }
eval "$(sed -n '/^mark() {/,/; }$/p' "$D/b/swarm/M84/cluster/msolve_ckpt.sbatch")"
: > "$W/new.log"; mark launch; head -c $cut "$LOG" >> "$W/new.log"
N=1; hostname() { echo nodeB; }; mark launch; cat "$LOG" >> "$W/new.log"
echo "glued marker lines in old.log: $(grep -c '.== segment' "$W/old.log" || true); in new.log: $(grep -c '.== segment' "$W/new.log" || true)"
for f in old new; do for v in a b; do
  echo "--- f4prof ($v) on $f.log:"; python3 "$D/$v/swarm/M88/cluster/f4prof.py" "$W/$f.log" --bin 1e9 \
    | grep -E '^# == segment|^totals' | sed 's/ on node.*//'
done; done
echo "--- f4prof (a) on the single-segment log:"; python3 "$D/a/swarm/M88/cluster/f4prof.py" "$LOG" --bin 1e9 | grep '^totals'
rm -rf "$W"
