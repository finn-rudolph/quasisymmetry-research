#!/usr/bin/env bash
# usage (repository root): swarm/M173/pilot/run.sh <name> [timeout_s] [mem_gb]
# Runs scratch/M173/gen/<name>.lean through swarm/sw lean with /usr/bin/time -v; log swarm/M173/pilot/logs/<name>.txt
set -u
name=$1; t=${2:-900}; m=${3:-3}
mkdir -p swarm/M173/pilot/logs
log=swarm/M173/pilot/logs/$name.txt
SW_TIMEOUT=$t SW_MEM_GB=$m swarm/sw lean M173 lake env /usr/bin/time -v lean "../scratch/M173/gen/$name.lean" > "$log" 2>&1
rc=$?
echo "exit $rc" >> "$log"
echo "== $name exit $rc"
grep -E "error|took|Elapsed|Maximum resident|depends on|elaboration [0-9]|type checking [0-9]|tactic execution|native|exit" "$log" | sed 's/^\s*//' | head -40
