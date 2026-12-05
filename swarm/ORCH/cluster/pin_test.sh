#!/bin/bash
# Last updated 2026-12-04 by the orchestrator (Claude Opus 5.5)
# Test of pin.sh on a compute node: the layout, then N pinned busy workers of S seconds each; every worker prints its
# CPU and its CPU seconds (about S each when no two share a CPU or a core). Usage (repository root, inside a job):
#   bash swarm/ORCH/cluster/pin_test.sh [N=$SLURM_CPUS_PER_TASK] [S=10]
N=${1:-${SLURM_CPUS_PER_TASK:-4}}; S=${2:-10}
. swarm/ORCH/cluster/pin.sh
export S
seq 1 "$N" | xargs -P "$N" --process-slot-var=PIN_SLOT -L 1 swarm/ORCH/cluster/pin_run.sh "${PYTHON:-python}" -B -c '
import os, sys, time
S = float(os.environ["S"]); t = time.time(); c = time.process_time(); x = 0
while time.time() - t < S:
    x += 1
print("worker %s cpu %s cpu-seconds %.1f" % (sys.argv[1], ",".join(map(str, sorted(os.sched_getaffinity(0)))), time.process_time() - c))
' | sort -k2 -n | awk '{ print } { s += $6; n++ } END { printf "pin_test: %d workers, mean %.2f cpu-seconds of '"$S"'\n", n, s / n }'
