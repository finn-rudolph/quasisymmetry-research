#!/usr/bin/env bash
# M79: end-of-budget analysis of all local runs (and the cluster copies in scratch/cl/ if present). From the repository
# root. Writes final_*.txt in swarm/M79/ (committed) and scratch/union.npy (git-ignored; sha256 in final_merge.txt).
set -u
D=swarm/M79
S=$D/scratch
SETS="$S/bfs_t1 $S/bfsB $S/bfsC $S/bfsD"
for c in $S/cl/bfs_s*; do [ -f "$c/known.npy" ] && SETS="$SETS $c"; done
PTS=""
for f in $S/probe_B1.npy $S/probe_B2.npy $S/probe_P3.npy $S/probe_P4.npy; do [ -f $f ] && PTS="$PTS $f"; done
export OMP_NUM_THREADS=1
SW_TIMEOUT=1800 swarm/sw run M79 $D/merge.py $SETS $PTS $D/prior/mono_run1_known.json --verify --conj --out $S/union.npy \
  > $D/final_merge.txt 2>&1
sha256sum $S/union.npy >> $D/final_merge.txt
SW_TIMEOUT=900 swarm/sw run M79 $D/overlap.py $D/prior/mono_run1_known.json $SETS $PTS > $D/final_overlap.txt 2>&1
for r in $SETS; do swarm/sw run M79 $D/stats.py $r; done > $D/final_stats.txt 2>&1
swarm/sw run M79 $D/realpts.py $S/union.npy > $D/final_realpts.txt 2>&1
grep -v "^runs" $D/final_merge.txt | tail -8
tail -1 $D/final_overlap.txt
