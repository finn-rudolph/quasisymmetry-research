#!/usr/bin/env bash
# M50 step 2: qexp vs e50 at p0 + 3 random points (P = 2147483629), one point at a second prime, two negative controls.
cd "$(dirname "$0")/../.." || exit 1
OUT=swarm/M50/runs/step2.txt
date '+%F %T' > $OUT
for pt in 1,-2,3/2 7/3,11/5,-13/6 -17/9,23/7,5/12 29/8,-31/10,19/13; do
  SW_TIMEOUT=600 swarm/sw run M50 swarm/M50/cmp2.py $pt 2>&1 | grep -v '^\[sw\]' >> $OUT
done
SW_TIMEOUT=600 swarm/sw run M50 swarm/M50/cmp2.py 7/3,11/5,-13/6 2147483587 2>&1 | grep -v '^\[sw\]' >> $OUT
for f in c3_7 c3_4; do
  echo "NEGATIVE CONTROL M50_FAULT=$f (Re c_3 doubled at X^${f#c3_})" >> $OUT
  M50_FAULT=$f SW_TIMEOUT=600 swarm/sw run M50 swarm/M50/cmp2.py 7/3,11/5,-13/6 2>&1 | grep -v '^\[sw\]' >> $OUT
done
date '+%F %T' >> $OUT
