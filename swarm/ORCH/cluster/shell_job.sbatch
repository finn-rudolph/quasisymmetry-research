#!/bin/bash
#SBATCH -N 1
#SBATCH --exclude=node1305,node4802,node4803,node4100-c1,node5702-c1,node5800-c1,node2629,node2016,node2008,node2009
# Orchestrator: run a shell command line on a compute node with the conda env "qs" (python-flint, sympy, numpy,
# Singular) and the node's msolve master build on PATH (only a build that passed the master suite, qslib.msolve).
# Usage, from the root of a checkout of branch swarm:
#   sbatch -p mit_preemptable -c 1 --mem=64G -t 03:30:00 -J <name> -o <out> swarm/ORCH/cluster/shell_job.sbatch <lane> '<cmd>'
set -u
# no core dumps: a crashed 760G msolve wrote a 727 GB core into the worktree, filled the 1 TB scratch quota and made
# every job writing there fail (ORCH, 30 Nov)
ulimit -c 0
LANE=$1; shift
source /etc/profile.d/modules.sh 2>/dev/null || true
module load miniforge >/dev/null 2>&1
eval "$(conda shell.bash hook)"; conda activate qs
export PYTHONPATH=$PWD/swarm/$LANE:$PWD PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=${SLURM_CPUS_PER_TASK:-1}
# idle OpenMP threads sleep: with the default (active) policy master at 16 threads spent 84 % of a run spinning in the
# pair update on an AMD v3 node (M88/W11H3T, 11-25); the caller's setting wins.
# But code with many short parallel regions is 5-50x slower under PASSIVE (M135, 2 Dec: the per-row sweeps of the old
# dixon_abcd.c copies of M120/M122/M124 and M123's dixon_wide.c). M135's maccert.py sets ACTIVE for its own C child;
# for any other lifting job put `export OMP_WAIT_POLICY=ACTIVE;` at the start of the command.
export OMP_WAIT_POLICY=${OMP_WAIT_POLICY:-PASSIVE}
# msolve: this node's master build, on PATH only if it has passed the master suite (qslib.msolve decides: the build of
# this CPU type, ~/opt/msolve-master-<cpu>, admitted by its fingerprint in qslib/msolve_passes.jsonl; M91, 11-25).
# Without an admitted build no msolve is put on PATH, and qslib.msolve refuses to run one (BuildError).
if MS=$(python -B -m qslib.msolve which 2>/dev/null); then export PATH=$(dirname "$MS"):$PATH; MSL="msolve: $(python -B -m qslib.msolve version | head -1)"
else MSL="msolve: none admitted on this node, not on PATH ($(python -B -m qslib.msolve which 2>&1 | tail -1 | cut -c1-300))"; fi
# a preempted job restarts with whatever the checkout holds then: log the commit at every start (M81/ARCS check, 11-24)
echo "host $(hostname) job ${SLURM_JOB_ID:-none} restart ${SLURM_RESTART_COUNT:-0} start $(date -Is) checkout $(git rev-parse --short HEAD 2>/dev/null || echo none)$(git diff --quiet HEAD 2>/dev/null || echo +dirty): $*"
echo "$MSL (OMP_WAIT_POLICY=$OMP_WAIT_POLICY)"
# bad nodes name themselves: CPUs on memoryless NUMA nodes, two threads per core (pin_layout.py; ORCH, 4 Dec)
[ -f swarm/ORCH/cluster/pin_layout.py ] && python -B swarm/ORCH/cluster/pin_layout.py --quiet >/dev/null
bash -c "$*"; rc=$?
echo "rc=$rc end $(date -Is)"
exit $rc   # ORCH 18 Nov: propagate the exit status, so that a failed command makes the job FAILED (afternotok fires)
