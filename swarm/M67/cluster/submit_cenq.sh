#!/bin/bash
# Orchestrator: submit M67/CENQ (see README.md) from the root of the cluster checkout. Prints the job ids.
set -eu
OUT=$HOME/orcd/scratch/orch/out/M67; mkdir -p "$OUT"
S=swarm/ORCH/cluster/shell_job.sbatch
prep=$(sbatch --parsable -p mit_preemptable -c 1 --mem=8G -t 00:30:00 -J M67-cenqprep -o "$OUT/CENQ_prep.txt" $S M67 \
  'python3 -c "import sys; sys.path.insert(0, \"swarm/M46\"); import m46lib; c = m46lib.load_core(\"stage10\"); print(\"core rows\", len(c))"')
echo "prep $prep"
ids=""
for p in 53 59 61 67 71 73 79 83 89 97 101 103 107 109 113; do
  j=$(sbatch --parsable -p mit_preemptable -c 32 --mem=64G -t 08:00:00 --dependency=afterok:$prep -J M67-cenq-$p \
      -o "$OUT/CENQ_p$p.txt" $S M67 \
      "export OMP_NUM_THREADS=1; W=/tmp/m67_cenq_\${SLURM_JOB_ID}_$p; python3 swarm/M67/prior/i24_census.py $p 32 \$W; rc=\$?; rm -rf \$W; exit \$rc")
  echo "p$p $j"; ids="$ids:$j"
done
s=$(sbatch --parsable -p mit_preemptable -c 1 --mem=1G -t 00:05:00 --dependency=afterany$ids -J M67-cenqdone \
    -o "$OUT/CENQ_done.txt" $S M67 'echo sentinel')
echo "sentinel $s"
