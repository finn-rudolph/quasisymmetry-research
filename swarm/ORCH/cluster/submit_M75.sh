#!/bin/bash
# Orchestrator: M75/LEAVES (swarm/M75/REVIEW.md, Open ends 1; the referee's generator swarm/M75/review/leaf_gen.py):
# one job per leaf and prime (leaves 20-27 at 65521, 19-28 at 65519; the others were run locally, UNIT), plus the
# optional whole chart (leaf 0) at both primes. Run from the root of the cluster checkout. Answers in $O/LEAVES_<P>_<K>/.
set -eu
O=$HOME/orcd/scratch/orch/out/M75; mkdir -p "$O"
S=swarm/ORCH/cluster/shell_job.sbatch
leaf() {  # P K cores mem hours timeout
  local D=$O/LEAVES_$1_$2; mkdir -p "$D"
  sbatch --parsable -p mit_preemptable -c "$3" --mem="$4" -t "$5:00:00" --exclude=node1305 -J "m75leaf_$1_$2" -o "$D/job.log" $S M75 \
    "qslib/cluster/gen_solve.sh -g 'python -B swarm/M75/review/leaf_gen.py $1 $D 10 $2' -G g1 -m 2000 -j $3 -t $6 -o $D -- $D/m75_leaf_p$1_L10_$2.ms"
}
for K in 20 21 22 23 24 25 26 27; do echo "65521 $K $(leaf 65521 $K 4 8G 3 7200)"; done
for K in 19 20 21 22 23 24 25 26 27 28; do echo "65519 $K $(leaf 65519 $K 4 8G 3 7200)"; done
for P in 65521 65519; do echo "$P 0 $(leaf $P 0 16 128G 24 84000)"; done
