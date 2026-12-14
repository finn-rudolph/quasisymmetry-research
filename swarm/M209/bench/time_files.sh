#!/usr/bin/env bash
# usage: swarm/M209/bench/time_files.sh <log> <file relative to lean-pressure>...
# Elaborates each file with `lake lean` (dependencies must be built) under the lane's caps and records
# wall, user, sys time and the peak RSS of the largest process (GNU time, RUSAGE_CHILDREN).
log=$1; shift
for f in "$@"; do
  out=$( { SW_CORES=${SW_CORES:-2-3} SW_TIMEOUT=${SW_TIMEOUT:-900} /usr/bin/time -f "TIME wall=%e user=%U sys=%S maxrss_kb=%M" \
      swarm/sw lean-pressure M209 lake lean "$f" ; } 2>&1 )
  rc=$?
  t=$(grep '^TIME' <<<"$out" | tail -1)
  err=$(grep -E 'error|killed|stopped' <<<"$out" | head -3 | tr '\n' ' ')
  echo "$(date +%H:%M:%S) $f rc=$rc $t $err" | tee -a "$log"
done
