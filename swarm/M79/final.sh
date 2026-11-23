#!/usr/bin/env bash
# M79: end-of-budget analysis of all local runs and the cluster copies in scratch/cl/. From the repository root.
# Writes final_*.txt in swarm/M79/ (committed) and scratch/union_final.npy (git-ignored; sha256 in final_merge.txt).
set -u
D=swarm/M79
S=$D/scratch
SETS="$S/bfs_t1 $S/bfsB $S/bfsC $S/bfsD $S/bfsE"
for c in $S/cl/bfs_s*; do [ -f "$c/known.npy" ] && SETS="$SETS $c"; done
PTS=""
for f in $S/probe_B1.npy $S/probe_B2.npy $S/probe_P3.npy $S/probe_P4.npy; do [ -f $f ] && PTS="$PTS $f"; done
export OMP_NUM_THREADS=1
SW_TIMEOUT=2400 SW_MEM_GB=5 swarm/sw run M79 $D/merge.py $SETS $PTS $D/prior/mono_run1_known.json --conj \
  --verify-sample=2000 --out $S/union_final.npy > $D/final_merge.txt 2>&1
sha256sum $S/union_final.npy >> $D/final_merge.txt
for c in $S/cl/bfs_s*; do swarm/sw run M79 $D/satfit.py $c/progress.txt 2000; done > $D/final_satfit.txt 2>&1
swarm/sw run M79 $D/realpts.py $S/union_final.npy > $D/final_realpts.txt 2>&1
grep -v "^runs" $D/final_merge.txt | tail -12
grep "D_h" $D/final_satfit.txt
head -1 $D/final_realpts.txt
