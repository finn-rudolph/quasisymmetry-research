#!/bin/bash
# Orchestrator: M35's (AX_p) jobs (swarm/M35/cluster/README.md): generate with swarm/M35/ax1.py, then msolve -g 2 on each
# target file. Run from the repository root through shell_job.sbatch with lane M35 (PYTHONPATH includes swarm/M35):
#   swarm/ORCH/cluster/m35_axp_job.sh <prime> <name> "<ax1.py args without --p/--tag>" "<targets>" <outdir>
# Files: swarm/M35/runs/<name>_p<prime>_<target>.ms. MS_EXTRA (e.g. "-m 2000") goes to msolve; MS_TIMEOUT default 30000 s.
set -u
P=$1; N=$2; GEN=$3; TARGETS=$4; O=$5; mkdir -p "$O"
T="${N}_p$P"
/usr/bin/time -v python -B swarm/M35/ax1.py $GEN --p "$P" --tag "$T" > "$O/gen.log" 2>&1
grep -E -i "guard|written|radical|Elapsed|Maximum resident|error|Traceback" "$O/gen.log" | sed "s#$PWD/##" | cut -c1-300 | tail -n 40
for t in $TARGETS; do
  f="swarm/M35/runs/${T}_${t}.ms"
  [ -f "$f" ] || { echo "missing $f"; ls swarm/M35/runs | grep "^${T}" | head; continue; }
  echo "== msolve -g 2 on $f"
  /usr/bin/time -v timeout "${MS_TIMEOUT:-30000}" msolve -g 2 -t "${SLURM_CPUS_PER_TASK:-16}" ${MS_EXTRA:-} -f "$f" \
      -o "$O/$(basename "$f").out" 2>&1 | grep -E "Elapsed|Maximum resident|Exit status"
  echo "== $t answer (head)"; grep -v '^#' "$O/$(basename "$f").out" | head -c 1000; echo
done
