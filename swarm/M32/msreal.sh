#!/usr/bin/env bash
# msolve real-root isolation over Q from the plain shell, pinned to cores 6-9, with timeout and RSS watchdog (2 GB).
# usage: msreal.sh <input.ms> [timeout s=600] [precision bits=64] [max RSS MB=2000]
in=$1; to=${2:-600}; prec=${3:-64}; lim=$(( ${4:-2000} * 1024 ))
out=$in.real
rm -f "$out"
t0=$(date +%s)
taskset -c 6-9 timeout -k 10 "$to" msolve -t 4 -p "$prec" -f "$in" -o "$out" > /dev/null 2>&1 &
pid=$!
peak=0
while kill -0 $pid 2>/dev/null; do
  sleep 1
  mp=$(pgrep -P $pid | head -1); [ -z "$mp" ] && mp=$pid
  rss=$(ps -o rss= -p $mp 2>/dev/null | tr -d ' '); [ -z "$rss" ] && continue
  [ "$rss" -gt "$peak" ] && peak=$rss
  if [ "$rss" -gt "$lim" ]; then echo "msreal: RSS above limit: killed"; kill $mp $pid 2>/dev/null; break; fi
done
wait $pid; rc=$?
echo "msreal: $(basename "$in"): rc $rc, $(( $(date +%s) - t0 )) s, peak RSS $((peak / 1024)) MB, output $(wc -c < "$out" 2>/dev/null) bytes"
