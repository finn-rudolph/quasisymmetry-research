#!/usr/bin/env bash
# M141: the full p = 7 census on the workstation, 49 slices (b20, b02 fixed per slice), sequential.
cd "$(dirname "$0")/../../.."
for s in $(seq 0 48); do
  f=swarm/M141/lane/scratch/p7/s$s.json
  [ -s "$f" ] && continue
  SW_TIMEOUT=900 SW_MEM_GB=2 swarm/sw run M141 swarm/M141/lane/census.py --p 7 --K 30 --nslices 49 --slice $s \
    --hbatch 800 --out "$f" > swarm/M141/lane/scratch/p7/s$s.log 2>&1
done
echo P7 DONE
