#!/usr/bin/env bash
# Referee rerun of M294's run_all.sh on copies (review/rerun/*.py write tables to scratch/M294_ref/).
set -u
cd "$(git rev-parse --show-toplevel)"
R=swarm/M294/review/rerun
export SW_MEM_GB=2
for spec in "free0" "free0 b3fun" "free0 betafun" "freen"; do
  set -- $spec
  tag=$1${2:+_$2}
  /usr/bin/time -a -o $R/times.log -f "$tag %e s" swarm/sw run M294 $R/$1.py ${2:-} > $R/$tag.out 2>&1 || echo "FAILED $tag"
done
for f in theorem1 cert1 vs_circle0 xcheck_x162 n0_restrict radial0 circle_fibre gs0; do
  /usr/bin/time -a -o $R/times.log -f "$f %e s" swarm/sw run M294 $R/$f.py > $R/$f.out 2>&1 || echo "FAILED $f"
done
SW_TIMEOUT=1800 /usr/bin/time -a -o $R/times.log -f "amb0 %e s" swarm/sw run M294 $R/amb0.py > $R/amb0.out 2>&1 || echo "FAILED amb0"
sha256sum scratch/M294_ref/free0_rows*.json
