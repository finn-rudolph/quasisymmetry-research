#!/bin/bash
# Orchestrator: run one command for several consecutive indices inside ONE Slurm array task, so that a campaign of many
# short index-tasks fits the per-user limit of 256 queued jobs (every array task counts). Array task k runs the indices
# k*PER .. k*PER+PER-1 (those <= MAX), appending each index as the last argument of the command, in order; it stops at
# the first failing index (exit status 1), so the remaining indices are rerun when the task is resubmitted (the command
# must skip completed work itself). Usage, through shell_job.sbatch from the root of a checkout:
#   sbatch --array=0-35 ... swarm/ORCH/cluster/shell_job.sbatch <lane> 'bash swarm/ORCH/cluster/index_wave.sh 5 177 <cmd...>'
set -u
PER=$1; MAX=$2; shift 2
k=${SLURM_ARRAY_TASK_ID:?index_wave.sh needs a Slurm array task}
first=$((k * PER)); last=$((first + PER - 1))
for i in $(seq "$first" "$last"); do
  [ "$i" -gt "$MAX" ] && break
  echo "index_wave: index $i start $(date -Is)"
  "$@" "$i" || { echo "index_wave: index $i FAILED (rc $?)"; exit 1; }
  echo "index_wave: index $i done $(date -Is)"
done
echo "index_wave: task $k done (indices $first..$((last < MAX ? last : MAX)))"
