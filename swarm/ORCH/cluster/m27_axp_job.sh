#!/bin/bash
# Orchestrator: M27's jobs AXP2 / AXP1 / AXPA (swarm/M27/cluster/README.md, "Update 12:45", ax9_post.py): generate at
# nominal stage 10, then msolve -g 2 on the target files. Run from the repository root (conda env qs, msolve on PATH),
# e.g. through shell_job.sbatch:  swarm/ORCH/cluster/m27_axp_job.sh <prime> <AXP2|AXP1|AXPA> <outdir>
set -u
P=$1; J=$2; O=$3; mkdir -p "$O"
case $J in
  AXP2) args=""; targets="nr2 s1v nr3" ;;
  AXP1) args="--s0 sym"; targets="base" ;;
  AXPA) args="--n2zero 1 --g0 *-16"; targets="s1v s2v" ;;
  *) echo "unknown job $J"; exit 2 ;;
esac
/usr/bin/time -v python -B swarm/M27/ax9_post.py --L 10 --p "$P" $args --tag "${J}_p$P" > "$O/gen.log" 2>&1
grep -E -i "guard|EXPORTED|Elapsed|Maximum resident|error" "$O/gen.log" | cut -c1-600
for t in $targets; do
  f="swarm/M27/runs/${J}_p${P}_L10_${t}.ms"
  [ -f "$f" ] || { echo "missing $f"; continue; }
  echo "== msolve -g 2 on $f"
  /usr/bin/time -v timeout "${MS_TIMEOUT:-30000}" msolve -g 2 -t "${SLURM_CPUS_PER_TASK:-16}" -f "$f" -o "$O/$(basename "$f").out" 2>&1 \
      | grep -E "Elapsed|Maximum resident"
  echo "== $t answer (head)"; grep -v '^#' "$O/$(basename "$f").out" | head -c 1500; echo
done
