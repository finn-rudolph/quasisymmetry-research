#!/bin/bash
#SBATCH -N 1
#SBATCH --exclude=node1305,node4802,node4803,node4100-c1,node5702-c1,node5800-c1
#SBATCH --requeue
#SBATCH --open-mode=append
# Last updated 2026-11-26 19:44 by the orchestrator: the segment marker starts its own line (M105 check, M104 REVIEW). Before: 11-25
# 16:00, the orchestrator: CKPT_ONE=1 (room for one image, ckpt_one.sh; K90). Before:
# 13:36, referee of M91: master by default, only an admitted build (exit 5; an explicit MSOLVE_VER too);
# OMP_WAIT_POLICY=PASSIVE; a directory without a cmd file needs MSOLVE_VER (exit 4)
# msolve under DMTCP (external checkpointing): periodic checkpoints; after a requeue (preemption, `scontrol requeue`,
# node failure) the job resumes from the newest checkpoint instead of from scratch.
# Usage, from the root of a checkout of branch swarm:
#   sbatch -p mit_preemptable -c 16 --mem=380G -t 2-00:00:00 -J <name> -o <outdir>/<tag>.slurm.out \
#       swarm/M84/cluster/msolve_ckpt.sbatch <input.ms> <outdir> <tag> <interval_s> [msolve options ...]
#   e.g. ... msolve_ckpt.sbatch in.ms out/M84/x x 3600 -g 2 -l 44 -m 300      (-f, -o, -t, -v 2 are added here)
# Env: MSOLVE_VER=master (default since M91, 11-25: the node's build ~/opt/msolve-master-<cpu>, run only if it has
#      passed the master suite, `python -m qslib.msolve which`; exit 5 otherwise) or 0.11.0 (the release, named
#      explicitly: ~/opt/msolve-0.11.0-<cpu>; any other <ver> runs only with a pass of the suite, exit 5 otherwise).
#      A continuation of a directory without a cmd file (started before 11-23 21:31, then with 0.11.0 unless
#      MSOLVE_VER=master was given) needs MSOLVE_VER set explicitly (exit 4 otherwise); DMTCP (default
#      ~/opt/dmtcp-v4.2.0); MSOLVE_TIMEOUT=<s> (a timeout for a segment that launches msolve, not for restored
#      segments; 0 = none, the default); CKPT_ONE=1: room for one image instead of two (a new image is written next
#      to the old one; swarm/M84/cluster/ckpt_one.sh removes the old one when a new write begins, so during a write
#      there is no complete image and a kill then restarts from scratch; K90). <interval_s> must exceed 300 s.
# Files in <outdir>: <tag>.log (msolve -v 2, appended across segments), <tag>.answer, <tag>.time.<n> (GNU time per
# segment n = 0, 1, ... over requeues and resubmissions), <tag>.ckpt/ (DMTCP images, cpu signature, done marker).
# Delete <tag>.ckpt/ after the job has ended: the images are as large as msolve's memory.
# Restart rule: a checkpoint is restored only on a node whose CPU signature (model name and flags) equals the one of
# the first start: the image holds code and library routines chosen for that CPU (-march build, glibc ifuncs), which
# can fault on another CPU type. On a different CPU type the run starts from scratch (the old images are kept until
# the new run writes its own). To keep restarts on one CPU type, restrict the job's nodes (e.g. --nodelist after a
# requeue, or --exclude).
# One <outdir>/<tag> per command: <tag>.ckpt/cmd records the command (input sha256, MSOLVE_VER, msolve options); a
# restore or an "already done" for a different command is refused (exit 4). Directories started before 11-23 21:31
# have no cmd file: their command is not checked (a note says so). A restore needs an image newer than cpu.sig, so
# after a fresh start on another CPU type the old type's images are never restored.
# Exit status: msolve's (0 = answer written), or dmtcp_restart's if a restore fails; 3 = no coordinator; 4 = the
# <outdir>/<tag> belongs to another command, or a directory without a cmd file is continued without MSOLVE_VER; 5 = no
# admitted build on this node (the master build, or the MSOLVE_VER named). The answer is not parsed here: read it with
# `python -m qslib.msolve answer <tag>.answer --mode g2` (or the mode of the run).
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
VER=${MSOLVE_VER:-master}
if [ "$VER" = master ]; then   # the node's master build, only with a pass of the master suite (qslib.msolve)
  MSOLVE=$(PYTHONPATH=$PWD python -B -m qslib.msolve which 2>/dev/null) || {
    echo "refused: no msolve master build admitted on $(hostname): $(PYTHONPATH=$PWD python -B -m qslib.msolve which 2>&1 | tail -1 | cut -c1-400)"; exit 5; }
