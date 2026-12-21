#!/bin/bash
#SBATCH -N 1
#SBATCH --exclude=node1305,node4802,node4803,node4100-c1,node5702-c1,node5800-c1,node2629,node2016,node2008,node2009
# Orchestrator: generate lane inputs with a lane's Python generator on a compute node, then submit one
# msolve_job.sbatch per exported .ms file. Usage, from the root of a checkout of branch swarm:
#   sbatch -p mit_preemptable -c 4 --mem=32G -t 04:00:00 -J gen-<tag> -o <outdir>/gen_<tag>.out \
#       swarm/ORCH/cluster/gen_then_solve.sbatch <lane> <indir> <outdir> "<solver sbatch options>" <generator.py> [args...]
# The generator is called with "--export <indir>" appended (flag name from $EXPORT_FLAG, default --export) and must
# print "EXPORTED <file> ...".
set -u
LANE=$1; IN=$2; OUT=$3; SOPTS=$4; shift 4
source /etc/profile.d/modules.sh 2>/dev/null || true
module load miniforge >/dev/null 2>&1
eval "$(conda shell.bash hook)"; conda activate qs
export PYTHONPATH=$PWD/swarm/$LANE:$PWD PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=${SLURM_CPUS_PER_TASK:-4}
mkdir -p "$IN" "$OUT"
EF=${EXPORT_FLAG:---export}
echo "gen start $(date -Is) on $(hostname): python $* $EF $IN"
python "$@" "$EF" "$IN" 2>&1 | tee "$OUT/gen_${SLURM_JOB_ID:-x}.log" | grep -E "EXPORTED|CORE|Error|error" | cut -c1-300
grc=${PIPESTATUS[0]}
for f in $(grep -o 'EXPORTED [^ ]*' "$OUT/gen_${SLURM_JOB_ID:-x}.log" | cut -d' ' -f2); do
  tag=${LANE}_$(basename "${f%.ms}")
  id=$(sbatch --parsable $SOPTS -J "$tag" -o "$OUT/$tag.slurm.out" swarm/ORCH/cluster/msolve_job.sbatch "$f" "$OUT" "$tag" 85800)
  echo "SUBMITTED $tag $id"
done
echo "gen end $(date -Is) rc=$grc"
exit $grc   # the generator's status: afternotok fires on a failure (rules cleanup 11-24)
