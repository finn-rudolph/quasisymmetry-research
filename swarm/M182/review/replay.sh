#!/bin/bash
set -euo pipefail
export SW_MEM_GB=2 SW_THREADS=4 SW_CORES=0-3 MALLOC_ARENA_MAX=2
d=swarm/M182
r=$d/review/scratch/replay
mkdir -p "$r"/{frozen,scratch} "$r"/../X166
cp "$d"/*.{py,c,json} "$r"/
cp "$d"/frozen/metric.py "$r"/frozen/
cp swarm/X166/example.json "$r"/../X166/
test -e "$r"/scratch/public || ln -s "$PWD/$d/scratch/public" "$r"/scratch/public
(cd "$d/scratch/public"; awk 'length($1)==64{print $1"  "$2}' ../../INBOX.md | sha256sum -c -)
git show 71e6ad3:swarm/X166/metric.py | cmp - "$d"/frozen/metric.py
for i in analyze:analysis domain:domain perseg:perseg; do
  time swarm/sw run M182 "$r"/"${i%:*}".py $([ "$i" != perseg:perseg ] || echo QHb5 HSX LS54) > "$r"/"${i#*:}".txt
  diff -u "$d"/"${i#*:}".txt "$r"/"${i#*:}".txt
done
time swarm/sw run M182 "$r"/test_direct.py
time swarm/sw run M182 "$r"/test_t23.py QHb5
time swarm/sw run M182 -u "$r"/t23.py t3 fresh_t3.json QHb5 base
diff -q "$r"/fresh_t3.json "$d"/t3_QHb5.json
echo "Byte comparisons passed"
