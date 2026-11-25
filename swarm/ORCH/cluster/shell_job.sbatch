#!/bin/bash
#SBATCH -N 1
#SBATCH --exclude=node1305,node4802,node4803,node4100-c1,node5702-c1,node5800-c1
# Orchestrator: run a shell command line on a compute node with the conda env "qs" (python-flint, sympy, numpy,
# Singular) and the node's msolve build on PATH. Usage, from the root of a checkout of branch swarm:
#   sbatch -p mit_preemptable -c 1 --mem=64G -t 03:30:00 -J <name> -o <out> swarm/ORCH/cluster/shell_job.sbatch <lane> '<cmd>'
set -u
LANE=$1; shift
source /etc/profile.d/modules.sh 2>/dev/null || true
module load miniforge >/dev/null 2>&1
eval "$(conda shell.bash hook)"; conda activate qs
PREFIX=${MSOLVE_PREFIX:-$HOME/opt}
if grep -q AuthenticAMD /proc/cpuinfo && grep -q avx512f /proc/cpuinfo; then B=znver4
elif grep -q GenuineIntel /proc/cpuinfo && grep -q avx512ifma /proc/cpuinfo && grep -q amx_tile /proc/cpuinfo; then B=spr
else B=v3; fi
export PATH=$PREFIX/msolve-0.11.0-$B/bin:$PATH
export PYTHONPATH=$PWD/swarm/$LANE:$PWD PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=${SLURM_CPUS_PER_TASK:-1}
# a preempted job restarts with whatever the checkout holds then: log the commit at every start (M81/ARCS check, 11-24)
echo "host $(hostname) job ${SLURM_JOB_ID:-none} restart ${SLURM_RESTART_COUNT:-0} start $(date -Is) checkout $(git rev-parse --short HEAD 2>/dev/null || echo none)$(git diff --quiet HEAD 2>/dev/null || echo +dirty): $*"
bash -c "$*"; rc=$?
echo "rc=$rc end $(date -Is)"
exit $rc   # ORCH 18 Nov: propagate the exit status, so that a failed command makes the job FAILED (afternotok fires)
