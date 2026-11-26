#!/usr/bin/env bash
# Last updated 2026-11-26 17:05 by the prior-art check X43 (Claude Opus 5.5)
# X43 first test, part E: the v-corner vtP (theta = T W, localised at T = W = 0) on g0 = 6, plain and guard-weighted,
# then the certificate D(t) from the weighted basis (cert43.py). Waits for queue3.
set -u
S=swarm/X43/scratch
timeout 1500 bash -c "until grep -q '== done' $S/queue3_log.txt; do sleep 10; done"
r() { local inp=$1 tag=$2 to=$3; shift 3
  SW_TIMEOUT=$((to + 60)) SW_MEM_GB=3 swarm/sw run X43 swarm/X43/prior/run43.py $inp $tag --threads 2 --timeout $to "$@" 2>&1 | grep RUN43; }
echo "== queue5 $(date)"
r $S/units/vtP_g6line_g4.ms vtP_g4 300 --mode g2
SW_TIMEOUT=1800 SW_MEM_GB=3 swarm/sw run X43 swarm/X43/prior/cert43.py $S/units/vtP_g6line_g4.ms 'T*W' 1 2>&1 | grep CERT43
r $S/units/vtP_g6line_g1.ms vtP_g1 300 --mode g2
echo "== done $(date)"
