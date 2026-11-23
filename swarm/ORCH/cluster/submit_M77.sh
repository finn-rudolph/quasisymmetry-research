#!/bin/bash
# Orchestrator: M77/Q2PLANE (swarm/M77/MISSION.md, "What is wanted" item 1; the prior-art checker's generator): the
# full-fibre second-order system with h0, g0 symbolic and the chart guard, one job per prime. Run from the root of the
# cluster checkout. Answers in $O/Q2PLANE_<P>/. Expected target sha256 in swarm/M77/MISSION.md.
set -eu
O=$HOME/orcd/scratch/orch/out/M77; mkdir -p "$O"
S=swarm/ORCH/cluster/shell_job.sbatch
for P in 65521 65519; do
  D=$O/Q2PLANE_$P; mkdir -p "$D"
  echo "$P $(sbatch --parsable -p mit_preemptable -c 32 --mem=380G -t 25:00:00 --exclude=node1305 -J M77-q2plane-$P -o "$D/job.log" $S M77 \
    "qslib/cluster/gen_solve.sh -g 'python -B swarm/M77/prior/q2build.py 10 $D/q2_L10.pkl && NORUN=1 MSPATH=$D/m77_q2_p$P.ms python -B swarm/M77/prior/q2ms.py $D/q2_L10.pkl $P sym sym' -G g1 -j 32 -t 80000 -o $D -- $D/m77_q2_p$P.ms")"
done
