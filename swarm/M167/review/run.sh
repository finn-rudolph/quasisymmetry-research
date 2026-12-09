#!/usr/bin/env bash
# Referee runner (repository root): swarm/M167/review/run.sh <path relative to repo root> [timeout_s] [mem_gb]
# Runs one Lean file through swarm/sw lean on the lane's cores with /usr/bin/time -v; log in swarm/M167/review/logs/.
set -u
f=$1; t=${2:-900}; m=${3:-6}
name=$(basename "$f" .lean)
log=swarm/M167/review/logs/$name.txt
SW_TIMEOUT=$t SW_MEM_GB=$m swarm/sw lean M167 lake env /usr/bin/time -v lean "../$f" > "$log" 2>&1
rc=$?
echo "exit $rc" >> "$log"
sed -i "s|$HOME|~|g" "$log"
echo "== $name exit $rc"
grep -E "error|type checking took|interpretation of|Elapsed|Maximum resident|depends on|^ [A-Z]|ring took|exit" "$log" | sed 's/^\s*//' | head -30
