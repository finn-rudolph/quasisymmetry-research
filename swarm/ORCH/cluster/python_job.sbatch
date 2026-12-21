#!/bin/bash
#SBATCH -N 1
#SBATCH --exclude=node1305,node4802,node4803,node4100-c1,node5702-c1,node5800-c1,node2629,node2016,node2008,node2009
# Orchestrator: run a lane's Python command on a compute node with the conda env "qs" and the node's msolve master
# build on PATH (as `msolve`; only a build that passed the master suite, qslib.msolve). Usage, from the root of a
# checkout of branch swarm:
#   sbatch -p mit_preemptable -c 16 --mem=192G -t 06:00:00 -J <name> -o <out> swarm/ORCH/cluster/python_job.sbatch \
#       <lane> <script.py> [args...]
set -u
LANE=$1; shift
source /etc/profile.d/modules.sh 2>/dev/null || true
module load miniforge >/dev/null 2>&1
eval "$(conda shell.bash hook)"; conda activate qs
export PYTHONPATH=$PWD/swarm/$LANE:$PWD PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=${SLURM_CPUS_PER_TASK:-4}
export OMP_WAIT_POLICY=${OMP_WAIT_POLICY:-PASSIVE}   # idle OpenMP threads sleep (as in shell_job.sbatch; M88/W11H3T)
# msolve: this node's master build, on PATH only if it has passed the master suite (as in shell_job.sbatch; M91, 11-25)
if MS=$(python -B -m qslib.msolve which 2>/dev/null); then export PATH=$(dirname "$MS"):$PATH; MSL="msolve: $(python -B -m qslib.msolve version | head -1)"
else MSL="msolve: none admitted on this node, not on PATH ($(python -B -m qslib.msolve which 2>&1 | tail -1 | cut -c1-300))"; fi
echo "host $(hostname) job ${SLURM_JOB_ID:-none} cpus ${SLURM_CPUS_PER_TASK:-?} mem ${SLURM_MEM_PER_NODE:-?}MB start $(date -Is): python -B $*"
echo "$MSL (OMP_WAIT_POLICY=$OMP_WAIT_POLICY)"
/usr/bin/time -v -o "${SLURM_JOB_NAME:-job}.${SLURM_JOB_ID:-x}.time" python -B "$@"
rc=$?; echo "rc=$rc end $(date -Is)"; grep -E 'Maximum resident|Elapsed' "${SLURM_JOB_NAME:-job}.${SLURM_JOB_ID:-x}.time"
exit $rc   # the command's status, so that afternotok fires on a failure (rules cleanup 11-24)
