#!/usr/bin/env bash
# Referee reruns of the continuation transcripts (X86 session 2). Run from repo root.
set -u
out=swarm/X86/review/C
run() { # name cores script args...
  local name=$1 cores=$2; shift 2
  local t0=$(date +%s)
  SW_CORES=$cores SW_MEM_GB=1 swarm/sw run X86 "$@" > $out/$name.txt 2> $out/$name.err
  local st=$?
  echo "$name status=$st time=$(( $(date +%s)-t0 ))s" >> $out/rerun_times.txt
}
( run chart_lane 0-1 swarm/X86/kappa_chart.py lane -1 0; run fibre_lane 0-1 swarm/X86/kappa_fibre.py lane; run compare 0-1 swarm/X86/kappa_compare.py ) &
( run chart_physical 2-3 swarm/X86/kappa_chart.py physical -1 0; run fibre_physical 2-3 swarm/X86/kappa_fibre.py physical; run screen 2-3 swarm/X86/kappa_screen.py ) &
wait
