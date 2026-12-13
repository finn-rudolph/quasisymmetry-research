#!/usr/bin/env bash
set -euo pipefail
d=swarm/X157
replay=$(mktemp -d "$d/review/pilot.XXXXXX")
trap 'rm -r "$replay"' EXIT
export SW_MEM_GB=2 SW_THREADS=1 SW_CORES=12-15 TIMEFORMAT='elapsed %3R'
for f in pilot deform
do
  cp "$d/brief/$f.py" "$replay/"
  time swarm/sw run X157 "$replay/$f.py" | cmp "$d/brief/$f.txt" -
  echo "$f matched"
done
