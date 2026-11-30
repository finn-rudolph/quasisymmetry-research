#!/usr/bin/env bash
# M124: tests of the fixes (M122's REVIEW, Errors 1-3) and of the resumable LU (--lu-chunk), on the line b = 0 with
# t2 = t3 = 0 (raw29.json), degree 15, on the workstation (2 threads, under 2 GB).
# Run from the repository root:  bash swarm/M124/tests/run_tests_fix.sh   (summary: swarm/M124/tests/results_fix.txt)
set -u
cd "$(dirname "$0")/../../.." || exit 2
SC=swarm/M124/scratch/review_tests_fix
rm -rf "$SC"; mkdir -p "$SC"
RES=swarm/M124/review/rerun_results_fix.txt
: > "$RES"
RAW=swarm/M120/lane/raw29.json
Z="--zero t2j1,t3j1"
run() { SW_MEM_GB=2 SW_TIMEOUT=900 swarm/sw run M124 "$@" 2>&1 | grep --line-buffered -v '^\[sw\]'; return "${PIPESTATUS[0]}"; }
say() { echo "$*" | tee -a "$RES"; }
check() { if "$@" >/dev/null 2>&1; then echo PASS; else echo FAIL; fi; }
tsum() { find "$1" -type f ! -name '*.txt.run' -print0 | sort -z | xargs -0 sha256sum | sha256sum | cut -c1-16; }
say "M124 fix tests, $(date -Iseconds), commit $(git rev-parse --short HEAD)"

# Q1 (Errors 1, the referee's demo): line 0:1 into OUT, then line 1:1 into the same OUT: refused, nothing changed;
# line 1:1 into its own OUT gives M120's answer
run swarm/M124/lane/lucert_auto.py 0:1 15 $SC/q1 --raw $RAW $Z --threads 2 --probe-only > $SC/q1_a.txt; ra=$?
s0=$(tsum $SC/q1)
run swarm/M124/lane/lucert_auto.py 1:1 15 $SC/q1 --raw $RAW $Z --threads 2 --probe-only > $SC/q1_b.txt; rb=$?
s1=$(tsum $SC/q1)
run swarm/M124/lane/lucert_auto.py 1:1 15 $SC/q1 --raw $RAW --zero t3j1,t2j1 --threads 2 --probe-only --reuse-probe > $SC/q1_c.txt; rc=$?
run swarm/M124/lane/lucert_auto.py 1:1 15 $SC/q1own --raw $RAW $Z --threads 2 --probe-only > $SC/q1_d.txt; rd=$?
run swarm/M120/lane/lucert_auto.py 1:1 15 $SC/q1m120 --raw $RAW $Z --threads 2 --probe-only > $SC/q1_e.txt; re=$?
run swarm/M124/lane/lucert_auto.py 0:1 15 $SC/q1 --raw $RAW $Z --threads 2 --probe-only > $SC/q1_f.txt; rf=$?
say "Q1 another question in one OUT_DIR: line 0:1 (status $ra: $(grep -h 'target chosen' $SC/q1_a.txt | sed 's/.*target chosen: //')); line 1:1 there: status $rb, refused $(check grep -q 'holds a run of another question' $SC/q1_b.txt), files unchanged $(check test "$s0" = "$s1"); another --zero order with --reuse-probe: status $rc, refused $(check grep -q 'another question' $SC/q1_c.txt)"
say "   line 1:1 in its own OUT_DIR (status $rd) = M120 (status $re): $(check diff <(grep -h 'target chosen' $SC/q1_d.txt) <(grep -h 'target chosen' $SC/q1_e.txt)) ($(grep -h 'target chosen' $SC/q1_d.txt | cut -c1-90)); line 0:1 again in OUT: reused $(check grep -q 'finished earlier' $SC/q1_f.txt), same target $(check diff <(grep -h 'target chosen' $SC/q1_a.txt) <(grep -h 'target chosen' $SC/q1_f.txt))"

