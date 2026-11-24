#!/bin/bash
#SBATCH -N 1
#SBATCH --exclude=node1305
#SBATCH --requeue
#SBATCH --open-mode=append
# Last updated 2026-11-23 19:51 by M84 (Claude Opus 5.5)
# msolve under DMTCP (external checkpointing): periodic checkpoints; after a requeue (preemption, `scontrol requeue`,
# node failure) the job resumes from the newest checkpoint instead of from scratch.
# Usage, from the root of a checkout of branch swarm:
#   sbatch -p mit_preemptable -c 16 --mem=380G -t 2-00:00:00 -J <name> -o <outdir>/<tag>.slurm.out \
#       swarm/M84/cluster/msolve_ckpt.sbatch <input.ms> <outdir> <tag> <interval_s> [msolve options ...]
#   e.g. ... msolve_ckpt.sbatch in.ms out/M84/x x 3600 -g 2 -l 44 -m 300      (-f, -o, -t, -v 2 are added here)
# Env: MSOLVE_VER=0.11.0 (default) or master (the builds in ~/opt/msolve-<ver>-<cpu>); DMTCP (default
#      ~/opt/dmtcp-v4.2.0); MSOLVE_TIMEOUT=<s> (a timeout for a segment that launches msolve, not for restored
#      segments; 0 = none, the default).
# Files in <outdir>: <tag>.log (msolve -v 2, appended across segments), <tag>.answer, <tag>.time.<n> (GNU time per
# segment n = 0, 1, ... over requeues and resubmissions), <tag>.ckpt/ (DMTCP images, cpu signature, done marker).
# Delete <tag>.ckpt/ after the job has ended: the images are as large as msolve's memory.
# Restart rule: a checkpoint is restored only on a node whose CPU signature (model name and flags) equals the one of
# the first start: the image holds code and library routines chosen for that CPU (-march build, glibc ifuncs), which
# can fault on another CPU type. On a different CPU type the run starts from scratch (the old images are kept until
# the new run writes its own). To keep restarts on one CPU type, restrict the job's nodes (e.g. --nodelist after a
# requeue, or --exclude).
# Exit status: msolve's (0 = answer written), or dmtcp_restart's if a restore fails; 3 = no coordinator.
# Beyond the 48 h limit: submit the same command again (e.g. with --dependency=afternotok:<id>); a new job on the same
# <outdir>/<tag> restores the newest image like a requeue does (same CPU signature required).
# Tested 11-23 (M84, jobs 30256263 and reference 30255679): images every 300 s while 4 OpenMP threads ran, scontrol
# requeue, restore on another node of the same CPU model, same answer and F4 statistics as the reference; and (jobs
# 30260678, 30260679) a run killed at its time limit continued by resubmitting the same command, same result. msolve's
# own TIMINGS block spans the downtime after a restore: read <tag>.time.<n> and Slurm instead.
set -u
IN=$1; OUT=$2; TAG=$3; IVL=$4; shift 4
source /etc/profile.d/modules.sh 2>/dev/null || true
module load miniforge >/dev/null 2>&1
eval "$(conda shell.bash hook)"; conda activate qs
PREFIX=${MSOLVE_PREFIX:-$HOME/opt}
if grep -q AuthenticAMD /proc/cpuinfo && grep -q avx512f /proc/cpuinfo; then B=znver4
elif grep -q GenuineIntel /proc/cpuinfo && grep -q avx512ifma /proc/cpuinfo && grep -q amx_tile /proc/cpuinfo; then B=spr
else B=v3; fi
VER=${MSOLVE_VER:-0.11.0}
MSOLVE=$PREFIX/msolve-$VER-$B/bin/msolve
D=${DMTCP:-$HOME/opt/dmtcp-v4.2.0}/bin
T=${SLURM_CPUS_PER_TASK:-8}
export OMP_NUM_THREADS=$T
CK=$OUT/$TAG.ckpt
mkdir -p "$OUT" "$CK"
CK=$(cd "$CK" && pwd)   # absolute: DMTCP and its daemonized coordinator need no relative paths
N=$(ls "$CK"/port.* 2>/dev/null | wc -l)   # segment number: requeues and new jobs on the same <outdir>/<tag> count on
# the images must go to $CK: without --ckptdir at launch DMTCP writes them into the current directory (the checkout)
export DMTCP_CHECKPOINT_DIR=$CK
SIG="$(grep -m1 'model name' /proc/cpuinfo | cut -d: -f2 | sed 's/^ *//') | flags $(grep -m1 '^flags' /proc/cpuinfo | md5sum | cut -c1-12)"
echo "host $(hostname) job ${SLURM_JOB_ID:-none} segment $N start $(date -Is) cpus $T build $VER-$B"
echo "cpu: $SIG"
if [ -f "$CK/done" ]; then echo "already done: $(cat "$CK/done")"; exit "$(cut -d' ' -f1 "$CK/done")"; fi
# coordinator for this segment: random port, checkpoint interval, image directory
PORTF=$CK/port.$N
rm -f "$PORTF"
"$D/dmtcp_coordinator" --daemon --exit-on-last --coord-port 0 --port-file "$PORTF" -i "$IVL" --ckptdir "$CK" \
    > "$CK/coord.$N.log" 2>&1
