#!/usr/bin/env bash
# Referee of M124: CERT21E's reading of LUPROBE21B's probe log. The luprobe part of LUPROBE21B's job output (from the
# first cc1 line through `K_D: total dimension 82`) as luprobe_D21_p1.log in an empty directory; then M124's
# lucert_auto.py --probe-only without and with --reuse-probe. Output: swarm/M124/review/route_test.txt
set -u
cd "$(dirname "$0")/../../.." || exit 2
SC=swarm/M124/scratch/review_route
rm -rf $SC && mkdir -p $SC/dir
L=rounds/R13/cluster_out/M120_LUPROBE21B/LUPROBE21B_31014721.txt
awk '/^cc1: warning/{p=1} p&&/^K_D: dimension/{exit} p' $L > $SC/dir/luprobe_D21_p1.log
{
echo "M124 referee: route test, $(date -Iseconds), commit $(git rev-parse --short HEAD); log lines: $(wc -l < $SC/dir/luprobe_D21_p1.log)"
for f in "" "--reuse-probe"; do
  echo "\$ lucert_auto.py univ 21 DIR --raw swarm/M120/lane/raw_m7.json --threads 2 --probe-only $f"
  SW_MEM_GB=2 swarm/sw run M124 swarm/M124/lane/lucert_auto.py univ 21 $SC/dir --raw swarm/M120/lane/raw_m7.json --threads 2 --probe-only $f 2>&1 | grep -v '^\[sw\]'
  echo "status ${PIPESTATUS[0]}"
done
echo "files in DIR afterwards: $(ls $SC/dir | tr '\n' ' ')"
git diff --quiet 4b27873 HEAD -- swarm/M120/lane/raw_m7.json && echo "raw_m7.json unchanged between 4b27873 (LUPROBE21B) and HEAD: $(sha256sum swarm/M120/lane/raw_m7.json | cut -c1-16).."
git diff --quiet fff1806 HEAD -- swarm/M124/lane && echo "swarm/M124/lane unchanged between fff1806 and HEAD"
} > swarm/M124/review/route_test.txt 2>&1
