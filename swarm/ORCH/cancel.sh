#!/bin/bash
# Last updated 2026-11-25 12:04 by the orchestrator (Claude Opus 5.5)
# Cancel, requeue or deprioritise cluster jobs (orchestrator only; when: rules/CLUSTER.md, Submitting). Usage, from
# anywhere in the checkout:
#   swarm/ORCH/cancel.sh <job ID> [...]              scancel
#   swarm/ORCH/cancel.sh --requeue <job ID> [...]    scontrol requeue (a job without checkpoints restarts from scratch)
#   swarm/ORCH/cancel.sh --nice <n> <job ID> [...]   scontrol update Nice=<n> (users can only raise it: lower priority)
# Job IDs are numeric (an array task: 123_4). Prints the jobs' state before (squeue) and after (sacct; for --nice,
# squeue with the nice value), and appends one line per job and action to swarm/.state/cancel.log (git-ignored).
# Only the user's own jobs are reached. It writes no JOBS.md row: a cancel gets its OUT row with cluster_out.py, a
# requeue or a new nice value a NOTE row. The user allowed this script in .claude/settings.local.json.
# Exit: 0 done, 64 bad arguments, 75 ssh or the slurm command failed (a new login needs Duo: ask the user for
# `! ssh engaging true`).
set -eu
usage() { echo "usage: swarm/ORCH/cancel.sh [--requeue | --nice <n>] <job ID> [<job ID> ...]" >&2; exit 64; }
action=cancel; nice=
case "${1:-}" in
  --requeue) action=requeue; shift ;;
  --nice) action=nice; nice=${2:-}; [[ $nice =~ ^[0-9]+$ ]] || usage; shift 2 ;;
  -*) usage ;;
esac
[ $# -ge 1 ] || usage
for j in "$@"; do
  [[ $j =~ ^[0-9]+(_[0-9]+)?$ ]] || { echo "cancel.sh: not a job ID: '$j'" >&2; exit 64; }
done
ids=$(IFS=,; echo "$*")
case $action in
  cancel)  cmd="scancel $*"; after="sacct -X -n -j $ids -o JobID,JobName%28,State,Elapsed" ;;
  requeue) cmd="scontrol requeue $ids"; after="squeue -h -j $ids -o '%i %j %T %M %R'" ;;
  nice)    cmd="for j in $*; do scontrol update JobId=\$j Nice=$nice; done"; after="squeue -h -j $ids -o '%i %j %T %M nice=%y'" ;;
esac
root=$(cd "$(dirname "$0")/../.." && pwd)
out=$(timeout 90 ssh -o BatchMode=yes engaging \
  "echo '--- before (queued or running)'; squeue -h -j $ids -o '%i %j %T %M' 2>/dev/null || true; \
   $cmd; rc=\$?; sleep 3; echo \"--- after $action (slurm rc \$rc)\"; $after") || {
  echo "cancel.sh: ssh or '$action' failed (a new login needs Duo: ask the user for '! ssh engaging true')" >&2
  exit 75
}
echo "$out"
fail=0; grep -q '^--- after .*(slurm rc 0)' <<< "$out" || fail=1
ts=$(date '+%Y-%m-%d %H:%M')
mkdir -p "$root/swarm/.state"
echo "$out" | awk -v ts="$ts" -v a="$action$nice" -v ok="$([ $fail = 0 ] && echo ok || echo FAILED)" \
  '/^--- after/ {f = 1; next} f && NF {print ts, a, ok, $0}' >> "$root/swarm/.state/cancel.log"
[ $fail = 0 ] || { echo "cancel.sh: slurm refused '$action' (see its message above)" >&2; exit 75; }
