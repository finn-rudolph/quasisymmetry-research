# Last updated 2026-12-04 by the orchestrator (Claude Opus 5.5)
# Pin one worker per CPU in jobs that run many single-threaded processes (censuses under xargs -P).
# Why: on a node whose NUMA nodes partly lack memory, Linux's numa_balancing moves unpinned processes onto the few CPUs
# near their memory and leaves the rest idle (M141/C17b on node2016, 4 Dec: 17 of 32 CPUs busy, 3x slower). Pinned
# processes cannot be moved. Pinning changes no result. It does not cure remote memory (exclude such nodes: the
# warning below names them) nor two workers per core (sbatch --hint=nomultithread).
# Use, in a job script run from the repository root (bash):
#   . swarm/ORCH/cluster/pin.sh      # exports PIN_CPUS; writes the node's layout and any warning to the job log
#   ... | xargs -P "$NPROC" --process-slot-var=PIN_SLOT -L 1 swarm/ORCH/cluster/pin_run.sh <command> [args]
# pin_run.sh runs <command> on the CPU of its xargs slot (slot i -> the i-th CPU of PIN_CPUS: first threads of
# distinct cores first). Without taskset or a layout it runs the command unpinned. GNU xargs >= 4.6 (the cluster's).
PIN_CPUS=$( { "${PYTHON:-python}" -B "$(dirname "${BASH_SOURCE[0]}")/pin_layout.py" 2>&1 1>&3 | sed 's/^/pin: /' >&2; } 3>&1 )
if [ -n "$PIN_CPUS" ] && command -v taskset >/dev/null 2>&1 && taskset -c "${PIN_CPUS%% *}" true 2>/dev/null; then
  echo "pin: workers pinned, slot order $PIN_CPUS" >&2
else
  echo "pin: no pinning (taskset or the layout unavailable); workers run unpinned" >&2
  PIN_CPUS=
fi
export PIN_CPUS
