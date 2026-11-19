#!/usr/bin/env bash
# M41: submit census array jobs on a line of parameter space (one array per prime; slabs of about 40 min).
# usage (repository root, login node): bash swarm/M41/cluster/submit_lines.sh PART OUTDIR POINTS TAG SEC P1 [P2 ...]
#   POINTS as census.py --points (hline:0 = the line h0 = 0; gline:C,D = the line g0 = C h0 + D); TAG names the
#   output files; SEC = estimated seconds per point (sets the number of slabs).
set -u
PART=$1; OUT=$2; POINTS=$3; TAG=$4; SEC=$5; shift 5
mkdir -p "$OUT/log"
for P in "$@"; do
  K=$(python3 -c "import math; print(max(1, math.ceil($P * $SEC / 2400)))")
  sbatch -p mit_preemptable -c 1 --mem=3G -t 03:00:00 --array=0-$((K - 1)) -J "M41_${PART}_${TAG}_$P" \
      -o "$OUT/log/%x_%a.out" swarm/ORCH/cluster/shell_job.sbatch M41 \
      "bash swarm/M41/cluster/census_job.sh $PART $P $K array $OUT $POINTS $TAG"
done
