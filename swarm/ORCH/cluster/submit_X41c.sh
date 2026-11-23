#!/bin/bash
# Orchestrator: submit X41's requests of 22 Nov 23:54-23:56 (swarm/X41/cluster/README.md, exact command strings) from
# the root of the cluster checkout: sigma10_hzero_unit_certificates (charts U, V), stage10_Qc_full_source (cases RS,
# JL). Logs per job in $O; the commands write their own outputs inside the checkout (swarm/X41/runs/).
set -eu
O=$HOME/orcd/scratch/orch/out/X41; mkdir -p "$O"
S=swarm/ORCH/cluster/shell_job.sbatch
sub() {  # cores mem hours name command
  sbatch --parsable -p mit_preemptable -c "$1" --mem="$2" -t "$3:00:00" -J "$4" -o "$O/$4.txt" $S X41 "$5"
}
for c in U V; do
  echo "hzero10_unit $c $(sub 1 16G 12 X41-h0unit-$c "PYTHONINTMAXSTRDIGITS=0 MALLOC_ARENA_MAX=2 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python -B swarm/X41/hzero10_unit_certificate.py --chart $c --rss-kb 14500000 --seconds 43000 > swarm/X41/runs/hzero10_unit_${c}_cluster.txt 2>&1")"
done
for c in RS JL; do
  echo "stage10_Qc $c $(sub 1 16G 48 X41-Qc-$c "MALLOC_ARENA_MAX=2 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python -B swarm/X41/stage10_Qc_generic.py --case $c --seconds 172000 --tag stage10_Qc_${c}_Q_cluster --replay > swarm/X41/runs/stage10_Qc_${c}_Q_cluster.txt 2>&1")"
done
