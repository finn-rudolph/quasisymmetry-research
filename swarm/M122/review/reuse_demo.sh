#!/usr/bin/env bash
# M122 referee: M122's lucert_auto.py reuses the RESULT lines of luprobe_D<D>_p<parity>.log WITHOUT checking that they
# belong to the same question (WHICH, --raw, --zero, --mult, --prime). Two different probes into one OUT_DIR:
#   1. line 0:1, degree 15, t2 = t3 = 0 (T4's case), --probe-only;
#   2. the same OUT_DIR, line 1:1 (another line), --probe-only: M120's lucert_auto.py (without --reuse-probe) probes
#      it; M122's reuses the log of run 1 and reports run 1's target for line 1:1.
# Run from the repository root: bash swarm/M122/review/reuse_demo.sh
set -u
cd "$(dirname "$0")/../../.." || exit 2
SC=swarm/M122/review/scratch_reuse
rm -rf "$SC"; mkdir -p "$SC"
RAW=swarm/M120/lane/raw29.json
run() { SW_MEM_GB=2 SW_TIMEOUT=900 swarm/sw run M122 "$@" 2>&1 | grep -v '^\[sw\]'; return "${PIPESTATUS[0]}"; }
run swarm/M122/lane/lucert_auto.py 0:1 15 $SC/m122 --raw $RAW --zero t2j1,t3j1 --threads 2 --probe-only > $SC/a1.txt; echo "M122 run 1 (line 0:1): status $? : $(grep -h 'target chosen\|^RESULT' $SC/a1.txt | tail -1)"
run swarm/M122/lane/lucert_auto.py 1:1 15 $SC/m122 --raw $RAW --zero t2j1,t3j1 --threads 2 --probe-only > $SC/a2.txt; echo "M122 run 2 (line 1:1, same OUT_DIR): status $? : $(grep -h 'reused' $SC/a2.txt | head -1 | cut -c1-60).. | $(grep -h 'target chosen\|^RESULT' $SC/a2.txt | tail -1)"
run swarm/M120/lane/lucert_auto.py 1:1 15 $SC/m120 --raw $RAW --zero t2j1,t3j1 --threads 2 --probe-only > $SC/b1.txt; echo "M120 (line 1:1, own OUT_DIR): status $? : $(grep -h 'target chosen\|^RESULT' $SC/b1.txt | tail -1)"
