#!/usr/bin/env bash
# M124 (copy of M122's suite on M124's lane code): tests of the resumable probe (swarm/M124/lane) against M120's uninterrupted code (swarm/M120/lane), on the
# workstation (4 threads, under 3 GB). Run from the repository root:  bash swarm/M124/tests/run_tests.sh
# Each test prints PASS or FAIL; the summary goes to swarm/M124/tests/results.txt. Scratch: swarm/M124/scratch/tests.
set -u
cd "$(dirname "$0")/../../.." || exit 2
SC=swarm/M124/scratch/review_tests
rm -rf "$SC"; mkdir -p "$SC"
RES=swarm/M124/review/rerun_results.txt
: > "$RES"
RAW=swarm/M120/lane/raw29.json
Z5=t2j1,t3j1,t4j1,t5j1,t6j1
run() { SW_MEM_GB=3 SW_TIMEOUT=1500 swarm/sw run M124 "$@" 2>&1 | grep --line-buffered -v '^\[sw\]'; return "${PIPESTATUS[0]}"; }   # line-buffered: the kill tests wait for lines
say() { echo "$*" | tee -a "$RES"; }
check() { if "$@" >/dev/null 2>&1; then echo PASS; else echo FAIL; fi; }
strip() { sed 's/^\[[^]]*\] //'; }
say "M124 copy of M122's tests T1-T6 on M124's lane code, $(date -Iseconds), commit $(git rev-parse --short HEAD)"

# T1: universal ideal of raw29.json, degree 14, both parities: M120 (64-bit storage) vs M122 (6 chunks of 700 rows)
run swarm/M120/lane/luprobe.py univ 14 $SC/t1/ref_forms.txt --raw $RAW --threads 4 --work $SC/t1/wref --cols $SC/t1/ref_cols > $SC/t1_ref.txt
ABCD_CHUNK=700 run swarm/M124/lane/luprobe.py univ 14 $SC/t1/new_forms.txt --raw $RAW --threads 4 --work $SC/t1/wnew --cols $SC/t1/new_cols > $SC/t1_new.txt
r=$(check cmp $SC/t1/ref_forms.txt $SC/t1/new_forms.txt); r0=$(check cmp $SC/t1/ref_cols_p0.txt $SC/t1/new_cols_p0.txt); r1=$(check cmp $SC/t1/ref_cols_p1.txt $SC/t1/new_cols_p1.txt)
say "T1 univ D14 raw29, 64-bit reference vs chunked (700): forms $r, cols p0 $r0, cols p1 $r1; $(grep -h 'RESULT parity 0: [0-9]' $SC/t1_new.txt | strip | cut -c1-90)"

# T2: model t_{2..6,1} = 0, degree 17, both parities (K_D = 57 + 64 forms): M120 with ABCD_S32=1 vs M122 (chunk 8192)
ABCD_S32=1 run swarm/M120/lane/luprobe.py univ 17 $SC/t2/ref_forms.txt --raw $RAW --zero $Z5 --threads 4 --work $SC/t2/wref --cols $SC/t2/ref_cols > $SC/t2_ref.txt
run swarm/M124/lane/luprobe.py univ 17 $SC/t2/new_forms.txt --raw $RAW --zero $Z5 --threads 4 --work $SC/t2/wnew --cols $SC/t2/new_cols > $SC/t2_new.txt
r=$(check cmp $SC/t2/ref_forms.txt $SC/t2/new_forms.txt); r0=$(check cmp $SC/t2/ref_cols_p0.txt $SC/t2/new_cols_p0.txt); r1=$(check cmp $SC/t2/ref_cols_p1.txt $SC/t2/new_cols_p1.txt)
say "T2 model D17, 32-bit reference vs chunked (8192): forms ($(wc -l < $SC/t2/ref_forms.txt) lines) $r, cols p0 $r0, cols p1 $r1"
say "   probe times: reference $(grep -h 'PROBE rank' $SC/t2_ref.txt | sed 's/.*time //' | tr '\n' ' ')s; chunked $(grep -h 'PROBE rank' $SC/t2_new.txt | sed 's/.*time //' | tr '\n' ' ')s"

# T3: the same, parity 1, chunks of 2048 (8): stop after chunk 3; SIGKILL during chunk 6; junk appended to E.bin; resume
K3="swarm/M124/lane/luprobe.py univ 17 $SC/t3/forms.txt --raw $RAW --zero $Z5 --threads 4 --parity 1 --work $SC/t3/w --cols $SC/t3/cols"
ABCD_CHUNK=2048 ABCD_STOP_AFTER=3 run $K3 > $SC/t3_run1.txt
( ABCD_CHUNK=2048 run $K3 > $SC/t3_run2.txt ) &
timeout 600 bash -c "until grep -q 'CHUNK 5 of' $SC/t3_run2.txt 2>/dev/null; do sleep 0.3; done"
sleep 2
PID=$(pgrep -f "dixon_abcd $SC/t3/w/probe_p1.in"); kill -9 $PID; wait
head -c 1234567 /dev/urandom >> $SC/t3/w/ck_p1/E.bin
ABCD_CHUNK=2048 run $K3 > $SC/t3_run3.txt
r=$(check cmp <(tail -n 64 $SC/t2/ref_forms.txt) $SC/t3/forms.txt); r1=$(check cmp $SC/t2/ref_cols_p1.txt $SC/t3/cols_p1.txt)
say "T3 model D17 parity 1, kill/resume x2 + partial append: run 1 stopped $(check grep -q 'STOP after chunk 3' $SC/t3_run1.txt), run 2 resumed $(check grep -q RESUME $SC/t3_run2.txt) and killed $(check bash -c "! grep -q 'PROBE rank' $SC/t3_run2.txt"), run 3 resumed $(check grep -q RESUME $SC/t3_run3.txt) and cut the junk $(check bash -c "! grep -q 'not resumed' $SC/t3_run3.txt"); forms $r, cols $r1; $(grep -h 'RESUME' $SC/t3_run2.txt $SC/t3_run3.txt | sed 's/.*: chunk/chunk/' | tr '\n' ';')"
say "   checkpoint removed after the RESULT lines: $(check test ! -e $SC/t3/w/ck_p1)"

