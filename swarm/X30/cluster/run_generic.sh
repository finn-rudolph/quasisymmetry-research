#!/usr/bin/env bash
set -euo pipefail
if [[ -z "${SLURM_JOB_ID:-}" ]]; then
  printf '%s\n' 'This prepared job requires an allocated SLURM node.' >&2
  exit 2
fi
case "${1:-original}" in
  original)
    x30_mode=original
    x30_input=swarm/X30/runs/resume_generic_full_safe32003.ms
    ;;
  module)
    x30_mode=module
    x30_input=swarm/X30/runs/resume_generic_minors_safe32003.ms
    ;;
  reduced)
    x30_mode=reduced
    x30_input=swarm/X30/runs/resume_generic_reduced_safe32003.ms
    ;;
  *) printf '%s\n' 'Usage: run_generic.sh [original|module|reduced]' >&2; exit 2 ;;
esac
test -f "$x30_input"
mkdir -p swarm/X30/cluster/runs
x30_threads="${SLURM_CPUS_PER_TASK:-6}"
x30_prefix="swarm/X30/cluster/runs/generic_${x30_mode}_${SLURM_JOB_ID}"
ulimit -c 0
ulimit -f 1800
set +e
timeout 10800 msolve \
  -f "$x30_input" \
  -o "${x30_prefix}.answer.txt" -t "$x30_threads" -v 2 -g 1 \
  > "${x30_prefix}.txt" 2>&1
x30_status=$?
set -e
printf 'exit_code=%s\nthreads=%s\ninput=%s\n' \
  "$x30_status" "$x30_threads" \
  "$x30_input" \
  > "${x30_prefix}.status.txt"
exit "$x30_status"
