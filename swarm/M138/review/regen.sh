#!/bin/bash
# M138 referee: regenerate the stage-11 cores (65521 and 65519) and the plane restriction into $S; check hashes.
# usage: bash swarm/M138/review/regen.sh S   (repository root; each step through swarm/sw run on cores 4-7)
set -eu
S=$1; mkdir -p "$S"
RUN="env SW_CORES=4-7 SW_MEM_GB=4 SW_TIMEOUT=1800 swarm/sw run M138"
RAW=swarm/M88/scratch/gen3/raw_L11_sss.json
sha256sum $RAW
for P in 65521 65519; do
  [ -f $S/core_all_$P.pkl ] || /usr/bin/time -f "core60 $P: %e s, %M KB" $RUN swarm/M60/core60.py $RAW $P t u v $S/core_all_$P.pkl --order lin | tail -3
  $RUN swarm/M138/corehash.py $S/core_all_$P.pkl
  $RUN swarm/X69/brief/restrict.py $S/core_all_$P.pkl 3:1:5:2:7:4 $S/core_plane_$P.pkl
  $RUN swarm/M138/corehash.py $S/core_plane_$P.pkl
done
