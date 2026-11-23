#!/bin/bash
# Orchestrator: submit X41's requests of 22 Nov 21:30-22:13 (swarm/X41/cluster/README.md, exact command strings) from
# the root of the cluster checkout: the RUR recovery wrapper (sigma11_rur_newton after job 30126901 failed on Python's
# 4300-digit limit at k1024; resumes the job's k512 checkpoint), sigma11_module_Q, sigma11_rank_cover9,
# sigma11_T_actual_plane (three characteristics). Logs per job in $O; the commands write their own outputs inside the
# checkout (swarm/X41/runs/, swarm/X41/cluster/out/).
set -eu
O=$HOME/orcd/scratch/orch/out/X41; mkdir -p "$O" swarm/X41/cluster/out
S=swarm/ORCH/cluster/shell_job.sbatch
G=qslib/cluster/gen_solve.sh
sub() {  # cores mem hours name command
  sbatch --parsable -p mit_preemptable -c "$1" --mem="$2" -t "$3:00:00" -J "$4" -o "$O/$4.txt" $S X41 "$5"
}
echo "rur_safe $(sub 1 16G 12 X41-rursafe "bash swarm/X41/cluster/run_rur_lift_safe.sh")"
echo "module_Q $(sub 1 16G 48 X41-moduleQ "OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python -B swarm/X41/module_gb.py --execute-generated --tag module_Q_generic_v2 --allow-generic --seconds 171000 --rss-mb 14000 --replay > swarm/X41/runs/module_Q_generic_v2.cluster.txt 2>&1")"
echo "rank_cover9 $(sub 1 16G 12 X41-rankcov9 "timeout 43000s env PYTHONINTMAXSTRDIGITS=0 MALLOC_ARENA_MAX=2 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python -B swarm/X41/generic_rank_cover.py --resultant-index 9 --light-mb 0 > swarm/X41/runs/generic_rank_cover_resultant_9_cluster.txt 2>&1")"
for p in 0 65521 65519; do
  echo "T_actual_plane $p $(sub 8 64G 25 X41-Tplane-$p "$G -g 'python -B swarm/X41/T_point_inputs.py --prime $p' -t 84000 -j 8 -m 300 -G g2 -e 7 -l 2 -o swarm/X41/cluster/out/T_actual_plane_p$p -- swarm/X41/cluster/inputs/T_actual_plane_p$p.ms")"
done
