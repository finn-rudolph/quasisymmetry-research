#!/usr/bin/env bash
# msolve with RSS watchdog (2800 MB), cores 16-19. usage: msw.sh <in.ms> <timeout> [extra msolve opts...]
in=$1; to=$2; shift 2
out=$in.out; rm -f "$out"; lim=$((2800*1024)); t0=$(date +%s)
taskset -c 16-19 timeout -k 10 "$to" msolve -t 4 "$@" -f "$in" -o "$out" > /dev/null 2>&1 &
pid=$!; peak=0
while kill -0 $pid 2>/dev/null; do
  sleep 1
  mp=$(pgrep -P $pid | head -1); [ -z "$mp" ] && mp=$pid
  rss=$(ps -o rss= -p $mp 2>/dev/null | tr -d ' '); [ -z "$rss" ] && continue
  [ "$rss" -gt "$peak" ] && peak=$rss
  if [ "$rss" -gt "$lim" ]; then echo "   KILLED at RSS $((rss/1024)) MB"; kill $mp $pid 2>/dev/null; break; fi
done
wait $pid; rc=$?
res="no output"
if [ -s "$out" ]; then
  if tr -d ' \n' < "$out" | grep -q '\[1\]:$'; then res="UNIT [1]"; else res="non-unit, $(grep -o 'length of basis: *[0-9]*' "$out" | head -1)"; fi
fi
echo "   $(basename $in): rc $rc, $(( $(date +%s) - t0 )) s, peak RSS $((peak/1024)) MB: $res"
