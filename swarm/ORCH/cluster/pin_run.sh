#!/bin/sh
# Last updated 2026-12-04 by the orchestrator (Claude Opus 5.5)
# Run "$@" pinned to the CPU of xargs slot $PIN_SLOT (the slot-th CPU of $PIN_CPUS, cyclically); see pin.sh.
if [ -n "${PIN_CPUS:-}" ] && [ -n "${PIN_SLOT:-}" ]; then
  cpu=$(echo "$PIN_CPUS" | awk -v s="$PIN_SLOT" '{ print $((s % NF) + 1) }')
  exec taskset -c "$cpu" "$@"
fi
exec "$@"
