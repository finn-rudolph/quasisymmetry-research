#!/bin/bash
#SBATCH -N 1
#SBATCH --exclude=node1305,node4802,node4803,node4100-c1,node5702-c1,node5800-c1,node2629,node2016,node2008,node2009
#SBATCH --requeue
# Orchestrator: run one msolve input on MIT Engaging (exact linear algebra, -l 2 default).
# Usage, from the root of a checkout of branch swarm:
#   sbatch -p mit_preemptable -c 16 --mem=96G -t 12:00:00 -J <name> -o <outdir>/<tag>.slurm.out \
#       swarm/ORCH/cluster/msolve_job.sbatch <input.ms> <outdir> <tag> [timeout_s]
# Env: G=1 (leading ideal, default) or G=2 (reduced basis); MSOLVE_EXTRA (e.g. "-e 8" for an elimination order; with
# master give --elim-drl explicitly, "--elim-drl 0" is 0.11.0's computation); MSOLVE_VER=master (default: the node's
# master build ~/opt/msolve-master-<cpu>, run only if it has passed the master suite: `python -m qslib.msolve which`,
# exit 5 otherwise; M91, 11-25) or 0.11.0 (the release, named explicitly; any other <ver> runs only with a pass of the
# suite, exit 5 otherwise); MSOLVE_PREFIX (default $HOME/opt, holding
# the msolve-{0.11.0,master}-{znver4,spr,v3} installs built against the conda env "qs").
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
VER=${MSOLVE_VER:-master}
if [ "$VER" = master ]; then
  MSOLVE=$(PYTHONPATH=$PWD python -B -m qslib.msolve which 2>/dev/null) || {
    echo "refused: no msolve master build admitted on $(hostname): $(PYTHONPATH=$PWD python -B -m qslib.msolve which 2>&1 | tail -1 | cut -c1-400)"; exit 5; }
else   # named explicitly: only the 0.11.0 release or a build with a pass (qslib.msolve admit; referee of M91)
  MSOLVE=$(PYTHONPATH=$PWD python -B -m qslib.msolve which --msolve "$PREFIX/msolve-$VER-$B/bin/msolve" 2>/dev/null) || {
    echo "refused: msolve-$VER-$B on $(hostname): $(PYTHONPATH=$PWD python -B -m qslib.msolve which --msolve "$PREFIX/msolve-$VER-$B/bin/msolve" 2>&1 | tail -1 | cut -c1-400)"; exit 5; }
fi
T=${SLURM_CPUS_PER_TASK:-8}
# idle OpenMP threads sleep: with the default (active) policy master at 16 threads spent 84 % of a run spinning in the
# pair update on an AMD v3 node (M88/W11H3T, 11-25); the caller's setting wins
export OMP_WAIT_POLICY=${OMP_WAIT_POLICY:-PASSIVE}
mkdir -p "$OUT"
echo "host $(hostname) cpu:$(grep -m1 'model name' /proc/cpuinfo | cut -d: -f2) ncpu=$(nproc) build=$VER-$B"
echo "msolve: ${MSOLVE/#$HOME/\~} sha256 $(sha256sum "$MSOLVE" 2>/dev/null | cut -c1-16) OMP_WAIT_POLICY=$OMP_WAIT_POLICY"
echo "job ${SLURM_JOB_ID:-none} partition ${SLURM_JOB_PARTITION:-none} cpus $T mem ${SLURM_MEM_PER_NODE:-?}MB start $(date -Is) restart ${SLURM_RESTART_COUNT:-0}"
sha256sum "$IN"; head -2 "$IN" | cut -c1-300
TO=""; [ "$LIMIT" -gt 0 ] && TO="timeout $LIMIT"
echo "cmd: ${MSOLVE/#$HOME/\~} -f $IN -o $OUT/$TAG.answer -g ${G:-1} -t $T -v 2 ${MSOLVE_EXTRA:-} (timeout ${LIMIT}s)"
/usr/bin/time -v -o "$OUT/$TAG.time" $TO "$MSOLVE" -f "$IN" -o "$OUT/$TAG.answer" -g "${G:-1}" -t "$T" -v 2 ${MSOLVE_EXTRA:-} > "$OUT/$TAG.log" 2>&1
rc=$?
echo "rc=$rc end $(date -Is)"
grep -E 'Maximum resident|Elapsed' "$OUT/$TAG.time" || true
tail -3 "$OUT/$TAG.log"
if [ -s "$OUT/$TAG.answer" ]; then grep -v '^#' "$OUT/$TAG.answer" | head -c 600; echo; else echo "no answer file"; fi
exit $rc   # the command's status, so that afternotok fires on a failure (rules cleanup 11-24)
