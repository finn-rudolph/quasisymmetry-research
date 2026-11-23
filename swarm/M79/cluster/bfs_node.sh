#!/usr/bin/env bash
# M79 cluster task: orbit closure of M65's real E_T jet under a fixed set of h-plane loops (swarm/M79/bfs.py) on one
# node.  Rebuilds M70's exact cores into OUTROOT/tmp_s<SEED> (about 2 min on 4 cores) unless already there, then runs
# bfs.py with --resume: a preempted and requeued task continues from OUTROOT/bfs_s<SEED> (loops.json, known.npy,
# edges.jsonl) instead of starting over.
# usage (from the repository root): swarm/M79/cluster/bfs_node.sh SEED WORKERS MINUTES OUTROOT [RMIN RMAX]
set -eu
SEED=$1; W=$2; MIN=$3; OUT=$4; RMIN=${5:-0.2}; RMAX=${6:-3.0}
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH="$PWD${PYTHONPATH:+:$PYTHONPATH}"
TMP=$OUT/tmp_s$SEED
mkdir -p "$TMP"
echo "bfs_node: seed $SEED workers $W minutes $MIN r in [$RMIN, $RMAX]; restart count ${SLURM_RESTART_COUNT:-0}; $(date)"
if [ ! -f "$TMP/start_ET1.npy" ]; then
  export M70_TMP=$TMP
  python swarm/M70/qmodel.py 15 4
  python swarm/M79/tools/oddcore_q_copy.py
  python swarm/M70/evencore_q.py
  python swarm/M70/evencore_q.py --compose
  python swarm/M79/prior/start.py "$TMP" | tail -4
fi
python swarm/M79/bfs.py "$TMP" "$OUT/bfs_s$SEED" "$MIN" "$W" "$SEED" 14 "$RMIN" "$RMAX" --resume
echo "bfs_node: done $(date)"
