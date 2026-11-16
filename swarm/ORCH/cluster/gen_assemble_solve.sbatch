#!/bin/bash
#SBATCH -N 1
#SBATCH --exclude=node1305
# Orchestrator: run a lane's generator (prints "EXPORTED <manifest>.solver.json" lines whose manifests list chunked
# msolve inputs under key "stream"), assemble and hash-check each input, and submit one msolve_job.sbatch per input.
# Usage, from the root of a checkout of branch swarm:
#   sbatch -p mit_preemptable -c 1 --mem=48G -t 02:00:00 -J <name> -o <out> swarm/ORCH/cluster/gen_assemble_solve.sbatch \
#       <lane> <indir> <outdir> "<solver sbatch options>" <generator.py> [args...]
set -u
LANE=$1; IN=$2; OUT=$3; SOPTS=$4; shift 4
source /etc/profile.d/modules.sh 2>/dev/null || true
module load miniforge >/dev/null 2>&1
eval "$(conda shell.bash hook)"; conda activate qs
export PYTHONPATH=$PWD/src:$PWD/swarm/$LANE PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=${SLURM_CPUS_PER_TASK:-1}
mkdir -p "$IN" "$OUT"
LOG=$OUT/gen_${SLURM_JOB_ID:-x}.log
echo "gen start $(date -Is) on $(hostname): python -B $*"
/usr/bin/time -v -o "$LOG.time" python -B "$@" > "$LOG" 2>&1; rc=$?
echo "generator rc=$rc $(date -Is)"; grep -E 'Maximum resident|Elapsed' "$LOG.time"; grep -E 'EXPORTED|Error|error|assert' "$LOG" | cut -c1-300
for man in $(grep -o 'EXPORTED [^ ]*\.solver\.json' "$LOG" | cut -d' ' -f2); do
  tag=${LANE}_$(basename "${man%.solver.json}")
  python -B swarm/ORCH/cluster/assemble_stream.py "$man" "$IN/$tag.ms" || { echo "assembly failed for $man"; continue; }
  id=$(sbatch --parsable $SOPTS -J "$tag" -o "$OUT/$tag.slurm.out" swarm/ORCH/cluster/msolve_job.sbatch "$IN/$tag.ms" "$OUT" "$tag" 0)
  echo "SUBMITTED $tag $id"
done
echo "gen end $(date -Is)"
