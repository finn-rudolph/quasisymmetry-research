#!/bin/bash
# Last updated 2026-12-04 by the orchestrator (Claude Opus 5.5)
# Run many single-threaded tasks on one node, resumably: the standard way to write a census for the cluster.
#
# Usage (from the repository root, inside a job):
#   <task lines> | bash qslib/cluster/run_slices.sh -o OUTDIR [-n NPROC] [-x EXT] [-t SECONDS] -- <command> [arg ...]
#   bash qslib/cluster/run_slices.sh -l TASKFILE -o OUTDIR ... -- <command> [arg ...]
# A task line is "<id> [word ...]" (id: letters, digits, . _ -; the words are plain, no quotes). For every task not
# yet done the runner runs
#   <command> [arg ...] [word ...]      with TASK_ID and TASK_OUT set, stdin /dev/null,
# stdout and stderr appended to OUTDIR/<id>.log. The task writes its result to the file $TASK_OUT and exits 0; the
# runner then renames it to OUTDIR/<id>.<EXT> (EXT default json). The rename is atomic, so a task killed half-way
# (preemption, timeout, crash) leaves no result. A task is done iff OUTDIR/<id>.<EXT> exists; rerunning the same
# command skips done tasks, so after a preemption or a timeout the job simply runs again.
#
# Workers: NPROC at once (default SLURM_CPUS_PER_TASK, else nproc), each pinned to its own CPU
# (swarm/ORCH/cluster/pin.sh: unpinned workers pile onto few CPUs on some nodes), single-threaded (OMP, OPENBLAS, MKL
# threads 1; MALLOC_ARENA_MAX=2). -t: a time limit per task. One job per OUTDIR.
# Keep tasks short (minutes to a few hours): a preempted job loses only its unfinished tasks.
# Exit 0 iff every task is done; else 3, listing the missing ids and where their logs are. Merge afterwards from the
# OUTDIR/<id>.<EXT> files only.
set -u
SELF=$(readlink -f "$0")

if [ "${1:-}" = "--task" ]; then                       # one task, run by xargs below
  shift; id=$1; shift
  out="$RS_OUT/$id.$RS_EXT"
  [ -f "$out" ] && exit 0
  tmp="$RS_OUT/.tmp/$id.$RS_EXT.$(hostname -s).$$"
  log="$RS_OUT/$id.log"
  echo "== start $(date -Is) host $(hostname -s) cpu $(taskset -pc $$ 2>/dev/null | sed 's/.*: //') job ${SLURM_JOB_ID:-none} restart ${SLURM_RESTART_COUNT:-0}" >>"$log"
  rm -f "$tmp"
  words=$(printf '%q ' "$@")
  env TASK_ID="$id" TASK_OUT="$tmp" ${RS_TIMEOUT:+timeout "$RS_TIMEOUT"} bash -c "$RS_CMD $words" </dev/null >>"$log" 2>&1
  rc=$?
  if [ "$rc" -eq 0 ] && [ -f "$tmp" ]; then
    mv -f "$tmp" "$out" && echo "== done $(date -Is)" >>"$log"
  else
    why="rc=$rc"; [ "$rc" -eq 124 ] && [ -n "$RS_TIMEOUT" ] && why="time limit ${RS_TIMEOUT}s"
    [ -f "$tmp" ] || why="$why, no TASK_OUT written"
    echo "== FAILED ($why) $(date -Is)" >>"$log"; rm -f "$tmp"
  fi
  exit 0                                               # never stop the other tasks (xargs stops on 255)
fi

usage() { sed -n '3,22p' "$SELF" >&2; exit 2; }
OUT= NPROC=${SLURM_CPUS_PER_TASK:-$(nproc)} EXT=json TLIM= LIST=
while getopts "o:n:x:t:l:h" opt; do
  case $opt in
    o) OUT=$OPTARG ;; n) NPROC=$OPTARG ;; x) EXT=$OPTARG ;; t) TLIM=$OPTARG ;; l) LIST=$OPTARG ;; *) usage ;;
  esac
done
shift $((OPTIND - 1))
[ "${1:-}" = "--" ] && shift
[ -n "$OUT" ] && [ $# -gt 0 ] || usage
mkdir -p "$OUT/.tmp" || exit 2
rm -f "$OUT/.tmp/"*                                    # leftovers of a killed run (one job per OUTDIR)

TASKS="$OUT/.tasks"
if [ -n "$LIST" ]; then grep -v '^[[:space:]]*$' "$LIST" >"$TASKS"; else grep -v '^[[:space:]]*$' >"$TASKS"; fi
bad=$(awk '$1 !~ /^[A-Za-z0-9._-]+$/ { print NR": "$1 }' "$TASKS" | head -3)
[ -z "$bad" ] || { echo "run_slices: bad task ids (letters, digits, . _ - only): $bad" >&2; exit 2; }
dup=$(awk '{ print $1 }' "$TASKS" | sort | uniq -d | head -3 | tr '\n' ' ')
[ -z "$dup" ] || { echo "run_slices: duplicate task ids: $dup" >&2; exit 2; }
n=$(wc -l <"$TASKS")
[ "$n" -gt 0 ] || { echo "run_slices: no tasks" >&2; exit 2; }

export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 MALLOC_ARENA_MAX=2
export RS_OUT=$OUT RS_EXT=$EXT RS_TIMEOUT=$TLIM RS_CMD=$(printf '%q ' "$@")
ROOT=$(cd "$(dirname "$SELF")/../.." && pwd)
. "$ROOT/swarm/ORCH/cluster/pin.sh"

done0=$(awk -v d="$OUT" -v x="$EXT" '{ f = d "/" $1 "." x; if ((getline line < f) >= 0) { c++; close(f) } } END { print c + 0 }' "$TASKS")
echo "run_slices: $n tasks, $done0 done before, $NPROC workers, out $OUT, start $(date -Is)"
awk -v d="$OUT" -v x="$EXT" '{ f = d "/" $1 "." x; if ((getline line < f) < 0) print; else close(f) }' "$TASKS" |
  xargs -r -P "$NPROC" -L 1 --process-slot-var=PIN_SLOT "$ROOT/swarm/ORCH/cluster/pin_run.sh" bash "$SELF" --task

missing=$(awk -v d="$OUT" -v x="$EXT" '{ f = d "/" $1 "." x; if ((getline line < f) < 0) print $1; else close(f) }' "$TASKS")
nm=$(printf '%s' "$missing" | grep -c . || true)
echo "run_slices: $((n - nm)) of $n tasks done, end $(date -Is)"
if [ "$nm" -gt 0 ]; then
  echo "run_slices: $nm missing (logs $OUT/<id>.log; rerun the same command to retry only these):" $(echo "$missing" | head -20) $([ "$nm" -gt 20 ] && echo ...)
  exit 3
fi
exit 0
