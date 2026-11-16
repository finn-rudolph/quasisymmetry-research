#!/bin/bash
# Orchestrator: M27's jobs AXL2 (part ii, s0 = 0) and AXL1 (part i, s0 symbolic) (swarm/M27/cluster/README.md,
# "Update 12:20"): run ax8_lazy.py at nominal stage 10, then msolve -g 2 on every exported target file (AXL2) or on
# the base file (AXL1). Run from the repository root (conda env qs, msolve on PATH), e.g. through shell_job.sbatch:
#   swarm/ORCH/cluster/m27_axl_job.sh <prime> <AXL1|AXL2> <outdir>
set -u
P=$1; J=$2; O=$3; mkdir -p "$O"
extra=""; [ "$J" = AXL1 ] && extra="--s0 sym"
/usr/bin/time -v python -B swarm/M27/ax8_lazy.py --L 10 --p "$P" $extra --tag "${J}_p$P" > "$O/gen.log" 2>&1
grep -E "GUARDS|EXPORTED|Elapsed|Maximum resident|Error|error" "$O/gen.log" | cut -c1-600
files=$(grep '^EXPORTED' "$O/gen.log" | awk '{print $2}')
targets=$(echo "$files" | grep -v '_base\.ms$')
[ "$J" = AXL1 ] && targets=$(echo "$files" | grep '_base\.ms$')
for f in $targets; do
  echo "== msolve -g 2 on $f"
  /usr/bin/time -v timeout "${MS_TIMEOUT:-36000}" msolve -g 2 -t "${SLURM_CPUS_PER_TASK:-16}" -f "$f" -o "$O/$(basename "$f").out" 2>&1 \
      | grep -E "Elapsed|Maximum resident"
  echo "== answer (head)"; grep -v '^#' "$O/$(basename "$f").out" | head -c 1500; echo
done
