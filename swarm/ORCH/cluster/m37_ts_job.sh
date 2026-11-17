#!/bin/bash
# Orchestrator: M37's slice jobs (swarm/M37/cluster/README.md). Run from the repository root through shell_job.sbatch
# with lane M37:
#   swarm/ORCH/cluster/m37_ts_job.sh "<x y t>" <triple|base> <prime> <L> <tag> <g2|param> "<sat list, e.g. 'q11 s2' or ''>" <outdir>
# Export (gb1_export_base.py), raw form (gb2_reduce.py --noelim [--sat s]), then msolve: -g 2 (MS_EXTRA) or -P 1.
set -u
JET=$1; SL=$2; P=$3; L=$4; TAG=$5; MODE=$6; SATS=$7; O=$8; mkdir -p "$O"
/usr/bin/time -v python -B swarm/M37/gb1_export_base.py $JET --slice "$SL" --p "$P" --L "$L" --tag "$TAG" > "$O/export.log" 2>&1
grep -E -i "validation|guard|written|Elapsed|Maximum resident|error|Traceback" "$O/export.log" | sed "s#$PWD/##" | cut -c1-250
for s in ${SATS:-none}; do
  if [ "$s" = none ]; then sa=""; suf=""; else sa="--sat $s"; suf="_sat$s"; fi
  python -B swarm/M37/gb2_reduce.py "$TAG" --maxstage "$L" --noelim $sa > "$O/reduce$suf.log" 2>&1; tail -n 2 "$O/reduce$suf.log" | cut -c1-200
  f="swarm/M37/runs/${TAG}_raw${L}${suf}.ms"
  [ -f "$f" ] || { echo "missing $f"; ls swarm/M37/runs | grep "^${TAG}" | head; continue; }
  if [ "$MODE" = param ]; then opts="-P 1"; else opts="-g 2 ${MS_EXTRA:-}"; fi
  echo "== msolve $opts on $f"
  /usr/bin/time -v timeout "${MS_TIMEOUT:-80000}" msolve $opts -t "${SLURM_CPUS_PER_TASK:-16}" -v 2 -f "$f" \
      -o "$O/$(basename "$f").out" > "$O/msolve$suf.log" 2>&1
  grep -E "Elapsed|Maximum resident|Exit status" "$O/msolve$suf.log"; grep -iE "dimension|degree" "$O/msolve$suf.log" | tail -n 3
  echo "== answer (head)"; grep -v '^#' "$O/$(basename "$f").out" | head -c 800; echo
done
