#!/usr/bin/env bash
# X112 proof referee: re-elaborate each module the lane added or changed, from source, one at a time, with
# `lake lean <file>` (writes no .olean; the imports are the worktree's built modules). Records exit status, wall
# time and the peak resident memory of the run's cgroup scope (polled from memory.peak).
# Usage, from the worktree root:  SW_CORES=12-15 SW_MEM_GB=3 swarm/X112/review/reelab.sh <out.tsv> <file>...
# (<file> relative to lean/). Exit 3 from swarm/sw lean = stopped by the memory cap or the timeout.
set -u
out=$1; shift
CG=/sys/fs/cgroup/user.slice/user-$(id -u).slice/user@$(id -u).service/swarm.slice
for f in "$@"; do
  t0=$(date +%s.%N)
  env SW_TIMEOUT=${SW_TIMEOUT:-1800} swarm/sw lean X112 lake lean "$f" > "${out%.tsv}.$(basename "$f" .lean).log" 2>&1 &
  pid=$!
  peak=0
  while kill -0 "$pid" 2>/dev/null; do
    for d in "$CG"/sw-lean-X112-"$pid"-*.scope; do
      [ -r "$d/memory.peak" ] && p=$(cat "$d/memory.peak") && [ "$p" -gt "$peak" ] && peak=$p
    done
    sleep 0.5
  done
  wait "$pid"; rc=$?
  t1=$(date +%s.%N)
  printf '%s\t%s\t%.1f\t%d\n' "$f" "$rc" "$(echo "$t1 - $t0" | bc)" "$((peak / 1048576))" | tee -a "$out"
done
