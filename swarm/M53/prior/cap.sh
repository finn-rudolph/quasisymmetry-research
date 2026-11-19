#!/bin/bash
# usage: cap.sh SECONDS CORE cmd...   (kills the job by PID if RSS > 1.9 GB or time exceeded; prints peak)
T=$1; C=$2; shift 2
ulimit -v 4000000
taskset -c $C "$@" &
P=$!
peak=0; s=0
while kill -0 $P 2>/dev/null; do
  r=$(awk '/VmRSS/{print $2}' /proc/$P/status 2>/dev/null); r=${r:-0}
  [ "$r" -gt "$peak" ] && peak=$r
  if [ "$r" -gt 1900000 ]; then kill $P; echo "KILLED rss $r"; fi
  if [ "$s" -ge "$T" ]; then kill $P; echo "KILLED time $s"; fi
  sleep 1; s=$((s+1))
done
wait $P; echo "rc=$? elapsed~${s}s peakRSS=${peak}KiB"
