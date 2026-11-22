#!/usr/bin/env bash
# Last updated 2026-11-21 20:58 by the referee of X40 (Claude Opus 5.5)
# Usage: msolve_watchdog.sh <log> <msolve arguments>: msolve on cores 4-7 with a 3 GB RSS watchdog and a 600 s
# timeout (msolve crashes under ulimit -v, K31).
log=$1; shift
start=$(date +%s.%N)
taskset -c 4-7 msolve "$@" > $log 2>&1 &
pid=$!
maxrss=0
for i in $(seq 1 1200); do
  if ! kill -0 $pid 2>/dev/null; then break; fi
  rss=$(awk '/VmRSS/ {print $2}' /proc/$pid/status 2>/dev/null || echo 0)
  [ -n "$rss" ] && [ "$rss" -gt "$maxrss" ] && maxrss=$rss
  if [ -n "$rss" ] && [ "$rss" -gt 3000000 ]; then kill $pid; echo "KILLED RSS $rss" >> $log; break; fi
  sleep 0.5
done
kill -0 $pid 2>/dev/null && { kill $pid; echo "KILLED TIMEOUT" >> $log; }
wait $pid; rc=$?
end=$(date +%s.%N)
echo "RC $rc WALL $(echo "$end - $start" | bc) MAXRSS_KB $maxrss" >> $log
