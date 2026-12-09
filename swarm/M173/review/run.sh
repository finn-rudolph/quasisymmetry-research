#!/usr/bin/env bash
# M173 referee: run one Lean file of scratch/M173R/ (or a path relative to lean/) under /usr/bin/time -v.
# usage (repository root): swarm/M173/review/run.sh <file.lean> <logname> [timeout_s] [mem_gb]
set -u
f=$1; name=$2; t=${3:-900}; m=${4:-3}
log=swarm/M173/review/logs/$name.txt
SW_TIMEOUT=$t SW_MEM_GB=$m swarm/sw lean M173 lake env /usr/bin/time -v lean "$f" > "$log" 2>&1
rc=$?
echo "exit $rc" >> "$log"
echo "== $name exit $rc"
grep -E "error|took|Elapsed|Maximum resident|depends on|exit" "$log" | sed 's/^\s*//' | head -40
