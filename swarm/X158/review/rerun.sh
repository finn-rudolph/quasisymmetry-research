#!/usr/bin/env bash
# From repository root. Extract just X158, preserve sibling import paths.
set -eu
export SW_MEM_GB=2 SW_THREADS=1 SW_CORES=4-7 PYTHONDONTWRITEBYTECODE=1
work=$(mktemp -d swarm/X158/review/copy.XXXXXXXX)
git archive 6178d50 swarm/X158 | tar -x -C "$work"
for lane in X151 X152 X153 X159 X160; do
  ln -s "$PWD/swarm/$lane" "$work/swarm/$lane"
done
root=$work/swarm/X158
echo "Working copy $root"
for group in cubic bounded; do
  echo "$group"
  SECONDS=0
  sed "s|^root=swarm/X158$|root=$root|" "$root/replay.sh" | bash -s "$group"
  echo "$group took $SECONDS seconds"
done
