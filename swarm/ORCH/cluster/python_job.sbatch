#!/bin/bash
#SBATCH -N 1
#SBATCH --exclude=node1305,node4802,node4803,node4100-c1,node5702-c1,node5800-c1
# Orchestrator: run a lane's Python command on a compute node with the conda env "qs" and the node's msolve build on
# PATH (as `msolve`). Usage, from the root of a checkout of branch swarm:
#   sbatch -p mit_preemptable -c 16 --mem=192G -t 06:00:00 -J <name> -o <out> swarm/ORCH/cluster/python_job.sbatch \
#       <lane> <script.py> [args...]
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
export PYTHONPATH=$PWD/swarm/$LANE:$PWD PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=${SLURM_CPUS_PER_TASK:-4}
echo "host $(hostname) build=$B job ${SLURM_JOB_ID:-none} cpus ${SLURM_CPUS_PER_TASK:-?} mem ${SLURM_MEM_PER_NODE:-?}MB start $(date -Is): python -B $*"
/usr/bin/time -v -o "${SLURM_JOB_NAME:-job}.${SLURM_JOB_ID:-x}.time" python -B "$@"
rc=$?; echo "rc=$rc end $(date -Is)"; grep -E 'Maximum resident|Elapsed' "${SLURM_JOB_NAME:-job}.${SLURM_JOB_ID:-x}.time"
exit $rc   # the command's status, so that afternotok fires on a failure (rules cleanup 11-24)
