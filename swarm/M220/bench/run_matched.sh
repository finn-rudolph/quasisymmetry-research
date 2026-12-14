#!/usr/bin/env bash
# M220: matched comparison of M213's whole-table checks of degree 4 with M220's keyed checks.
#
# Usage (from the repository root, Lean on the PATH, Mathlib cache in lean-pressure/.lake/packages):
#   swarm/M220/bench/run_matched.sh <outdir> [file ...]
# Default files: M213's four heavy check modules (where they are in the checkout: QS/Lib/PressureQuarticStage*.lean
# at the testing revision, cert/M213/Stage*.lean replays at the integrated revision) and M220's eleven keyed check
# modules (QS/Lib/PressureQuarticKey{XN,XL,XT,PN,PL,PT,A,M,B,WN,WL}.lean).
#
# Every file is elaborated alone by `lake env lean <file>` (no .olean written), one after the other, under the same
# conditions (same node, same imports already built, LEAN_NUM_THREADS as set by the caller). Per file: GNU time -v
# (elapsed, user, maximum RSS of the lean process) and, sampled every 0.5 s, the maximum memory.current of the job's
# cgroup (whole job: the lean process, lake and everything else in the job). Summary: <outdir>/summary.txt.
set -uo pipefail
out=$(realpath -m "$1"); shift
mkdir -p "$out"
cd "$(dirname "${BASH_SOURCE[0]}")/../../../lean-pressure" || exit 2
cg=/sys/fs/cgroup$(cut -d: -f3 /proc/self/cgroup 2>/dev/null | tail -1)
[[ -r $cg/memory.current ]] || cg=""
files=("$@")
if ((${#files[@]} == 0)); then
  for s in A B PvWN PvWL; do
    if [[ -f QS/Lib/PressureQuarticStage$s.lean ]]; then files+=("QS/Lib/PressureQuarticStage$s.lean")
    else files+=("cert/M213/Stage$s.lean"); fi
  done
  for k in XN XL XT PN PL PT A M B WN WL; do files+=("QS/Lib/PressureQuarticKey$k.lean"); done
fi
{
  echo "host $(hostname) start $(date -Is) LEAN_NUM_THREADS=${LEAN_NUM_THREADS:-unset} cgroup=${cg:-none}"
  git rev-parse HEAD 2>/dev/null
  lean --version
} > "$out/summary.txt"
# The imports of every file, built once (not measured per file).
/usr/bin/time -v lake build QS.Lib.PressureQuarticKeyDefs QS.Lib.PressureQuarticKeySound QS.Lib.PressureQuarticTables \
  > "$out/deps.log" 2>&1
echo "deps rc=$? $(grep -E 'Elapsed|Maximum resident' "$out/deps.log" | tr -s ' \t' ' ' | tr '\n' ' ')" >> "$out/summary.txt"
for f in "${files[@]}"; do
  name=$(basename "$f" .lean)
  [[ $f == cert/* ]] && name=cert_$name
  samples=$out/$name.mem
  : > "$samples"
  if [[ -n $cg ]]; then ( while true; do cat "$cg/memory.current" >> "$samples"; sleep 0.5; done ) & sampler=$!; fi
  /usr/bin/time -v lake env lean "$f" > "$out/$name.log" 2>&1
  rc=$?
  [[ -n $cg ]] && kill "$sampler" 2>/dev/null
  wall=$(grep 'Elapsed (wall' "$out/$name.log" | awk '{print $NF}')
  user=$(grep 'User time' "$out/$name.log" | awk '{print $NF}')
  rss=$(grep 'Maximum resident' "$out/$name.log" | awk '{print $NF}')
  job=$(sort -n "$samples" | tail -1)
  errs=$(grep -c ': error' "$out/$name.log")
  echo "$name rc=$rc wall=$wall user_s=$user maxrss_kb=$rss job_peak_bytes=${job:-na} error_lines=$errs" \
    | tee -a "$out/summary.txt"
done
echo "end $(date -Is)" >> "$out/summary.txt"
