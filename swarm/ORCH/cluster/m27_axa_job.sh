#!/bin/bash
# Orchestrator: M27's job AXA (swarm/M27/cluster/README.md): generate the axis-point inputs with (h0, g0) symbolic and
# s0 = 0 at nominal stage 10, then msolve -g 2 on each of the five target files. Run from the repository root (conda
# env qs, msolve on PATH), e.g. through shell_job.sbatch:  swarm/ORCH/cluster/m27_axa_job.sh <prime> <outdir>
set -u
P=$1; O=$2; mkdir -p "$O"
python -B swarm/M27/ax4_adapted_par.py --L 10 --p "$P" --tag "AXA_p$P" | tee "$O/gen.log"
for t in s1v nr2 ni2 nr3 ni3; do
  f=$(grep '^EXPORTED' "$O/gen.log" | awk '{print $2}' | grep "_L10_${t}\.ms$" | head -1)
  [ -z "$f" ] && { echo "no file for target $t"; continue; }
  echo "== msolve -g 2 on $f"
  /usr/bin/time -v timeout "${MS_TIMEOUT:-39000}" msolve -g 2 -t "${SLURM_CPUS_PER_TASK:-16}" -f "$f" -o "$O/$(basename "$f").out" 2>&1 \
      | grep -E "Elapsed|Maximum resident"
  echo "== $t answer (head)"; grep -v '^#' "$O/$(basename "$f").out" | head -c 1500; echo
done
