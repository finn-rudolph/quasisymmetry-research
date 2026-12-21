#!/bin/bash
#SBATCH -N 1
#SBATCH --exclude=node1305,node4802,node4803,node4100-c1,node5702-c1,node5800-c1,node2629,node2016,node2008,node2009
# Orchestrator: run a lane's Singular certificate script (exact over Q) and then the lane's own verifier.
# Usage, from the root of a checkout of branch swarm:
#   sbatch -p mit_preemptable -c 2 --mem=200G -t 20:00:00 -J <name> -o <out> swarm/ORCH/cluster/singular_cert.sbatch \
#       <lane> <file.sing> <timeout_s> <verifier.py> [verifier args...]
# The Singular output goes to <file without .sing>.out next to the input (where the lane's verifier expects it).
set -u
LANE=$1; SING=$2; LIM=$3; shift 3
source /etc/profile.d/modules.sh 2>/dev/null || true
module load miniforge >/dev/null 2>&1
eval "$(conda shell.bash hook)"; conda activate qs
export PYTHONPATH=$PWD/swarm/$LANE:$PWD PYTHONDONTWRITEBYTECODE=1
OUTF=${SING%.sing}.out
echo "host $(hostname) start $(date -Is) job ${SLURM_JOB_ID:-none}: Singular $SING (timeout $LIM s)"
/usr/bin/time -v -o "$OUTF.time" timeout "$LIM" Singular -q "$SING" > "$OUTF" 2>&1
rc=$?; echo "singular rc=$rc end $(date -Is) size $(stat -c %s "$OUTF")"; grep -E 'Maximum resident|Elapsed' "$OUTF.time"
if [ $rc -eq 0 ]; then python "$@"; rc=$?; echo "verifier rc=$rc"; fi
exit $rc   # Singular's status, else the verifier's: afternotok fires on a failure (rules cleanup 11-24)
