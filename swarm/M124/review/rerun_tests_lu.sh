#!/usr/bin/env bash
# M122: tests of the LU file of the certificate step (swarm/M124/lane/maccert.py with swarm/M124/lane/dixon_abcd.c):
# kills during the lifting, a damaged LU file, and the chain M122 --probe-only -> M122 certificate step. The reference
# certificate is M120's uninterrupted lucert_auto.py on the line b = 0, t2 = t3 = 0, degree 15.
# Run from the repository root:  bash swarm/M124/tests/run_tests_lu.sh   (summary: swarm/M124/tests/results_lu.txt)
set -u
cd "$(dirname "$0")/../../.." || exit 2
SC=swarm/M124/scratch/review_tests_lu
rm -rf "$SC"; mkdir -p "$SC"
RES=swarm/M124/review/rerun_results_lu.txt
: > "$RES"
RAW=swarm/M120/lane/raw29.json
run() { SW_MEM_GB=2 SW_TIMEOUT=900 swarm/sw run M124 "$@" 2>&1 | grep --line-buffered -v '^\[sw\]'; return "${PIPESTATUS[0]}"; }   # line-buffered: the kill tests wait for lines
say() { echo "$*" | tee -a "$RES"; }
check() { if "$@" >/dev/null 2>&1; then echo PASS; else echo FAIL; fi; }
say "M124 copy of M122's LU-file tests T7-T11 on M124's lane code, $(date -Iseconds), commit $(git rev-parse --short HEAD)"

