#!/usr/bin/env bash
# From the checkout root. The observer is separate to avoid imposing the
# Python wrapper's virtual-memory limit on Lean.
set -eu
mode=${1:?choose stock or a scratch file stem}
d=lean-pressure/scratch/X230
mkdir -p "$d"
export SW_MEM_GB=5 SW_TIMEOUT=1800
if [[ $mode == stock ]]; then
  args=(check.sh)
elif [[ $mode == pilot ]]; then
  args=(lake env lean "scratch/X230/$mode.lean")
else
  # As with check.sh, acquire the audit lock *after* the wrapper's slot.
  # The lock wait counts against our timeout here. Keep all Lean arguments.
  export SW_TIMEOUT=3600
  args=(lake env flock --exclusive ../swarm/.state/pressure-check.lock lean "scratch/X230/$mode.lean")
fi
date +'%F %T %Z' > "$d/$mode.time"
/usr/bin/time -a -o "$d/$mode.time" -f 'wall=%e user=%U sys=%S maxrssKiB=%M majflt=%F inputs=%I exit=%x' \
    swarm/sw lean-pressure X230 "${args[@]}" > "$d/$mode.log" 2>&1 &
job=$!
monitor=0
if [[ $mode == stock ]]; then
  SW_TIMEOUT=3300 swarm/sw run X230 swarm/X230/scope.py "$job" > "$d/scope.csv" || monitor=$?
else
  SW_TIMEOUT=3600 swarm/sw run X230 swarm/X230/observe.py "$job" > "$d/$mode.csv" || monitor=$?
fi
rc=0
wait "$job" || rc=$?
date +'%F %T %Z' >> "$d/$mode.time"
cat "$d/$mode.time"
tail -6 "$d/$mode.log"
if [[ $rc != 0 ]]; then exit "$rc"; fi
exit "$monitor"
