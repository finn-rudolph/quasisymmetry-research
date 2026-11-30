#!/usr/bin/env bash
# Referee of M124: two ways M124's lucert_auto.py still reuses another question's RESULT lines from a log WITHOUT
# question key (M120's or M122's code), both only with --reuse-probe (REVIEW, Errors 1, 2). Line 0:1 / 1:1, degree 16,
# raw29.json. Output: swarm/M124/review/reuse_holes.txt
set -u
cd "$(dirname "$0")/../../.." || exit 2
SC=swarm/M124/scratch/review_reuse
rm -rf $SC && mkdir -p $SC
RAW=swarm/M120/lane/raw29.json
run() { SW_MEM_GB=2 swarm/sw run M124 "$@" 2>&1 | grep -v '^\[sw\]'; return "${PIPESTATUS[0]}"; }
ans() { grep -h 'target chosen\|^RESULT' "$1" | sed "s#$SC/##g" | cut -c1-160; }
{
echo "M124 referee: reuse holes, $(date -Iseconds), commit $(git rev-parse --short HEAD)"
echo "== E1: --newvars is not compared for key-less logs"
run swarm/M120/lane/lucert_auto.py 0:1 16 $SC/nv16 --raw $RAW --zero t2j1,t3j1 --newvars z --threads 3 --probe-only > $SC/a.txt; ra=$?
echo "A  M120's code, line 0:1 D16 --zero t2j1,t3j1 --newvars z (status $ra): $(ans $SC/a.txt)"
run swarm/M124/lane/lucert_auto.py 0:1 16 $SC/own16 --raw $RAW --zero t2j1,t3j1 --threads 3 --probe-only > $SC/b.txt; rb=$?
echo "B  M124's code, the same without --newvars, own directory (status $rb, the true answer): $(ans $SC/b.txt)"
run swarm/M124/lane/lucert_auto.py 0:1 16 $SC/nv16 --raw $RAW --zero t2j1,t3j1 --threads 3 --probe-only --reuse-probe > $SC/c.txt; rc=$?
echo "B' M124's code, without --newvars, in A's directory with --reuse-probe (status $rc): $(ans $SC/c.txt)"
echo "== E2: a key-less run without a header line is not checked"
mkdir -p $SC/nohead
grep -v ', zero (' $SC/own16/luprobe_D16_p1.log | grep -v '^=== start' > $SC/nohead/luprobe_D16_p1.log
echo "log: line 0:1's degree-16 log with its header line and its '=== start' line removed ($(wc -l < $SC/nohead/luprobe_D16_p1.log) lines)"
run swarm/M124/lane/lucert_auto.py 1:1 16 $SC/own11 --raw $RAW --zero t2j1,t3j1 --threads 3 --probe-only > $SC/d.txt; rd=$?
echo "C  M124's code, line 1:1 D16 --zero t2j1,t3j1, own directory (status $rd, the true answer): $(ans $SC/d.txt)"
run swarm/M124/lane/lucert_auto.py 1:1 16 $SC/nohead --raw $RAW --zero t2j1,t3j1 --threads 3 --probe-only --reuse-probe > $SC/e.txt; re=$?
echo "C' M124's code, line 1:1 D16 in that directory with --reuse-probe (status $re): $(ans $SC/e.txt)"
} > swarm/M124/review/reuse_holes.txt 2>&1
cat swarm/M124/review/reuse_holes.txt
