#!/usr/bin/env bash
# M41 cluster census job (run from the repository root, e.g. through swarm/ORCH/cluster/shell_job.sbatch M41 '...').
# usage: bash swarm/M41/cluster/census_job.sh PART P K k OUTDIR [POINTS [TAG]]
#   PART iia|i|iib; P prime; K slabs; k = slab index (or 'array': $SLURM_ARRAY_TASK_ID); OUTDIR on shared scratch;
#   POINTS a census.py --points spec (default all; e.g. hline:0 = the line h0 = 0, gline:-16,0 = g0 = -16 h0);
#   TAG a name for the point set in the output file name (default: none for all). Environment CEN_L: the stage.
# Regenerates M31's export once into OUTDIR/exp (swarm/M41/mkexport.py; byte-identical to the local copies, sha256 in
# swarm/M41/NOTES.md), then runs census.py on slab k of K of all parameter points (F_P^2 or F_P^3) with the sub-core on
# h0 = 0 and the stage-9 degree at every 50th point. Output: OUTDIR/<PART>[_TAG]_p<P>_L<L>.<k>-of-<K>.txt (one JSON line per
# point; restart-safe: a requeued job skips the points already written). Exit 0 when the slab is complete.
set -u
PART=$1; P=$2; K=$3; k=$4; OUT=$5; POINTS=${6:-all}; TAG=${7:-}
[ "$k" = array ] && k=${SLURM_ARRAY_TASK_ID:?no array index}
L=10; [ "$PART" = iib ] && L=9
L=${CEN_L:-$L}                     # environment CEN_L overrides the stage (e.g. CEN_L=9 for a stage-9 census)
mkdir -p "$OUT/exp"
EXP="$OUT/exp/${PART}.json"
if [ ! -s "$EXP" ]; then
  python swarm/M41/mkexport.py "$PART" "$EXP.tmp.$$" && mv -f "$EXP.tmp.$$" "$EXP" || exit 2
fi
WORK=${TMPDIR:-/tmp}/m41_${SLURM_JOB_ID:-$$}_${k}
mkdir -p "$WORK"
python swarm/M41/census.py --part "$PART" --p "$P" --L $L --points "$POINTS" --slab "$k/$K" --sub h0=0 --deg9 50 \
    --export "$EXP" --work "$WORK" --out "$OUT/${PART}${TAG:+_$TAG}_p${P}_L${L}.${k}-of-${K}.txt"
rc=$?
rm -rf "$WORK"
exit $rc
