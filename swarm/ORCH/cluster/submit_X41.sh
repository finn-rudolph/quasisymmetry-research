#!/bin/bash
# Orchestrator: submit X41's requests sigma11_plane_dp, sigma10_affine_Q, sigma11_candidate_plane, sigma11_ratio_Q,
# sigma11_hzero_q, sigma11_guard_lines_q, sigma11_regular_plane (swarm/X41/cluster/README.md, exact command strings) from the root of the cluster checkout. Logs per
# job in $O; the commands write their own outputs inside the checkout (swarm/X41/runs/, swarm/X41/cluster/out/).
set -eu
O=$HOME/orcd/scratch/orch/out/X41; mkdir -p "$O" swarm/X41/cluster/out
S=swarm/ORCH/cluster/shell_job.sbatch
G=qslib/cluster/gen_solve.sh
PY='MALLOC_ARENA_MAX=2 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python -B'
sub() {  # name cores mem hours command
  sbatch --parsable -p mit_preemptable -c "$1" --mem="$2" -t "$3:00:00" -J "$4" -o "$O/$4.txt" $S X41 "$5"
}
for p in 65521 65519; do
  echo "plane_dp $p $(sub 16 128G 25 X41-s11plane-$p "$G -g 'python -B swarm/X41/parameter_inputs.py --stage 11 --prime $p --family plane --tag sigma11_plane_p$p' -t 84000 -j 16 -m 300 -G g2 -l 2 -o swarm/X41/cluster/out/sigma11_plane_p$p -- swarm/X41/cluster/inputs/sigma11_plane_p$p.ms")"
done
echo "affine10_Q $(sub 1 16G 48 X41-aff10Q "$PY swarm/X41/affine_gb.py --stage 10 --prime 0 --order dp --seconds 172000 --tag affine10_Q_cluster --candidate-relations --replay > swarm/X41/runs/affine10_Q_cluster.txt 2>&1")"
for p in 0 65521 65519; do
  echo "candidate11 $p $(sub 8 64G 25 X41-cand11-$p "$G -g 'python -B swarm/X41/candidate_plane.py --p $p --stage 11 --tag candidate11_p$p' -t 84000 -j 8 -m 300 -G g2 -e 3 -l 2 -o swarm/X41/cluster/out/candidate11_p$p -- swarm/X41/runs/candidate11_p$p.ms")"
done
for m in full conditional; do
  echo "ratio_$m $(sub 1 32G 48 X41-ratio-$m "$PY swarm/X41/scaled_generic_gb.py --model $m --order dp --seconds 172000 --tag sigma11_ratio_${m}_Q --replay > swarm/X41/runs/sigma11_ratio_${m}_Q.txt 2>&1")"
done
echo "hzero_Q $(sub 1 16G 48 X41-hzeroQ "$PY swarm/X41/guard_generic_gb.py --line hzero --order dp --seconds 172000 --tag sigma11_hzero_Q --replay > swarm/X41/runs/sigma11_hzero_Q.txt 2>&1")"
for l in g_m16 g_m8 g_2 g_8; do
  echo "guard_$l $(sub 1 16G 48 X41-guard-$l "$PY swarm/X41/guard_affine_gb.py --line $l --order dp --seconds 172000 --tag sigma11_${l}_Q --replay > swarm/X41/runs/sigma11_${l}_Q.txt 2>&1")"
done
for p in 0 65521 65519; do
  echo "regular11 $p $(sub 8 64G 25 X41-reg11-$p "$G -g 'python -B swarm/X41/regular_plane.py --p $p --tag regular11_p$p' -t 84000 -j 8 -m 300 -G g2 -e 3 -l 2 -o swarm/X41/cluster/out/regular11_p$p -- swarm/X41/cluster/inputs/regular11_p$p.ms")"
done