for _ in $(seq 50); do [ -s "$PORTF" ] && break; sleep 0.2; done
PORT=$(cat "$PORTF" 2>/dev/null) || { echo "no coordinator port"; exit 3; }
IMG=$(ls -t "$CK"/ckpt_*.dmtcp 2>/dev/null | head -1)
LIMIT=${MSOLVE_TIMEOUT:-0}
TO=""; [ "$LIMIT" -gt 0 ] && TO="timeout $LIMIT"
if [ -n "$IMG" ] && [ -f "$CK/cpu.sig" ] && [ "$(cat "$CK/cpu.sig")" = "$SIG" ]; then
  echo "restore $(basename "$IMG") ($(du -h "$IMG" | cut -f1), written $(date -Is -r "$IMG")) on $(hostname)"
  echo "== segment $N: restore on $(hostname) $(date -Is)" >> "$OUT/$TAG.log"
  /usr/bin/time -v -o "$OUT/$TAG.time.$N" "$D/dmtcp_restart" --join-coordinator -h localhost -p "$PORT" \
      --ckptdir "$CK" "$IMG" >> "$OUT/$TAG.log" 2>&1
  rc=$?
else
  if [ -n "$IMG" ]; then echo "checkpoint present but CPU differs ($(cat "$CK/cpu.sig" 2>/dev/null)): from scratch"; fi
  echo "$SIG" > "$CK/cpu.sig"
  sha256sum "$IN"; head -2 "$IN" | cut -c1-300
  echo "cmd: $MSOLVE -f $IN -o $OUT/$TAG.answer -t $T -v 2 $* (checkpoint every ${IVL}s)"
  echo "== segment $N: launch on $(hostname) $(date -Is)" >> "$OUT/$TAG.log"
  # shellcheck disable=SC2086
  /usr/bin/time -v -o "$OUT/$TAG.time.$N" $TO "$D/dmtcp_launch" --join-coordinator -h localhost -p "$PORT" --no-gzip \
      --ckptdir "$CK" "$MSOLVE" -f "$IN" -o "$OUT/$TAG.answer" -t "$T" -v 2 "$@" >> "$OUT/$TAG.log" 2>&1
  rc=$?
fi
"$D/dmtcp_command" -h localhost -p "$PORT" --quit > /dev/null 2>&1 || true
echo "rc=$rc end $(date -Is)"
grep -E 'Maximum resident|Elapsed' "$OUT/$TAG.time.$N" || true
ls -l --time-style=+%FT%T "$CK" | awk '/ckpt_/ {print "image", $5, $6, $7}'   # no owner column (user names)
if [ "$rc" -eq 0 ] && [ -s "$OUT/$TAG.answer" ]; then
  echo "$rc $(date -Is)" > "$CK/done"
  grep -v '^#' "$OUT/$TAG.answer" | head -c 600; echo
fi
exit $rc