# Q2 (Errors 1, logs without key): M120's --probe-only, then M124 without --reuse-probe (refused), with it (reused),
# and another line with it (refused: the header line names another question)
run swarm/M120/lane/lucert_auto.py 0:1 15 $SC/q2 --raw $RAW $Z --threads 2 --probe-only > $SC/q2_a.txt; ra=$?
run swarm/M124/lane/lucert_auto.py 0:1 15 $SC/q2 --raw $RAW $Z --threads 2 --probe-only > $SC/q2_b.txt; rb=$?
run swarm/M124/lane/lucert_auto.py 0:1 15 $SC/q2 --raw $RAW $Z --threads 2 --probe-only --reuse-probe > $SC/q2_c.txt; rc=$?
run swarm/M124/lane/lucert_auto.py 1:1 15 $SC/q2 --raw $RAW $Z --threads 2 --probe-only --reuse-probe > $SC/q2_d.txt; rd=$?
run swarm/M124/lane/lucert_auto.py 0:1 15 $SC/q2 --raw $RAW --threads 2 --probe-only --reuse-probe > $SC/q2_e.txt; re=$?
say "Q2 M120's logs (status $ra): M124 without --reuse-probe: status $rb, refused $(check grep -q 'reused only with --reuse-probe' $SC/q2_b.txt); with it: status $rc, reused $(check grep -q 'finished earlier' $SC/q2_c.txt), same target $(check diff <(grep -h 'target chosen' $SC/q2_a.txt) <(grep -h 'target chosen' $SC/q2_c.txt)); line 1:1: status $rd, refused $(check grep -q 'another question' $SC/q2_d.txt); other --zero: status $re, refused $(check grep -q 'another question' $SC/q2_e.txt)"

# Q3 (Errors 2): the probe's messages: a stop (continues), a checkpoint of another input (status 4), a damaged one
P3="swarm/M124/lane/luprobe.py 0:1 15 $SC/q3/forms.txt --raw $RAW --threads 2 --parity 1 --work $SC/q3/w --cols $SC/q3/cols"
ABCD_CHUNK=300 ABCD_STOP_AFTER=2 run $P3 $Z > $SC/q3_a.txt; ra=$?
run swarm/M124/lane/luprobe.py 1:1 15 $SC/q3/forms.txt --raw $RAW --threads 2 --parity 1 --work $SC/q3/w --cols $SC/q3/cols $Z > $SC/q3_b.txt; rb=$?
cp -r $SC/q3/w/ck_p1 $SC/q3/ck_good
python3 -c "
import sys; f = open(sys.argv[1], 'r+b'); f.seek(5000); b = f.read(1); f.seek(5000); f.write(bytes([b[0] ^ 4])); f.close()" $SC/q3/w/ck_p1/E.bin
ABCD_CHUNK=300 run $P3 $Z > $SC/q3_c.txt; rc=$?
rm -rf $SC/q3/w/ck_p1; cp -r $SC/q3/ck_good $SC/q3/w/ck_p1
ABCD_CHUNK=300 run $P3 $Z > $SC/q3_d.txt; rd=$?
say "Q3 stop: status $ra, says it continues $(check grep -q 'the same command continues' $SC/q3_a.txt); another input: status $rb, says it fails again $(check grep -q 'cannot be used .* the same command fails again' $SC/q3_b.txt), not 'continues' $(check bash -c "! grep -q 'continues' $SC/q3_b.txt"); damaged E.bin: status $rc, refused $(check grep -q 'cannot be used' $SC/q3_c.txt); the good checkpoint again: resumed $(check grep -q RESUME $SC/q3_d.txt), status $rd, cols = Q2's $(check cmp $SC/q3/cols_p1.txt $SC/q2/cols_D15_p1.txt)"

