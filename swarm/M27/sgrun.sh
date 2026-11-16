#!/usr/bin/env bash
# Singular from the plain shell, pinned to the lane's cores, with a timeout and an RSS watchdog (limit in MB).
# usage: sgrun.sh <input.sing> [timeout s=600] [max RSS MB=700] [cores=4-11]      output: <input>.out
in=$1; to=${2:-600}; maxmb=${3:-700}; cores=${4:-4-11}
out=$in.out
rm -f "$out"
t0=$(date +%s)
taskset -c "$cores" timeout -k 10 "$to" Singular -q "$in" > "$out" 2>&1 &
pid=$!
peak=0
while kill -0 $pid 2>/dev/null; do
  sleep 2
  mp=$(pgrep -P $pid | head -1)
  [ -z "$mp" ] && mp=$pid
  rss=$(ps -o rss= -p $mp 2>/dev/null | tr -d ' ')
  [ -z "$rss" ] && continue
  [ "$rss" -gt "$peak" ] && peak=$rss
  if [ "$rss" -gt $((maxmb * 1024)) ]; then
    echo "sgrun: RSS $((rss / 1024)) MB above ${maxmb} MB: killed"; kill -9 $mp 2>/dev/null; kill $pid 2>/dev/null; break
  fi
done
wait $pid; rc=$?
echo "sgrun: $(basename "$in"): rc $rc, $(( $(date +%s) - t0 )) s, peak RSS $((peak / 1024)) MB: $(tr '\n' ' ' < "$out" | cut -c1-200)"
