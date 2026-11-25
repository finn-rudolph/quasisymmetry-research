#!/bin/bash
# Last updated 2026-11-25 11:41 by the orchestrator (Claude Opus 5.5)
# Cancel cluster jobs (orchestrator only; rules/CLUSTER.md). Usage, from anywhere in the checkout:
#   swarm/ORCH/cancel.sh <job ID> [<job ID> ...]
# Job IDs are numeric (an array task: 123_4). Prints the jobs still queued or running (name, state, time), cancels
# them, prints their final state (sacct) and appends one line per job to swarm/.state/cancel.log (git-ignored).
# scancel only reaches the user's own jobs. It writes no JOBS.md row: draft the OUT rows with cluster_out.py.
# Cancel only on the user's go or a lane's request for its own jobs (rules/ORCH.md); the user allowed this script
# in .claude/settings.local.json so that such a cancel needs no prompt.
# Exit: 0 done, 64 bad arguments, 75 ssh failed (a new login needs Duo: ask the user for `! ssh engaging true`).
set -eu
[ $# -ge 1 ] || { echo "usage: swarm/ORCH/cancel.sh <job ID> [<job ID> ...]" >&2; exit 64; }
for j in "$@"; do
  [[ $j =~ ^[0-9]+(_[0-9]+)?$ ]] || { echo "cancel.sh: not a job ID: '$j'" >&2; exit 64; }
done
ids=$(IFS=,; echo "$*")
root=$(cd "$(dirname "$0")/../.." && pwd)
out=$(timeout 90 ssh -o BatchMode=yes engaging \
  "echo '--- before (queued or running)'; squeue -h -j $ids -o '%i %j %T %M' 2>/dev/null || true; \
   scancel $*; sleep 3; echo '--- after'; sacct -X -n -j $ids -o JobID,JobName%28,State,Elapsed") || {
  echo "cancel.sh: ssh or scancel failed (a new login needs Duo: ask the user for '! ssh engaging true')" >&2
  exit 75
}
echo "$out"
ts=$(date '+%Y-%m-%d %H:%M')
mkdir -p "$root/swarm/.state"
echo "$out" | awk -v ts="$ts" '/^--- after/ {f = 1; next} f && NF {print ts, $0}' >> "$root/swarm/.state/cancel.log"
