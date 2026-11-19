#!/bin/bash
# usage: watch.sh MAXMB TIMEOUT_S logfile cmd...   runs cmd, kills its process group if RSS sum > MAXMB or time > TIMEOUT
max=$1; tmo=$2; log=$3; shift 3
setsid "$@" > "$log" 2>&1 &
pid=$!
echo "started $pid" >&2
t=0
while kill -0 $pid 2>/dev/null; do
  sleep 2; t=$((t+2))
  pids=$(pgrep -g $pid)
  rss=0; for q in $pids; do r=$(awk '/VmRSS/{print $2}' /proc/$q/status 2>/dev/null); rss=$((rss + ${r:-0})); done
  if [ $((rss/1024)) -gt $max ]; then echo "WATCHDOG: RSS $((rss/1024)) MB > $max, killing group $pid at ${t}s" >> "$log"; kill -9 -$pid; break; fi
  if [ $t -gt $tmo ]; then echo "WATCHDOG: timeout ${t}s, killing group $pid" >> "$log"; kill -9 -$pid; break; fi
done
wait $pid 2>/dev/null
echo "exit $? after ${t}s" >> "$log"
