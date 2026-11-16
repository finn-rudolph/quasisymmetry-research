#!/usr/bin/env bash
# msolve from the plain shell (no ulimit -v: msolve fails under it), pinned, with a timeout and an RSS watchdog.
# usage: msrun.sh <input.ms> <cores> <threads> <timeout s> <max RSS GB> [g]
in=$1; cores=${2:-16-19}; th=${3:-4}; to=${4:-600}; maxgb=${5:-4}; g=${6:-2}
out=$in.out
rm -f "$out"
taskset -c "$cores" timeout "$to" msolve -g "$g" -t "$th" -f "$in" -o "$out" &
pid=$!
t0=$(date +%s)
peak=0
while kill -0 $pid 2>/dev/null; do
  sleep 5
  mp=$(pgrep -P $pid msolve | head -1)
  [ -z "$mp" ] && mp=$pid
  rss=$(ps -o rss= -p $mp 2>/dev/null | tr -d ' ')
  [ -z "$rss" ] && continue
  [ "$rss" -gt "$peak" ] && peak=$rss
  if [ "$rss" -gt $((maxgb * 1024 * 1024)) ]; then
    echo "msrun: RSS $((rss / 1024)) MB above ${maxgb} GB: killed"; kill $mp $pid 2>/dev/null; break
  fi
done
wait $pid; rc=$?
echo "msrun: $in rc $rc, $(( $(date +%s) - t0 )) s, peak RSS $((peak / 1024)) MB"
if [ -s "$out" ]; then sed -n '6,8p' "$out" | cut -c1-200; else echo "msrun: no output"; fi
