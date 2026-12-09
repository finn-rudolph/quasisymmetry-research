#!/usr/bin/env bash
# usage (repository root): swarm/M167/pilot/run.sh <file.lean under scratch/M167/gen_out> [timeout_s] [mem_gb]
# Runs one pilot file through swarm/sw lean with /usr/bin/time -v; log in swarm/M167/pilot/logs/<name>.log
set -u
f=$1; t=${2:-900}; m=${3:-4}
name=$(basename "$f" .lean)
mkdir -p swarm/M167/pilot/logs
log=swarm/M167/pilot/logs/$name.log
SW_TIMEOUT=$t SW_MEM_GB=$m swarm/sw lean M167 lake env /usr/bin/time -v lean "../scratch/M167/gen_out/$name.lean" > "$log" 2>&1
rc=$?
echo "exit $rc" >> "$log"
echo "== $name exit $rc"
grep -E "error|took|Elapsed|Maximum resident|depends on|elaboration|type checking|compilation \(IR\)|tactic execution|evaluation|LCNF base|native" "$log" | sed 's/^\s*//' | head -40
