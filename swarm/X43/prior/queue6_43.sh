#!/usr/bin/env bash
# Last updated 2026-11-26 17:09 by the prior-art check X43 (Claude Opus 5.5)
# X43 first test, part F: vtP at guard weights 8 and 2 (g1 and g4 ran out of memory at 3 GB); waits for queue5.
set -u
S=swarm/X43/scratch
timeout 900 bash -c "until grep -q '== done' $S/queue5_log.txt; do sleep 5; done"
r() { local inp=$1 tag=$2 to=$3; shift 3
  SW_TIMEOUT=$((to + 60)) SW_MEM_GB=3 swarm/sw run X43 swarm/X43/prior/run43.py $inp $tag --threads 2 --timeout $to "$@" 2>&1 | grep RUN43; }
echo "== queue6 $(date)"
r $S/units/vtP_g6line_g8.ms vtP_g8 300 --mode g2 && SW_TIMEOUT=1800 SW_MEM_GB=3 swarm/sw run X43 swarm/X43/prior/cert43.py $S/units/vtP_g6line_g8.ms 'T*W' 1 2>&1 | grep CERT43
r $S/units/vtP_g6line_g2.ms vtP_g2 300 --mode g2
echo "== done $(date)"
