#!/bin/bash
# Orchestrator (v2 of axguard_job.sh: MS_EXTRA passed to msolve; msolve exit status printed): guard loci of M25's job AX (swarm/M27/cluster/README.md): AXh0 (h0 = 0, M25's par_pt.py) and AXm2h
# (s0 = -2 h0, M27's ax2_par.py), nominal stage 10, then msolve -g 2 on the exported system (base file).
# Run from the repository root (conda env qs, msolve on PATH):  swarm/ORCH/cluster/axguard_job.sh <prime> <AXh0|AXm2h> <outdir>
set -u
P=$1; J=$2; O=$3; mkdir -p "$O"
case $J in
  AXh0)  cmd="swarm/M25/par_pt.py --L 10 --p $P --h0 0 --a0 0 --g0 sym --s0 sym --tag AXh0_p$P" ;;
  AXm2h) cmd="swarm/M27/ax2_par.py --L 10 --p $P --h0 sym --g0 sym --s0 m2h --tag AXm2h_p$P" ;;
  *) echo "unknown job $J"; exit 2 ;;
esac
/usr/bin/time -v python -B $cmd > "$O/gen.log" 2>&1
grep -E -i "guard|EXPORTED|Elapsed|Maximum resident|error" "$O/gen.log" | sed 's#/[^ ]*/swarm/#swarm/#g' | cut -c1-600
files=$(grep '^EXPORTED' "$O/gen.log" | awk '{print $2}')
f=$(echo "$files" | grep '_base\.ms$' | head -1); [ -z "$f" ] && f=$(echo "$files" | head -1)
[ -z "$f" ] && { echo "no exported file"; exit 1; }
echo "== msolve -g 2 on $(basename "$f")"
/usr/bin/time -v timeout "${MS_TIMEOUT:-24000}" msolve -g 2 -t "${SLURM_CPUS_PER_TASK:-16}" ${MS_EXTRA:-} -f "$f" -o "$O/$(basename "$f").out" 2>&1 \
    | grep -E "Elapsed|Maximum resident|Exit status"
echo "== answer (head)"; grep -v '^#' "$O/$(basename "$f").out" | head -c 1500; echo
