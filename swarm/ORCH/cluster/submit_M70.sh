#!/bin/bash
# Orchestrator: submit M70's requests ET_LINES, ET_PLANES, ET_H0 (swarm/M70/cluster/README.md) from the root of the
# cluster checkout, one job per target, each with its own output directory (the generator builds its cores in OUT/tmp).
set -eu
O=$HOME/orcd/scratch/orch/out/M70
S=swarm/ORCH/cluster/shell_job.sbatch
G=qslib/cluster/gen_solve.sh
sub() {  # name cores hours outdir gen-targets "gen_solve options" target-files...
  local name=$1 c=$2 h=$3 out=$4 gt=$5 opts=$6; shift 6
  local tf=""; for t in "$@"; do tf="$tf $out/$t"; done
  mkdir -p "$out"
  sbatch --parsable -p mit_preemptable -c "$c" --mem=380G -t "$h:00:00" -J "$name" -o "$out/job.txt" $S M70 \
    "$G -g 'bash swarm/M70/cluster/gen_targets.sh $out $gt' $opts -o $out --$tf"
}
echo "ETL-L43 $(sub M70-ETL-L43 16 25 $O/ET_LINES/L43 L43 '-t 80000 -j 16 -m 2000 -G solve' L43.ms)"
echo "ETL-L31 $(sub M70-ETL-L31 16 25 $O/ET_LINES/L31 L31 '-t 80000 -j 16 -m 2000 -G solve' L31.ms)"
echo "ETP-P43 $(sub M70-ETP-P43 32 48 $O/ET_PLANES/P43 P43 '-t 160000 -j 32 -m 2000 -G g2 -e 10' P43.ms)"
echo "ETP-P31 $(sub M70-ETP-P31 32 48 $O/ET_PLANES/P31 P31 '-t 160000 -j 32 -m 2000 -G solve' P31.ms)"
echo "ETH0-65521 $(sub M70-ETH0-65521 16 25 $O/ET_H0/p65521 H0_65521 '-t 80000 -j 16 -m 2000 -G g1' h0_ET0_p65521.ms)"
echo "ETH0-65519 $(sub M70-ETH0-65519 16 25 $O/ET_H0/p65519 H0_65519 '-t 80000 -j 16 -m 2000 -G g1' h0_ET0_p65519.ms)"
echo "ETH0-ctl $(sub M70-ETH0-ctl 16 25 $O/ET_H0/ctl65521 H0_65521 '-t 80000 -j 16 -m 2000 -G g1' h0_control_p65521.ms)"
