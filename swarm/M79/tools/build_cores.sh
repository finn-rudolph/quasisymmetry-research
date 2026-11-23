#!/usr/bin/env bash
# M79: rebuild M70's exact cores into swarm/M79/scratch/tmp (about 2 min). Run from the repository root.
set -e
export M70_TMP=swarm/M79/scratch/tmp
mkdir -p $M70_TMP
swarm/sw run M79 swarm/M70/qmodel.py 15 4
swarm/sw run M79 swarm/M79/tools/oddcore_q_copy.py
swarm/sw run M79 swarm/M70/evencore_q.py
swarm/sw run M79 swarm/M70/evencore_q.py --compose
sha256sum $M70_TMP/*.pkl
