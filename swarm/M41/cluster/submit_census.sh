#!/usr/bin/env bash
# M41: submit census array jobs (one array per prime; slabs of about 40 min; 1 core, 3G each; restart-safe).
# usage (repository root, login node): bash swarm/M41/cluster/submit_census.sh PART OUTDIR P1 [P2 ...]
#   PART iia: stage 10 over F_P^2;  i: stage 10 over F_P^3;  iib: stage 9 over F_P^2 (control)
#   environment: SLAB_SEC = planned seconds per slab (default 2400), TLIM = time limit per task (default 03:00:00)
set -u
PART=$1; OUT=$2; shift 2
mkdir -p "$OUT/log"
for P in "$@"; do
  K=$(python3 -c "
import math
p = $P
s = {'iia': 0.8 * p * (p - 1) + 8 * (p - 1), 'i': 0.25 * p * (p - 1) ** 2 + 1.3 * (p - 1) ** 2, 'iib': 0.05 * p * p}['$PART']
print(max(1, math.ceil(s / ${SLAB_SEC:-2400})))")
  sbatch -p mit_preemptable -c 1 --mem=3G -t ${TLIM:-03:00:00} --array=0-$((K - 1)) -J "M41_${PART}_$P" \
      -o "$OUT/log/%x_%a.out" swarm/ORCH/cluster/shell_job.sbatch M41 \
      "bash swarm/M41/cluster/census_job.sh $PART $P $K array $OUT"
done
