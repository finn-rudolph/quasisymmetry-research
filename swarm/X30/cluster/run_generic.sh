#!/usr/bin/env bash
set -euo pipefail
if [[ -z "${SLURM_JOB_ID:-}" ]]; then
  printf '%s\n' 'This prepared job requires an allocated SLURM node.' >&2
  exit 2
fi
test -f swarm/X30/runs/resume_generic_full_safe32003.ms
mkdir -p swarm/X30/cluster/runs
x30_threads="${SLURM_CPUS_PER_TASK:-6}"
x30_prefix="swarm/X30/cluster/runs/generic_${SLURM_JOB_ID}"
ulimit -c 0
ulimit -f 1800
set +e
timeout 10800 msolve \
  -f swarm/X30/runs/resume_generic_full_safe32003.ms \
  -o "${x30_prefix}.answer.txt" -t "$x30_threads" -v 2 -g 1 \
  > "${x30_prefix}.txt" 2>&1
x30_status=$?
set -e
printf 'exit_code=%s\nthreads=%s\ninput=%s\n' \
  "$x30_status" "$x30_threads" \
  'swarm/X30/runs/resume_generic_full_safe32003.ms' \
  > "${x30_prefix}.status.txt"
exit "$x30_status"
