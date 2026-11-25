#!/bin/bash
#SBATCH -N 1
#SBATCH --exclude=node1305,node4802,node4803,node4100-c1,node5702-c1,node5800-c1
#SBATCH --requeue
# Orchestrator: run one msolve input on MIT Engaging (exact linear algebra, -l 2 default).
# Usage, from the root of a checkout of branch swarm:
#   sbatch -p mit_preemptable -c 16 --mem=96G -t 12:00:00 -J <name> -o <outdir>/<tag>.slurm.out \
#       swarm/ORCH/cluster/msolve_job.sbatch <input.ms> <outdir> <tag> [timeout_s]
# Env: G=1 (leading ideal, default) or G=2 (reduced basis); MSOLVE_EXTRA (e.g. "-e 8" for an elimination order); MSOLVE_PREFIX (default $HOME/opt, holding the
# msolve-0.11.0-{znver4,spr,v3} installs built by the K1 lane against the conda env "qs").
# Inputs must be fully expanded with every coefficient reduced mod p (msolve misreads coefficients >= 2^63).
set -u
IN=$1; OUT=$2; TAG=$3; LIMIT=${4:-0}
source /etc/profile.d/modules.sh 2>/dev/null || true
module load miniforge >/dev/null 2>&1
eval "$(conda shell.bash hook)"; conda activate qs
PREFIX=${MSOLVE_PREFIX:-$HOME/opt}
if grep -q AuthenticAMD /proc/cpuinfo && grep -q avx512f /proc/cpuinfo; then B=znver4
elif grep -q GenuineIntel /proc/cpuinfo && grep -q avx512ifma /proc/cpuinfo && grep -q amx_tile /proc/cpuinfo; then B=spr
else B=v3; fi
MSOLVE=$PREFIX/msolve-0.11.0-$B/bin/msolve
T=${SLURM_CPUS_PER_TASK:-8}
mkdir -p "$OUT"
echo "host $(hostname) cpu:$(grep -m1 'model name' /proc/cpuinfo | cut -d: -f2) ncpu=$(nproc) build=$B"
echo "job ${SLURM_JOB_ID:-none} partition ${SLURM_JOB_PARTITION:-none} cpus $T mem ${SLURM_MEM_PER_NODE:-?}MB start $(date -Is) restart ${SLURM_RESTART_COUNT:-0}"
sha256sum "$IN"; head -2 "$IN" | cut -c1-300
TO=""; [ "$LIMIT" -gt 0 ] && TO="timeout $LIMIT"
echo "cmd: $MSOLVE -f $IN -o $OUT/$TAG.answer -g ${G:-1} -t $T -v 2 ${MSOLVE_EXTRA:-} (timeout ${LIMIT}s)"
/usr/bin/time -v -o "$OUT/$TAG.time" $TO "$MSOLVE" -f "$IN" -o "$OUT/$TAG.answer" -g "${G:-1}" -t "$T" -v 2 ${MSOLVE_EXTRA:-} > "$OUT/$TAG.log" 2>&1
rc=$?
echo "rc=$rc end $(date -Is)"
grep -E 'Maximum resident|Elapsed' "$OUT/$TAG.time" || true
tail -3 "$OUT/$TAG.log"
if [ -s "$OUT/$TAG.answer" ]; then grep -v '^#' "$OUT/$TAG.answer" | head -c 600; echo; else echo "no answer file"; fi
exit $rc   # the command's status, so that afternotok fires on a failure (rules cleanup 11-24)
