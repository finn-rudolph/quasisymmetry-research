#!/usr/bin/env bash
# M330: build lean-pressure modules one at a time (`swarm/sw lean-pressure M330 lake build MOD`, in import order) and
# sample the peak resident memory (VmHWM) of every `lean` process whose working directory is this worktree's
# lean-pressure/, every 0.1 s. Prints: module, rc, wall s, Lake's line, peak MB. The sampling can miss at most the
# last 0.1 s of a process, so the peak is a lower bound.
root=$(cd "$(dirname "$0")/../.." && pwd)
proj="$root/lean-pressure"
for mod in "$@"; do
  log=$(mktemp)
  t0=$(date +%s.%N)
  SW_MEM_GB=${SW_MEM_GB:-4} "$root/swarm/sw" lean-pressure M330 lake build "$mod" > "$log" 2>&1 &
  bpid=$!
  peak=0
  while kill -0 "$bpid" 2>/dev/null; do
    for p in /proc/[0-9]*; do
      [ "$(cat "$p/comm" 2>/dev/null)" = lean ] || continue
      [ "$(readlink "$p/cwd" 2>/dev/null)" = "$proj" ] || continue
      h=$(awk '/VmHWM/ {print $2}' "$p/status" 2>/dev/null)
      [ -n "$h" ] && [ "$h" -gt "$peak" ] && peak=$h
    done
    sleep 0.1
  done
  wait "$bpid"; rc=$?
  t1=$(date +%s.%N)
  line=$(grep -E "Built $mod \(" "$log" | tail -1)
  others=$(grep -E "Built " "$log" | grep -v "Built $mod " | sed 's/.*Built //' | tr '\n' ' ')
  printf '%s\trc=%s\twall=%.1fs\t%s\tpeak=%dMB\n' "$mod" "$rc" "$(echo "$t1 - $t0" | bc)" "${line##*Built }" $((peak / 1024))
  [ -n "$others" ] && echo "#  also built: $others"
  grep -E "warning|error" -A3 "$log" | head -30
  [ "$rc" -ne 0 ] && tail -40 "$log"
  rm -f "$log"
done
