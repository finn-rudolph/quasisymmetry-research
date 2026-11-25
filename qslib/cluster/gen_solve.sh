#!/bin/bash
# Generic driver: run a generator command, then msolve on each target file, honestly.
#
#   qslib/cluster/gen_solve.sh [options] -- TARGET.ms [TARGET.ms ...]
#
#   -g "CMD"     generator command (run with bash -c from the current directory, before the targets are solved).
#                If it exits non-zero, nothing is solved and the exit status is 2.  With a generator, a target that
#                the generator did not write (same time stamp and size as before) counts as NO ANSWER: a stale
#                file is not solved; -S accepts such targets.
#   -t SECONDS   timeout per target (default 30000).  Keep the sum below the Slurm time limit; both are printed.
#   -j THREADS   msolve threads (default $SLURM_CPUS_PER_TASK, else 1); OMP_NUM_THREADS is set to the same value.
#   -m PAIRS     msolve -m (pairs per F4 matrix: same basis, less memory; default 0 = unlimited)
#   -G MODE      g1 (leading ideal, default), g2 (reduced basis) or solve
#   -e K         msolve -e K (eliminate the first K variables)
#   -l L         msolve -l L (2 exact, 44 probabilistic: then only a unit answer at a prime above 2^15 is sound)
#   -o DIR       directory for the answers (<name>.answer) and msolve logs (<name>.log); default: next to each target
#   -x "FLAGS"   further msolve flags (with master give --elim-drl explicitly for -e: "--elim-drl 0" is 0.11.0's)
#   -M EXE       the msolve to run (default: this machine's master build, run only if it has passed the master suite,
#                qslib.msolve; EXE must have a pass too, or be the 0.11.0 release named explicitly)
#   -n           do not lint the targets (default: a target outside the strict format is NOT run: NO ANSWER)
#   -S           accept targets that the generator did not write
#
# The header names the msolve build as qslib.msolve.msolve_version does (0.11.0, or 0.11.0+dev for a development
# build such as master, whose -V also says 0.11.0) and the binary, with $HOME written as ~.
# Per target it prints sha256 and size, the linter's verdict, the command, the build and binary, exit status, wall
# time, peak memory and the head of the answer.  Exit status: 0 if every target has an answer (unit or not); 1 if at
# least one target has NO ANSWER (crash, kill, timeout, empty or truncated output, missing or rejected input); 2 if
# the generator failed; 64 for a usage error.  So Slurm marks the job FAILED unless every answer is there.
# Needs: bash, python3 (standard library only), an msolve build that qslib.msolve admits (not PATH: by default the
# machine's master build with a pass of the master suite, `python -m qslib.msolve which`; exit 1 before the generator
# if there is none).  No lane-specific code; the classification of answers
# is qslib.msolve's (qslib/README.md).  The directory that holds qslib is put first on PYTHONPATH, also for the
# generator (e.g. -g "python -m qslib.engines.axis ... --out DIR").  Under Slurm run it through
# swarm/ORCH/cluster/shell_job.sbatch.
set -u
HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
ROOT=$(cd "$HERE/../.." && pwd)                 # the directory that contains the package qslib
GEN=""; TMO=30000; THR=${SLURM_CPUS_PER_TASK:-1}; PAIRS=0; MODE=g1; ELIM=0; LIN=""; OUT=""; EXTRA=""; LINT=1; STALE=0
MS=""
usage() { sed -n '2,34p' "${BASH_SOURCE[0]}" | sed 's/^# \{0,1\}//'; exit 64; }
while getopts "g:t:j:m:G:e:l:o:x:M:nSh" opt; do
  case $opt in
    g) GEN=$OPTARG ;; t) TMO=$OPTARG ;; j) THR=$OPTARG ;; m) PAIRS=$OPTARG ;; G) MODE=$OPTARG ;; e) ELIM=$OPTARG ;;
    l) LIN=$OPTARG ;; o) OUT=$OPTARG ;; x) EXTRA=$OPTARG ;; M) MS=$OPTARG ;; n) LINT=0 ;; S) STALE=1 ;; *) usage ;;
  esac