# T4: end to end, line b = 0, t2 = t3 = 0, degree 15: M120 lucert_auto vs M122 lucert_auto stopped after chunk 4 of 8
run swarm/M120/lane/lucert_auto.py 0:1 15 $SC/t4ref --raw $RAW --zero t2j1,t3j1 --threads 4 --batch 100 > $SC/t4_ref.txt
K4="swarm/M124/lane/lucert_auto.py 0:1 15 $SC/t4 --raw $RAW --zero t2j1,t3j1 --threads 4 --batch 100"
ABCD_CHUNK=300 ABCD_STOP_AFTER=4 run $K4 > $SC/t4_run1.txt; rc1=$?
ABCD_CHUNK=300 run $K4 > $SC/t4_run2.txt; rc2=$?
h1=$(sha256sum $SC/t4ref/*.cert | cut -c1-64); h2=$(sha256sum $SC/t4/*.cert | cut -c1-64)
say "T4 end to end (0:1, D15): run 1 status $rc1, run 2 status $rc2; certificate sha256 reference ${h1:0:16}.. resumed ${h2:0:16}..: $(check test "$h1" = "$h2"); $(grep -h '^CERTIFICATE OK' $SC/t4_run2.txt | cut -c1-60)"

# T5: CERT21B's route: M122 lucert_auto --probe-only (stopped, resumed), then M120 lucert_auto --reuse-probe in that directory
K5="swarm/M124/lane/lucert_auto.py 0:1 15 $SC/t5 --raw $RAW --zero t2j1,t3j1 --threads 4 --probe-only"
ABCD_CHUNK=300 ABCD_STOP_AFTER=4 run $K5 > $SC/t5_run1.txt; rc1=$?
ABCD_CHUNK=300 run $K5 > $SC/t5_run2.txt; rc2=$?
run swarm/M120/lane/lucert_auto.py 0:1 15 $SC/t5 --raw $RAW --zero t2j1,t3j1 --threads 4 --batch 100 --reuse-probe > $SC/t5_cert.txt; rc3=$?
h3=$(sha256sum $SC/t5/*.cert | cut -c1-64)
say "T5 M122 --probe-only (status $rc1, then $rc2) + M120 --reuse-probe (status $rc3, log reused: $(check grep -q 'is reused' $SC/t5_cert.txt)): certificate identical to T4's reference: $(check test "$h1" = "$h3")"

# T6: model D16 (K_D = 0 in both parities): M120 lucert_auto vs M122, SIGKILL in parity 0 after parity 1 finished
run swarm/M120/lane/lucert_auto.py univ 16 $SC/t6ref --raw $RAW --zero $Z5 --threads 4 > $SC/t6_ref.txt
K6="swarm/M124/lane/lucert_auto.py univ 16 $SC/t6 --raw $RAW --zero $Z5 --threads 4"
( ABCD_CHUNK=1024 run $K6 > $SC/t6_run1.txt ) &
timeout 600 bash -c "until grep -q 'CHUNK 3 of' $SC/t6/luprobe_D16_p0.log 2>/dev/null; do sleep 0.3; done"
PID=$(pgrep -f "dixon_abcd $SC/t6/work_probe_D16/probe_p0.in"); kill -9 $PID; wait
ABCD_CHUNK=1024 run $K6 > $SC/t6_run2.txt
k6=$(check bash -c "! grep -q 'RESULT parity 0: [0-9]' $SC/t6_run1.txt")
r0=$(check cmp $SC/t6ref/cols_D16_p0.txt $SC/t6/cols_D16_p0.txt); r1=$(check cmp $SC/t6ref/cols_D16_p1.txt $SC/t6/cols_D16_p1.txt)
rr=$(check diff <(grep -h 'RESULT parity [01]: [0-9m]' $SC/t6/luprobe_D16_p*.log | strip | sort) <(grep -h 'RESULT parity [01]: [0-9m]' $SC/t6ref/luprobe_D16_p*.log | strip | sort))
say "T6 model D16, kill in parity 0 (killed $k6): parity 1 reused $(check grep -q 'parity 1: finished earlier' $SC/t6_run2.txt), resumed $(check grep -q RESUME $SC/t6_run2.txt); cols p0 $r0, p1 $r1; RESULT lines $rr; last line: $(tail -1 $SC/t6_run2.txt | cut -c1-60)"
grep -c FAIL "$RES" | sed 's/^/FAIL count: /' | tee -a "$RES"
