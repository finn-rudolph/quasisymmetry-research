#!/usr/bin/env bash
# msolve from the plain shell (not under `swarm/sw run`: ulimit -v makes msolve crash), pinned to M34's cores 10-12,
# with a timeout and an RSS watchdog (default 2 GB).   usage: msrun.sh <input.ms> [timeout s=600] [max RSS MB=2000] [g=2]
in=$1; to=${2:-600}; lim=$(( ${3:-2000} * 1024 )); g=${4:-2}
out=$in.out
rm -f "$out"
t0=$(date +%s)
taskset -c 10-12 timeout -k 10 "$to" msolve -g "$g" -t 3 $MSOPTS -f "$in" -o "$out" > /dev/null 2>&1 &
pid=$!
peak=0
while kill -0 $pid 2>/dev/null; do
  sleep 1
  mp=$(pgrep -P $pid | head -1)
  [ -z "$mp" ] && mp=$pid
  rss=$(ps -o rss= -p $mp 2>/dev/null | tr -d ' ')
  [ -z "$rss" ] && continue
  [ "$rss" -gt "$peak" ] && peak=$rss
  if [ "$rss" -gt "$lim" ]; then
    echo "msrun: RSS $((rss / 1024)) MB above limit: killed"; kill $mp $pid 2>/dev/null; break
  fi
done
wait $pid; rc=$?
res="no output"
if [ -s "$out" ]; then
  if tr -d ' \n' < "$out" | grep -q '\[1\]:$'; then res="UNIT [1]"; else res="non-unit, $(grep -o 'length of basis: *[0-9]*' "$out" | head -1) lead $(grep -v '^#' "$out" | tr -d ' \n' | cut -c1-150)"; fi
fi
echo "msrun: $(basename "$in"): rc $rc, $(( $(date +%s) - t0 )) s, peak RSS $((peak / 1024)) MB: $res"
