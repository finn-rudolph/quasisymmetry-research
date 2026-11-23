#!/bin/bash
# Last updated 2026-11-23 18:12 by M84 (Claude Opus 5.5)
# M84 task 1: msolve 0.11.0 against msolve master (~/opt/msolve-master-<cpu>, commit 0ae16f24, built by
# swarm/M84/cluster/build_master.sh) on ONE node with the same options, on known [1] inputs.
# Usage (from the repository root, through the orchestrator's driver, which activates the conda env qs):
#   sbatch -p mit_preemptable -c 16 --mem=32G -t 02:00:00 -J M84-cmp -o <OUT>/slurm.out \
#       swarm/ORCH/cluster/shell_job.sbatch M84 'bash swarm/M84/cluster/cmp_job.sh <OUT> <in1.ms> [<in2.ms> ...]'
# Steps: (1) lint the inputs (qslib.msolve); (2) two rounds, each input, each build: msolve -g 2 -l 44 -m 300 -t <cpus>
# -v 2 under GNU time, one summary line per run (wall, peak RSS, answer status and digest, F4 statistics); (3) the
# pitfall table of qslib/tests/msolve_cases.py with both builds (swarm/M84/pitfalls_master.py); (4) `make check` of
# the master build for this node's CPU type (msolve's own test suite, in ~/opt/build-master-<cpu>).
set -u
OUT=$1; shift
mkdir -p "$OUT"
if grep -q AuthenticAMD /proc/cpuinfo && grep -q avx512f /proc/cpuinfo; then B=znver4
elif grep -q GenuineIntel /proc/cpuinfo && grep -q avx512ifma /proc/cpuinfo && grep -q amx_tile /proc/cpuinfo; then B=spr
else B=v3; fi
T=${SLURM_CPUS_PER_TASK:-16}; export OMP_NUM_THREADS=$T
declare -A BIN=([0.11.0]=$HOME/opt/msolve-0.11.0-$B/bin/msolve [master]=$HOME/opt/msolve-master-$B/bin/msolve)
echo "cmp_job: host $(hostname) cpu$(grep -m1 'model name' /proc/cpuinfo | cut -d: -f2) build type $B threads $T"
echo "cmp_job: master source $(git -C "$HOME/opt/msolve-master-src" log -1 --format='%h %cd' 2>/dev/null)"
python -m qslib.msolve lint "$@" || { echo "cmp_job: lint failed"; exit 2; }
for r in 1 2; do
  for f in "$@"; do
    for v in 0.11.0 master; do
      tag=$(basename "$f" .ms).$v.r$r
      /usr/bin/time -v -o "$OUT/$tag.time" timeout 3000 "${BIN[$v]}" -f "$f" -o "$OUT/$tag.answer" -g 2 -l 44 -m 300 \
          -t "$T" -v 2 > "$OUT/$tag.log" 2>&1
      rc=$?
      wall=$(grep 'Elapsed (wall' "$OUT/$tag.time" | awk '{print $NF}')
      rss=$(grep 'Maximum resident' "$OUT/$tag.time" | awk '{printf "%.2f", $NF/1048576}')
      ans=$(python -m qslib.msolve answer "$OUT/$tag.answer" --mode g2 2>&1 | head -1 | cut -c1-60)
      dig=$(grep -v '^#' "$OUT/$tag.answer" 2>/dev/null | sha256sum | cut -c1-12)
      st=$(grep -E -i "symbolic prep|^linear algebra|zero reductions|pairs reduced|max\. matrix|^overall" \
          "$OUT/$tag.log" | tr -s ' ' | tr '\n' ';' | cut -c1-400)
      echo "RUN $tag | sha $(sha256sum "$f" | cut -c1-12) | rc=$rc | wall=$wall | rss_GB=$rss | $ans | digest $dig | $st"
    done
  done
done
echo "cmp_job: pitfall table (0.11.0 | master)"
python swarm/M84/pitfalls_master.py "${BIN[0.11.0]}" "${BIN[master]}"
echo "cmp_job: make check of the master build ($B)"
( cd "$HOME/opt/build-master-$B" && timeout 2400 make check -j "$T" > "check.${SLURM_JOB_ID:-x}.log" 2>&1
  echo "make check rc=$?"; grep -E '^# (TOTAL|PASS|SKIP|XFAIL|FAIL|XPASS|ERROR)' "check.${SLURM_JOB_ID:-x}.log"
  grep -E '^(FAIL|ERROR):' "check.${SLURM_JOB_ID:-x}.log" | head -20 )
echo "cmp_job: end $(date -Is)"
