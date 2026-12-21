#!/usr/bin/env bash
# M330: build lean-pressure modules one at a time (`swarm/sw lean-pressure M330 lake build MOD`, in import order) and
# sample the peak resident memory (VmHWM) of every `lean` process whose working directory is this worktree's
# lean-pressure/, every 0.1 s. Prints: module, rc, wall s, Lake's line, peak MB, and the CPU time (user + system, all
# threads) of those processes, summed. The sampling can miss at most the last 0.1 s of a process, so the peak and the
# CPU time are lower bounds. The CPU time depends much less on the machine's load than the wall time. An argument
# ending in .lean (relative to lean-pressure/) is run as `lake lean FILE` instead: elaborated and checked in full, no
# .olean written, so that a module that Lake considers up to date can be measured.
root=$(cd "$(dirname "$0")/../.." && pwd)
proj="$root/lean-pressure"
for mod in "$@"; do
  log=$(mktemp)
  t0=$(date +%s.%N)
  case $mod in *.lean) sub=(lean "$mod") ;; *) sub=(build "$mod") ;; esac
  SW_MEM_GB=${SW_MEM_GB:-4} "$root/swarm/sw" lean-pressure M330 lake "${sub[@]}" > "$log" 2>&1 &
  bpid=$!
  peak=0
  declare -A cpu=()
  while kill -0 "$bpid" 2>/dev/null; do
    for p in /proc/[0-9]*; do
      [ "$(cat "$p/comm" 2>/dev/null)" = lean ] || continue
      [ "$(readlink "$p/cwd" 2>/dev/null)" = "$proj" ] || continue
      h=$(awk '/VmHWM/ {print $2}' "$p/status" 2>/dev/null)
      [ -n "$h" ] && [ "$h" -gt "$peak" ] && peak=$h
      c=$(awk '{print $14 + $15}' "$p/stat" 2>/dev/null)
      [ -n "$c" ] && cpu[${p#/proc/}]=$c
    done
    sleep 0.1
  done
  wait "$bpid"; rc=$?
  t1=$(date +%s.%N)
  line=$(grep -E "Built $mod \(" "$log" | tail -1)
  others=$(grep -E "Built " "$log" | grep -v "Built $mod " | sed 's/.*Built //' | tr '\n' ' ')
  ticks=0; for c in "${cpu[@]}"; do ticks=$((ticks + c)); done
  printf '%s\trc=%s\twall=%.1fs\t%s\tpeak=%dMB\tcpu=%.1fs\n' "$mod" "$rc" "$(echo "$t1 - $t0" | bc)" "${line##*Built }" \
    $((peak / 1024)) "$(echo "$ticks / $(getconf CLK_TCK)" | bc -l)"
  unset cpu
  [ -n "$others" ] && echo "#  also built: $others"
  grep -E "warning|error" -A3 "$log" | head -30
  [ "$rc" -ne 0 ] && tail -40 "$log"
  rm -f "$log"
done
