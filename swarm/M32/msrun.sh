#!/usr/bin/env bash
# msolve from the plain shell (copy of swarm/M27/msrun.sh; cores 6-9, 4 threads, 2 GB default) (NOT under `swarm/sw run`: its ulimit -v makes msolve crash with rc -11), pinned to the
# lane's cores, with a timeout and an RSS watchdog.
# usage: msrun.sh <input.ms> [timeout s=600] [max RSS GB=3, or MB if > 64] [g=2] [threads=8] [cores=4-11]
#        extra msolve options through the environment variable MSOPTS (e.g. MSOPTS="-m 3000 -u 20 -l 44")
in=$1; to=${2:-600}; maxgb=${3:-2}; g=${4:-2}; th=${5:-4}; cores=${6:-6-9}
if [ "$maxgb" -gt 64 ]; then lim=$((maxgb * 1024)); lab="${maxgb} MB"; else lim=$((maxgb * 1024 * 1024)); lab="${maxgb} GB"; fi
out=$in.out
rm -f "$out"
t0=$(date +%s)
taskset -c "$cores" timeout -k 10 "$to" msolve -g "$g" -t "$th" $MSOPTS -f "$in" -o "$out" > /dev/null 2>&1 &
pid=$!
peak=0
while kill -0 $pid 2>/dev/null; do
  sleep 2
  mp=$(pgrep -P $pid | head -1)
  [ -z "$mp" ] && mp=$pid
  rss=$(ps -o rss= -p $mp 2>/dev/null | tr -d ' ')
  [ -z "$rss" ] && continue
  [ "$rss" -gt "$peak" ] && peak=$rss
  if [ "$rss" -gt "$lim" ]; then
    echo "msrun: RSS $((rss / 1024)) MB above ${lab}: killed"; kill $mp $pid 2>/dev/null; break
  fi
done
wait $pid; rc=$?
res="no output"
if [ -s "$out" ]; then
  if tr -d ' \n' < "$out" | grep -q '\[1\]:$'; then res="UNIT [1]"; else res="non-unit, $(grep -o 'length of basis: *[0-9]*' "$out" | head -1)"; fi
fi
echo "msrun: $(basename "$in"): rc $rc, $(( $(date +%s) - t0 )) s, peak RSS $((peak / 1024)) MB: $res"