run swarm/M120/lane/lucert_auto.py 0:1 15 $SC/ref --raw $RAW --zero t2j1,t3j1 --threads 2 --batch 100 > $SC/ref.txt
H0=$(sha256sum $SC/ref/*.cert | cut -c1-64)
say "reference (M120 lucert_auto.py, uninterrupted): $(grep -h '^CERTIFICATE OK' $SC/ref.txt | cut -c1-70)..; sha256 ${H0:0:16}.."
cp $SC/ref/cols_D15_p1.txt $SC/cols.txt

mc() {   # mc NAME CKPT_EVERY BATCH: M122's maccert.py on the reference's pivot columns, work directory $SC/NAME/work
    echo "swarm/M124/lane/maccert.py 0:1 15 k^2*s^11*r2 $SC/$1/cert.cert --raw $RAW --zero t2j1,t3j1 --prime 2147483647 --threads 2 --solver abcd --batch $3 --ckpt-every $2 --work $SC/$1/work --cols $SC/cols.txt"
}
killrun() {   # killrun NAME PATTERN: wait for PATTERN in NAME's first log, then SIGKILL maccert.py and dixon_abcd
    timeout 120 bash -c "until grep -q '$2' $SC/$1/run1.txt 2>/dev/null; do sleep 0.02; done"
    PIDS=$(pgrep -f "maccert.py 0:1 15 k\^2\*s\^11\*r2 $SC/$1/cert.cert"; pgrep -f "$SC/$1/work/dixon_abcd")
    kill -9 $PIDS 2>/dev/null; wait
}

# T7: kill after the lifting checkpoint of 8 steps; restart: the checkpoint and the LU file are read
mkdir -p $SC/t7; C7=$(mc t7 0 4)
( run $C7 > $SC/t7/run1.txt ) &
killrun t7 'checkpoint after 8 steps'
st="LU file $(check test -s $SC/t7/work/abcd.out.lu), checkpoint $(check test -s $SC/t7/work/abcd.ckpt)"
k7=$(check bash -c "! grep -q 'CERTIFICATE' $SC/t7/run1.txt")
run $C7 > $SC/t7/run2.txt
H=$(sha256sum $SC/t7/cert.cert 2>/dev/null | cut -c1-64)
say "T7 kill after a lifting checkpoint (killed $k7, $st before the restart): LU read $(check grep -q 'LU read' $SC/t7/run2.txt), checkpoint read $(check grep -q 'checkpoint found' $SC/t7/run2.txt), certificate identical $(check test "$H" = "$H0"), work files removed $(check test ! -e $SC/t7/work/abcd.out.lu)"

# T8: kill right after the LU file is written, before any lifting checkpoint; restart: a fresh lifting on the read LU
mkdir -p $SC/t8; C8=$(mc t8 99999 1)
( run $C8 > $SC/t8/run1.txt ) &
killrun t8 'LU saved'
st="LU file $(check test -s $SC/t8/work/abcd.out.lu), no checkpoint $(check test ! -e $SC/t8/work/abcd.ckpt)"
k8=$(check bash -c "! grep -q 'CERTIFICATE' $SC/t8/run1.txt")
run $C8 > $SC/t8/run2.txt
H=$(sha256sum $SC/t8/cert.cert 2>/dev/null | cut -c1-64)
say "T8 kill after the LU file, before a checkpoint (killed $k8, $st): LU read $(check grep -q 'LU read' $SC/t8/run2.txt), certificate identical $(check test "$H" = "$H0")"

# T9: a damaged (truncated) LU file is ignored and the LU computed again
mkdir -p $SC/t9; C9=$(mc t9 0 4)
( run $C9 > $SC/t9/run1.txt ) &
killrun t9 'checkpoint after 8 steps'
truncate -s 5000000 $SC/t9/work/abcd.out.lu
k9=$(check bash -c "! grep -q 'CERTIFICATE' $SC/t9/run1.txt")
run $C9 > $SC/t9/run2.txt
H=$(sha256sum $SC/t9/cert.cert 2>/dev/null | cut -c1-64)
say "T9 truncated LU file (run 1 killed $k9): ignored $(check grep -q 'short or damaged' $SC/t9/run2.txt), LU computed $(check grep -q 'LU rank=' $SC/t9/run2.txt), certificate identical $(check test "$H" = "$H0")"

# T10: M122 lucert_auto.py --probe-only (stopped after chunk 4 of 8, resumed), then M122 lucert_auto.py (the
# certificate step with the reused probe logs), as LUCERT20C -> CERT20C and LUPROBE21C -> CERT21C
K="swarm/M124/lane/lucert_auto.py 0:1 15 $SC/t10 --raw $RAW --zero t2j1,t3j1 --threads 2 --batch 100"
ABCD_CHUNK=300 ABCD_STOP_AFTER=4 run $K --probe-only > $SC/t10_1.txt; r1=$?
ABCD_CHUNK=300 run $K --probe-only > $SC/t10_2.txt; r2=$?
run $K --reuse-probe > $SC/t10_3.txt; r3=$?
H=$(sha256sum $SC/t10/*.cert 2>/dev/null | cut -c1-64)
say "T10 probe-only (status $r1, $r2) then the certificate step (status $r3; probe reused $(check grep -q 'finished earlier' $SC/t10_3.txt), LU saved $(check grep -q 'LU saved' $SC/t10_3.txt)): certificate identical $(check test "$H" = "$H0"); $(grep -h '^CERTIFICATE OK' $SC/t10_3.txt | cut -c1-40)"
# T11: CERT21D's route: M120 lucert_auto.py --probe-only, then M122 lucert_auto.py --reuse-probe in that directory
run swarm/M120/lane/lucert_auto.py 0:1 15 $SC/t11 --raw $RAW --zero t2j1,t3j1 --threads 2 --probe-only > $SC/t11_1.txt; r1=$?
run swarm/M124/lane/lucert_auto.py 0:1 15 $SC/t11 --raw $RAW --zero t2j1,t3j1 --threads 2 --batch 100 --reuse-probe > $SC/t11_2.txt; r2=$?
H=$(sha256sum $SC/t11/*.cert 2>/dev/null | cut -c1-64)
say "T11 M120 --probe-only (status $r1) then M122 certificate step (status $r2; probe reused $(check grep -q 'finished earlier' $SC/t11_2.txt)): certificate identical $(check test "$H" = "$H0")"
grep -c FAIL "$RES" | sed 's/^/FAIL count: /' | tee -a "$RES"
