#!/usr/bin/env bash
# M81 cluster task: the real arcs of E_T(R) through the certified real points over h = 1 (swarm/M81/arcs.py) on one
# node. Rebuilds M70's exact cores into OUTROOT/tmp (about 2 min, as swarm/M79/cluster/bfs_node.sh) unless already
# there, then tracks every start point of swarm/M81/starts.json of the class WHICH (dell, out, all) in both directions.
# A requeued task continues: arcs.py skips the start points already in its output file.
# usage (from the repository root): swarm/M81/cluster/arcs_node.sh WORKERS MAXSTEPS OUTROOT WHICH STOPDELL
set -eu
W=$1; MAXS=$2; OUT=$3; WHICH=$4; SD=$5
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH="$PWD${PYTHONPATH:+:$PYTHONPATH}"
TMP=$OUT/tmp
mkdir -p "$TMP"
echo "arcs_node: workers $W maxsteps $MAXS which $WHICH stopdell $SD; restart count ${SLURM_RESTART_COUNT:-0}; $(date)"
if [ ! -f "$TMP/Ncore_q.pkl" ]; then
  export M70_TMP=$TMP
  python swarm/M70/qmodel.py 15 4
  python swarm/M79/tools/oddcore_q_copy.py
  python swarm/M70/evencore_q.py
  python swarm/M70/evencore_q.py --compose
fi
export M81_TMP=$TMP M81_STOPDELL=$SD
python swarm/M81/arcs.py swarm/M81/starts.json "$OUT/arcs_${WHICH}_sd${SD}.jsonl" "$W" "$MAXS" "$WHICH"
echo "arcs_node: done $(date)"
