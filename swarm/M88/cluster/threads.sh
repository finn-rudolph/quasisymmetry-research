#!/usr/bin/env bash
# M88 request W11H3T: thread scaling of msolve master on the calibration line (swarm/M88/cluster/README.md).
# Last updated 2026-11-25 09:30 by M88 (Claude Opus 5.5)
# usage (from the repository root, inside shell_job.sbatch, with swarm/M84/cluster/with_master.sh in front):
#   bash swarm/M88/cluster/threads.sh <input.ms> <OUT dir> [threads ...]      (default threads: 1 2 4 8 16)
# Runs qslib/cluster/gen_solve.sh once per thread count (-G g2 -l 44 -m 300, 900 s each), then once more with
# OMP_WAIT_POLICY=PASSIVE at the largest count, and prints per run: threads, policy, seconds, and msolve's
# "update", "symbolic prep.", "linear algebra" and "overall(cpu)" lines. Exit 1 if any run has no answer.
set -u
IN=$1; OUT=$2; shift 2
TS=${*:-1 2 4 8 16}
mkdir -p "$OUT"
echo "threads.sh: host $(hostname) cpu$(grep -m1 'model name' /proc/cpuinfo | cut -d: -f2) nproc $(nproc) allowed $(grep Cpus_allowed_list /proc/self/status | cut -f2)"
rc=0
run() {  # $1 threads, $2 policy (default|PASSIVE)
  local t=$1 pol=$2 d="$OUT/t$1_$2"
  if [ "$pol" = default ]; then
    qslib/cluster/gen_solve.sh -G g2 -l 44 -m 300 -t 900 -j "$t" -o "$d" -- "$IN" > "$d.txt" 2>&1 || rc=1
  else
    OMP_WAIT_POLICY=$pol qslib/cluster/gen_solve.sh -G g2 -l 44 -m 300 -t 900 -j "$t" -o "$d" -- "$IN" > "$d.txt" 2>&1 || rc=1
  fi
  local sec ans
  sec=$(grep -m1 -o 'seconds=[0-9.]*' "$d.txt" | cut -d= -f2)
  ans=$(grep -m1 'answer:' "$d.txt" | sed 's/^ *//')
  echo "threads $t policy $pol: ${sec:-?} s; $ans"
  grep -hE '^(update|symbolic prep\.|linear algebra +[0-9]|overall\(cpu\)|overall\(elapsed\))' "$d"/*.log | sed 's/^/    /'
}
for t in $TS; do run "$t" default; done
LAST=$(echo $TS | awk '{print $NF}')
run "$LAST" PASSIVE
exit $rc
