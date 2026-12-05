#!/usr/bin/env bash
# Referee batch: the level-6 unit at r=-1/2 at several random points, and the level-5/6 h^2 residues at several r.
cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)" || exit 1
out=swarm/X87/review/s2
run() { tag=$1; shift; t0=$(date +%s)
  SW_CORES=8-11 SW_MEM_GB=3 SW_TIMEOUT=2400 swarm/sw run X87 $out/m23_pole2.py "$@" > "$out/m23_pole2_$tag.txt" 2>&1
  echo "$tag ($*): exit $?, $(( $(date +%s) - t0 )) s" >> "$out/batch_times.txt"; }
: > "$out/batch_times.txt"
run unit_s2 --r=-1/2 --nu=-2/7 --seed 2
run unit_s3 --r=-1/2 --nu=5 --seed 3
run unit_s4 --r=-1/2 --nu=11/3 --seed 4
for spec in "r1:-3:7/2:11" "r2:1/5:-3:12" "r3:-7/4:2/9:13" "r4:3/2:-1:14" "r5:-1/3:4/3:15" "r6:-1:5/3:16" "r7:-1/2:-7/5:17"; do
  IFS=: read tag r nu sd <<< "$spec"
  run res_$tag --r=$r --nu=$nu --S 4 --deg 5 --seed $sd
done
echo ALLDONE >> "$out/batch_times.txt"
