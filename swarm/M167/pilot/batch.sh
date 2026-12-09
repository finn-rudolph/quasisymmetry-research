#!/usr/bin/env bash
# usage (repository root): swarm/M167/pilot/batch.sh timeout_s mem_gb name...   (runs sequentially; waits for memory)
t=$1; m=$2; shift 2
for f in "$@"; do
  for i in $(seq 1 60); do
    avail=$(awk '/MemAvailable/ {print int($2/1048576)}' /proc/meminfo)
    [ "$avail" -ge $((m + 1)) ] && break
    echo "waiting for memory: ${avail} GB available"; sleep 20
  done
  swarm/M167/pilot/run.sh "$f.lean" "$t" "$m" | grep -v "elaboration took 1[0-9][0-9]ms"
done