done
shift $((OPTIND - 1))
[ $# -ge 1 ] || { echo "gen_solve: no target files" >&2; usage; }
case $MODE in g1|g2|solve) ;; *) echo "gen_solve: -G must be g1, g2 or solve" >&2; exit 64 ;; esac
case "$TMO$THR$PAIRS$ELIM" in *[!0-9]*) echo "gen_solve: -t, -j, -m, -e take non-negative integers" >&2; exit 64 ;; esac
PY=${PYTHON:-python3}; command -v "$PY" >/dev/null 2>&1 || PY=python
command -v "$PY" >/dev/null 2>&1 || { echo "gen_solve: no python on PATH" >&2; exit 64; }
export OMP_NUM_THREADS=$THR PYTHONDONTWRITEBYTECODE=1
export OMP_WAIT_POLICY=${OMP_WAIT_POLICY:-PASSIVE}   # idle OpenMP threads sleep (master spins otherwise: M88/W11H3T)
export PYTHONPATH="$ROOT${PYTHONPATH:+:$PYTHONPATH}"      # qslib importable by the generator too
[ -z "$OUT" ] || mkdir -p "$OUT" || exit 64
MSARG=(); [ -z "$MS" ] || MSARG=(--msolve "$MS")
T0=$(date +%s)
echo "gen_solve: host $(hostname) job ${SLURM_JOB_ID:-none} start $(date -Is) msolve $("$PY" -m qslib.msolve version ${MSARG[@]+"${MSARG[@]}"} 2>&1 | head -1)"
if ! "$PY" -m qslib.msolve which ${MSARG[@]+"${MSARG[@]}"} >/dev/null 2>&1; then
  echo "gen_solve: NO MSOLVE MAY RUN: $("$PY" -m qslib.msolve which ${MSARG[@]+"${MSARG[@]}"} 2>&1 | tail -1 | sed 's/^NOT ADMITTED: //' | cut -c1-500)"
  echo "gen_solve: end $(date -Is) elapsed 0s; targets without answer: $# of $#"
  exit 1
fi
echo "gen_solve: $# target(s), timeout ${TMO}s each, threads $THR (OMP_WAIT_POLICY $OMP_WAIT_POLICY), mode $MODE, pairs $PAIRS, elim $ELIM${LIN:+, linalg $LIN}${EXTRA:+, extra '$EXTRA'}"
if [ -n "${SLURM_JOB_ID:-}" ] && command -v squeue >/dev/null 2>&1; then
  echo "gen_solve: Slurm time limit / left: $(squeue -h -j "$SLURM_JOB_ID" -o '%l / %L' 2>/dev/null)"
fi
declare -A BEFORE
stamp() { stat -c '%y %s' "$1" 2>/dev/null || echo none; }
if [ -n "$GEN" ]; then
  for f in "$@"; do BEFORE[$f]=$(stamp "$f"); done
  echo "gen_solve: generator: $GEN"
  G0=$(date +%s)
  bash -c "$GEN"; grc=$?
  echo "gen_solve: generator rc=$grc seconds=$(( $(date +%s) - G0 ))"
  if [ "$grc" -ne 0 ]; then
    echo "gen_solve: GENERATOR FAILED: no target solved"
    exit 2
  fi
fi
nbad=0; summary=""
for f in "$@"; do
  name=$(basename "$f")
  dir=${OUT:-$(dirname "$f")}
  if [ ! -f "$f" ]; then
    echo "== target $f: MISSING"; echo "   answer: NO ANSWER (no input file)"
    nbad=$((nbad + 1)); summary="$summary$f: NO ANSWER (missing)"$'\n'; continue
  fi
  if [ -n "$GEN" ] && [ "$STALE" -eq 0 ] && [ "${BEFORE[$f]}" = "$(stamp "$f")" ]; then
    echo "== target $f: STALE (the generator did not write it: same time stamp and size as before)"
    echo "   answer: NO ANSWER (stale input not solved; -S accepts it)"
    nbad=$((nbad + 1)); summary="$summary$f: NO ANSWER (stale)"$'\n'; continue
  fi
  args=(run "$f" --out "$dir/$name.answer" --log "$dir/$name.log" --timeout "$TMO" --threads "$THR" --mode "$MODE"
        --pairs "$PAIRS" --elim "$ELIM" --verbose 2 --extra "$EXTRA" ${MSARG[@]+"${MSARG[@]}"})
  [ -z "$LIN" ] || args+=(--linalg "$LIN")
  [ "$LINT" -eq 1 ] || args+=(--no-lint)
  block=$("$PY" -m qslib.msolve "${args[@]}" 2>&1); rc=$?
  printf '%s\n' "$block"
  line=$(printf '%s\n' "$block" | grep -m1 '^   answer:' | sed 's/^   answer: //' | cut -c1-120)
  if [ "$rc" -ne 0 ]; then
    nbad=$((nbad + 1))
    [ -n "$line" ] || line="NO ANSWER (the runner itself failed, rc=$rc)"
  fi
  summary="$summary$f: $line"$'\n'
done
echo "gen_solve: summary"
printf '%s' "$summary" | sed 's/^/   /'
echo "gen_solve: end $(date -Is) elapsed $(( $(date +%s) - T0 ))s; targets without answer: $nbad of $#"
[ "$nbad" -eq 0 ] || exit 1
exit 0