# Q4 (Errors 3): a kill between the RESULT lines and the removal of the checkpoint (LUPROBE_KILL_AFTER_RESULT)
K4="swarm/M124/lane/lucert_auto.py 0:1 15 $SC/q4 --raw $RAW $Z --threads 2 --probe-only"
ABCD_CHUNK=300 LUPROBE_KILL_AFTER_RESULT=1 run $K4 > $SC/q4_a.txt; ra=$?
left=$(check test -s $SC/q4/work_probe_D15/ck_p1/E.bin)
run $K4 > $SC/q4_b.txt; rb=$?
say "Q4 killed after the RESULT lines (status $ra, E.bin left $left): rerun status $rb, reused $(check grep -q 'finished earlier' $SC/q4_b.txt), removed $(check grep -q 'left behind: removed' $SC/q4_b.txt) $(check test ! -e $SC/q4/work_probe_D15/ck_p1), same target as Q1 $(check diff <(grep -h 'target chosen' $SC/q1_a.txt) <(grep -h 'target chosen' $SC/q4_b.txt))"

# T12-T16: the resumable LU (maccert.py --lu-chunk), chunks of 150 rows, on the pivot columns of Q2 (M120's probe)
cp $SC/q2/cols_D15_p1.txt $SC/cols.txt
mc() {   # mc NAME CKPT_EVERY BATCH [more]: M124's maccert.py --lu-chunk
    echo "swarm/M124/lane/maccert.py 0:1 15 k^2*s^11*r2 $SC/$1/cert.cert --raw $RAW $Z --prime 2147483647 --threads 2 --solver abcd --batch $3 --ckpt-every $2 --work $SC/$1/work --cols $SC/cols.txt --lu-chunk"
}
killrun() {   # killrun NAME PATTERN [FILE]: wait for PATTERN, then SIGKILL the Python process and dixon_abcd
    f=${3:-$SC/$1/run1.txt}
    timeout 300 bash -c "until grep -q '$2' $f 2>/dev/null; do sleep 0.02; done"
    PIDS=$(pgrep -f "$SC/$1[/ ]"; pgrep -f "$SC/$1/work/dixon_abcd")
    kill -9 $PIDS 2>/dev/null; wait
}
ccheck() { python3 swarm/M120/lane/certcheck.py "$1" $RAW 2>&1 | grep -c '^CERTIFICATE OK'; }
mkdir -p $SC/t12; ABCD_CHUNK=150 run $(mc t12 3600 100) > $SC/t12/run1.txt; r12=$?
H1=$(sha256sum $SC/t12/cert.cert 2>/dev/null | cut -c1-64)
say "T12 --lu-chunk uninterrupted: status $r12, $(grep -h 'LU rank=' $SC/t12/run1.txt | sed 's/^\[[^]]*\] *//' | cut -c1-60), $(grep -c 'LUCHUNK' $SC/t12/run1.txt) chunks; certcheck OK $(check test "$(ccheck $SC/t12/cert.cert)" = 1); sha256 ${H1:0:16}..; work files removed $(check test ! -e $SC/t12/work/luck)"
mkdir -p $SC/t13; C13=$(mc t13 3600 100)
( ABCD_CHUNK=150 run $C13 > $SC/t13/run1.txt ) &
killrun t13 'LUCHUNK 3 of'
k13=$(check bash -c "! grep -q 'LU rank=' $SC/t13/run1.txt")
ABCD_CHUNK=999 run $C13 > $SC/t13/run2.txt
H=$(sha256sum $SC/t13/cert.cert 2>/dev/null | cut -c1-64)
say "T13 SIGKILL during the LU (after chunk 3; killed $k13): resumed $(check grep -q 'RESUME LU checkpoint' $SC/t13/run2.txt) ($(grep -h 'RESUME LU' $SC/t13/run2.txt | sed 's/.*: chunk/chunk/' | cut -c1-60)), certificate identical to T12 $(check test "$H" = "$H1")"
mkdir -p $SC/t14; C14=$(mc t14 0 4)
( ABCD_CHUNK=150 run $C14 > $SC/t14/run1.txt ) &
killrun t14 'checkpoint after 8 steps'
k14=$(check bash -c "! grep -q 'CERTIFICATE' $SC/t14/run1.txt")
run $C14 > $SC/t14/run2.txt
H=$(sha256sum $SC/t14/cert.cert 2>/dev/null | cut -c1-64)
say "T14 SIGKILL after a lifting checkpoint (killed $k14): complete LU read $(check grep -q 'RESUME LU checkpoint' $SC/t14/run2.txt), no chunk recomputed $(check bash -c "! grep -q LUCHUNK $SC/t14/run2.txt"), lifting checkpoint read $(check grep -q 'checkpoint found' $SC/t14/run2.txt), certificate identical to T12 $(check test "$H" = "$H1"), work files removed $(check test ! -e $SC/t14/work/luck)"
# T15: the switch of CERT21D at a restart during its LU: M120 --probe-only; M122's certificate step killed during its
# LU (no LU file, no lifting checkpoint); then M124's lucert_auto --reuse-probe --lu-chunk in that directory
run swarm/M120/lane/lucert_auto.py 0:1 15 $SC/t15 --raw $RAW $Z --threads 2 --probe-only > $SC/t15_a.txt
( run swarm/M122/lane/lucert_auto.py 0:1 15 $SC/t15 --raw $RAW $Z --threads 2 --batch 100 --reuse-probe > $SC/t15_b.txt ) &
killrun t15 'abcd: .* rows' $SC/t15_b.txt
st="M122 killed before the end of its LU $(check bash -c "! grep -q 'LU saved' $SC/t15_b.txt"), no LU file $(check bash -c "! ls $SC/t15/work_cert_*/abcd.out.lu"), no lifting checkpoint $(check bash -c "! ls $SC/t15/work_cert_*/abcd.ckpt")"
ABCD_CHUNK=150 run swarm/M124/lane/lucert_auto.py 0:1 15 $SC/t15 --raw $RAW $Z --threads 2 --batch 100 --reuse-probe --lu-chunk > $SC/t15_c.txt; r15=$?
H=$(sha256sum $SC/t15/*.cert 2>/dev/null | cut -c1-64)
say "T15 switch at a restart during the LU ($st): M124 --reuse-probe --lu-chunk status $r15, $(grep -h '^CERTIFICATE OK' $SC/t15_c.txt | cut -c1-30), certificate identical to T12 $(check test "$H" = "$H1")"
# T16: no switch after the lifting started: M122's certificate step killed after a lifting checkpoint; M124 --lu-chunk
# with chunks of 150 rows (another choice of rows than M120's) must refuse loudly, not continue. (With one chunk,
# h >= nrest, the chunked LU is M120's elimination: the same rows R, the same certificate.)
mkdir -p $SC/t16
M122C="swarm/M122/lane/maccert.py 0:1 15 k^2*s^11*r2 $SC/t16/cert.cert --raw $RAW $Z --prime 2147483647 --threads 2 --solver abcd --batch 4 --ckpt-every 0 --work $SC/t16/work --cols $SC/cols.txt"
( run $M122C > $SC/t16/run1.txt ) &
killrun t16 'checkpoint after 8 steps'
ABCD_CHUNK=150 run $(mc t16 0 4) > $SC/t16/run2.txt; r16=$?
if grep -q 'another row selection' $SC/t16/run2.txt; then o16="refused loudly (status $r16, no certificate $(check test ! -e $SC/t16/cert.cert))"; else o16="not refused: the chunked LU chose M120's rows (certcheck OK $(check test "$(ccheck $SC/t16/cert.cert)" = 1))"; fi
say "T16 M122 lifting checkpoint (written $(check grep -q 'checkpoint after 8 steps' $SC/t16/run1.txt)), then M124 --lu-chunk: $o16"
grep -c FAIL "$RES" | sed 's/^/FAIL count: /' | tee -a "$RES"
