#!/bin/bash
# Orchestrator: M32's axis-type slices (swarm/M32/cluster/README.md): export one second jet with gx1_export.py (model
# A63), then for each stage reduce with gx2_reduce.py and run msolve. Run from the repository root through
# shell_job.sbatch (conda env qs, msolve on PATH):
#   swarm/ORCH/cluster/m32_axg_job.sh "<P,T,u11,u12,u21>" <prime> "<ST:mode> ..." <outdir>
# mode g2: msolve -g 2 (expect [1]); param: msolve -P 1 (zero-dimensional: parametrisation, its degree = number of
# solutions). MS_EXTRA (e.g. "-m 2000") goes to msolve in g2 mode; MS_TIMEOUT (s) per run, default 30000.
set -u
JET=$1; P=$2; SPECS=$3; O=$4; mkdir -p "$O"
TAG=$(echo "$JET" | sed 's/,/_/g; s/-/m/g'); STEM="core_axis_${TAG}_p${P}_A63"
/usr/bin/time -v python -B swarm/M32/gx1_export.py "axis:$JET" "$P" A63 > "$O/export.log" 2>&1
grep -E -i "guard|validation|written|Elapsed|Maximum resident|error" "$O/export.log" | sed "s#$PWD/##" | cut -c1-300
for spec in $SPECS; do
  ST=${spec%%:*}; MODE=${spec##*:}
  python -B swarm/M32/gx2_reduce.py "$STEM" "$ST" > "$O/reduce$ST.log" 2>&1; tail -n 3 "$O/reduce$ST.log" | cut -c1-200
  f="swarm/M32/runs/${STEM}_red${ST}.ms"
  [ -f "$f" ] || { echo "missing $f"; continue; }
  if [ "$MODE" = param ]; then opts="-P 1"; else opts="-g 2 ${MS_EXTRA:-}"; fi
  echo "== msolve $opts on $f"
  /usr/bin/time -v timeout "${MS_TIMEOUT:-30000}" msolve $opts -t "${SLURM_CPUS_PER_TASK:-16}" -v 2 -f "$f" \
      -o "$O/$(basename "$f").out" > "$O/msolve$ST.log" 2>&1
  grep -E "Elapsed|Maximum resident|Exit status" "$O/msolve$ST.log"; grep -iE "dimension|degree" "$O/msolve$ST.log" | tail -n 3
  echo "== stage $ST answer (head)"; grep -v '^#' "$O/$(basename "$f").out" | head -c 800; echo
done