else   # named explicitly: only the 0.11.0 release or a build with a pass (qslib.msolve admit; referee of M91)
  MSOLVE=$(PYTHONPATH=$PWD python -B -m qslib.msolve which --msolve "$PREFIX/msolve-$VER-$B/bin/msolve" 2>/dev/null) || {
    echo "refused: msolve-$VER-$B on $(hostname): $(PYTHONPATH=$PWD python -B -m qslib.msolve which --msolve "$PREFIX/msolve-$VER-$B/bin/msolve" 2>&1 | tail -1 | cut -c1-400)"; exit 5; }
fi
D=${DMTCP:-$HOME/opt/dmtcp-v4.2.0}/bin
T=${SLURM_CPUS_PER_TASK:-8}
export OMP_NUM_THREADS=$T
export OMP_WAIT_POLICY=${OMP_WAIT_POLICY:-PASSIVE}   # idle OpenMP threads sleep (master spins otherwise: M88/W11H3T)
CK=$OUT/$TAG.ckpt
mkdir -p "$OUT" "$CK"
CK=$(cd "$CK" && pwd)   # absolute: DMTCP and its daemonized coordinator need no relative paths
N=0; while [ -e "$CK/coord.$N.log" ]; do N=$((N + 1)); done   # segment number: requeues and new jobs on the same
# <outdir>/<tag> count on (coord.N.log stays; the coordinator deletes its port file at a normal exit)
# the images must go to $CK: without --ckptdir at launch DMTCP writes them into the current directory (the checkout)
export DMTCP_CHECKPOINT_DIR=$CK
SIG="$(grep -m1 'model name' /proc/cpuinfo | cut -d: -f2 | sed 's/^ *//') | flags $(grep -m1 '^flags' /proc/cpuinfo | md5sum | cut -c1-12)"
BINH=$(sha256sum "$MSOLVE" 2>/dev/null | cut -c1-12)
echo "host $(hostname) job ${SLURM_JOB_ID:-none} segment $N start $(date -Is) cpus $T build $VER-$B OMP_WAIT_POLICY=$OMP_WAIT_POLICY"
echo "binary ${MSOLVE/#$HOME/\~} sha256 ${BINH:-missing}"   # ~ instead of the home path (no user names in logs)
echo "cpu: $SIG"
KEY="input sha256 $(sha256sum < "$IN" | cut -c1-16) | msolve $VER | options $*"
if [ -f "$CK/cmd" ]; then
  if [ "$(head -1 "$CK/cmd")" != "$KEY" ]; then
    echo "refused: $OUT/$TAG belongs to another command; use a new <tag> per input, prime, options and build"
    echo "  recorded: $(head -1 "$CK/cmd")"; echo "  given:    $KEY"; exit 4
  fi
elif [ -f "$CK/done" ] || ls "$CK"/ckpt_*.dmtcp > /dev/null 2>&1; then
  echo "note: $OUT/$TAG.ckpt has no cmd file (started before 11-23 21:31): the command is not checked"
  # the default build changed to master (M91, 11-25): such a run started as 0.11.0 unless MSOLVE_VER=master was
  # given, and its images do not say which; without an explicit MSOLVE_VER the header lines above could name the
  # wrong build for a restored image (referee of M91)
  if [ ! -f "$CK/done" ] && [ -z "${MSOLVE_VER:-}" ]; then
    echo "refused: its images record no build: give MSOLVE_VER explicitly (0.11.0, the default before 11-25, or master)"; exit 4
  fi
fi
if [ -f "$CK/done" ]; then echo "already done: $(cat "$CK/done")"; exit "$(cut -d' ' -f1 "$CK/done")"; fi
# coordinator for this segment: random port, checkpoint interval, image directory
PORTF=$CK/port.$N
rm -f "$PORTF"
"$D/dmtcp_coordinator" --daemon --exit-on-last --coord-port 0 --port-file "$PORTF" -i "$IVL" --ckptdir "$CK" \
    > "$CK/coord.$N.log" 2>&1
