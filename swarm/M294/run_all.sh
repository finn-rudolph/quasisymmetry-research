#!/usr/bin/env bash
# M294: reproduce every transcript from the repository root. Row tables go to scratch/M294/ (regenerable).
# amb0.py takes about 5 minutes; everything else takes seconds to a minute.
set -e
mkdir -p scratch/M294
export SW_MEM_GB=2
swarm/sw run M294 swarm/M294/free0.py          > swarm/M294/free0.txt 2>&1
swarm/sw run M294 swarm/M294/free0.py b3fun    > swarm/M294/free0_b3fun.txt 2>&1
swarm/sw run M294 swarm/M294/free0.py betafun  > swarm/M294/free0_betafun.txt 2>&1
swarm/sw run M294 swarm/M294/freen.py          > swarm/M294/freen.txt 2>&1
for f in theorem1 cert1 vs_circle0 xcheck_x162 n0_restrict radial0 circle_fibre gs0; do
    swarm/sw run M294 swarm/M294/$f.py > swarm/M294/$f.txt 2>&1 || { echo "FAILED $f"; exit 3; }
done
SW_TIMEOUT=1800 swarm/sw run M294 swarm/M294/amb0.py > swarm/M294/amb0.txt 2>&1 || { echo "FAILED amb0"; exit 3; }
sha256sum scratch/M294/free0_rows*.json
