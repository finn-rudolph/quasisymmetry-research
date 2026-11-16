#!/usr/bin/env bash
# msolve from the plain shell (NOT under `swarm/sw run`: its ulimit -v makes msolve crash with rc -11), pinned to the
# lane's cores, with a timeout and an RSS watchdog.
# usage: msrun.sh <input.ms> [timeout s=600] [max RSS GB=3] [g=2] [threads=8] [cores=4-11]
in=$1; to=${2:-600}; maxgb=${3:-3}; g=${4:-2}; th=${5:-8}; cores=${6:-4-11}
out=$in.out
rm -f "$out"
t0=$(date +%s)
taskset -c "$cores" timeout -k 10 "$to" msolve -g "$g" -t "$th" -f "$in" -o "$out" > /dev/null 2>&1 &
pid=$!
peak=0
while kill -0 $pid 2>/dev/null; do
  sleep 2
  mp=$(pgrep -P $pid | head -1)
  [ -z "$mp" ] && mp=$pid
  rss=$(ps -o rss= -p $mp 2>/dev/null | tr -d ' ')
  [ -z "$rss" ] && continue
  [ "$rss" -gt "$peak" ] && peak=$rss
  if [ "$rss" -gt $((maxgb * 1024 * 1024)) ]; then
    echo "msrun: RSS $((rss / 1024)) MB above ${maxgb} GB: killed"; kill $mp $pid 2>/dev/null; break
  fi
done
wait $pid; rc=$?
res="no output"
if [ -s "$out" ]; then
  if tr -d ' \n' < "$out" | grep -q '\[1\]:$'; then res="UNIT [1]"; else res="non-unit, $(grep -o 'length of basis: *[0-9]*' "$out" | head -1)"; fi
fi
echo "msrun: $(basename "$in"): rc $rc, $(( $(date +%s) - t0 )) s, peak RSS $((peak / 1024)) MB: $res"