for _ in $(seq 50); do [ -s "$PORTF" ] && break; sleep 0.2; done
PORT=$(cat "$PORTF" 2>/dev/null) || { echo "no coordinator port"; exit 3; }
IMG=$(ls -t "$CK"/ckpt_*.dmtcp 2>/dev/null | head -1)
# the segment marker starts a line of its own: a killed msolve leaves its block-buffered log cut inside a line, and
# f4prof.py reads only markers at the start of a line (M104 REVIEW verdict 3)
mark() { if [ -s "$OUT/$TAG.log" ] && [ -n "$(tail -c1 "$OUT/$TAG.log")" ]; then echo >> "$OUT/$TAG.log"; fi
  echo "== segment $N: $1 on $(hostname) $(date -Is)" >> "$OUT/$TAG.log"; }
LIMIT=${MSOLVE_TIMEOUT:-0}
TO=""; [ "$LIMIT" -gt 0 ] && TO="timeout $LIMIT"
ONEPID=""
if [ "${CKPT_ONE:-0}" = 1 ]; then
  # a .temp left by a killed write is a partial image, never restored; left here, ckpt_one.sh would take it for a
  # running write and remove the image restored below
  rm -f "$CK"/ckpt_*.dmtcp.temp
  echo "CKPT_ONE: the previous image is removed when a new write begins (ckpt_one.sh)"
  bash swarm/M84/cluster/ckpt_one.sh "$CK" 20 300 &
  ONEPID=$!
fi
if [ -n "$IMG" ] && [ -f "$CK/cpu.sig" ] && [ "$(cat "$CK/cpu.sig")" = "$SIG" ] && [ "$IMG" -nt "$CK/cpu.sig" ]; then
  echo "restore $(basename "$IMG") ($(du -h "$IMG" | cut -f1), written $(date -Is -r "$IMG")) on $(hostname)"
  mark restore
  /usr/bin/time -v -o "$OUT/$TAG.time.$N" "$D/dmtcp_restart" --join-coordinator -h localhost -p "$PORT" \
      --ckptdir "$CK" "$IMG" >> "$OUT/$TAG.log" 2>&1
  rc=$?
else
  if [ -n "$IMG" ]; then echo "checkpoint present but from another CPU type ($(cat "$CK/cpu.sig" 2>/dev/null)): from scratch"; fi
  echo "$SIG" > "$CK/cpu.sig"
  # CKPT_ONE: images older than the new cpu.sig are never restored again (a restore needs an image newer than it)
  if [ -n "$ONEPID" ] && [ -n "$IMG" ]; then rm -f "$CK"/ckpt_*.dmtcp; echo "CKPT_ONE: removed the other CPU type's images"; fi
  [ -f "$CK/cmd" ] || echo "$KEY" > "$CK/cmd"
  echo "segment $N fresh start $(date -Is) on $(hostname): binary ${MSOLVE/#$HOME/\~} sha256 ${BINH:-missing} ($VER-$B)" >> "$CK/cmd"
  sha256sum "$IN"; head -2 "$IN" | cut -c1-300
  echo "cmd: ${MSOLVE/#$HOME/\~} -f $IN -o $OUT/$TAG.answer -t $T -v 2 $* (checkpoint every ${IVL}s)"
  mark launch
  # shellcheck disable=SC2086
  /usr/bin/time -v -o "$OUT/$TAG.time.$N" $TO "$D/dmtcp_launch" --join-coordinator -h localhost -p "$PORT" --no-gzip \
      --ckptdir "$CK" "$MSOLVE" -f "$IN" -o "$OUT/$TAG.answer" -t "$T" -v 2 "$@" >> "$OUT/$TAG.log" 2>&1
  rc=$?
fi
"$D/dmtcp_command" -h localhost -p "$PORT" --quit > /dev/null 2>&1 || true
[ -n "$ONEPID" ] && kill "$ONEPID" 2>/dev/null
echo "rc=$rc end $(date -Is)"
grep -E 'Maximum resident|Elapsed' "$OUT/$TAG.time.$N" || true
ls -l --time-style=+%FT%T "$CK" | awk '/ckpt_/ {print "image", $5, $6, $7}'   # no owner column (user names)
if [ "$rc" -eq 0 ] && [ -s "$OUT/$TAG.answer" ]; then
  echo "$rc $(date -Is)" > "$CK/done"
  grep -v '^#' "$OUT/$TAG.answer" | head -c 600; echo
fi
exit $rc
