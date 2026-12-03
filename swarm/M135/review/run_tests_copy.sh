#!/usr/bin/env bash
# M135: tests of swarm/M135/lane (dixon_abcd.c with blocked sweeps, maccert.py with per-batch digits, overlapped batches
# and the incremental checkpoint).  The reference certificate is M120's uninterrupted lucert_auto.py on the line
# b = 0, t2 = t3 = 0, degree 15 (as M122's tests).  Run from the repository root:  bash swarm/M135/tests/run_tests.sh
# (summary: swarm/M135/tests/results.txt)
set -u
cd /home/d92/Code/mhd || exit 2
SC=/tmp/claude-1000/-home-d92-Code-mhd/a1661dc8-1eb4-4d1d-9838-e3210187bc62/scratchpad/tests
rm -rf "$SC"; mkdir -p "$SC"
RES=swarm/M135/review/rerun_tests.txt
: > "$RES"
RAW=swarm/M120/lane/raw29.json
run() { SW_MEM_GB=2 SW_TIMEOUT=900 swarm/sw run M135 "$@" 2>&1 | grep --line-buffered -v '^\[sw\]'; return "${PIPESTATUS[0]}"; }
say() { echo "$*" | tee -a "$RES"; }
check() { if "$@" >/dev/null 2>&1; then echo PASS; else echo FAIL; fi; }
say "M135 tests, $(date -Iseconds), commit $(git rev-parse --short HEAD) (+ working tree)"

run swarm/M120/lane/lucert_auto.py 0:1 15 $SC/ref --raw $RAW --zero t2j1,t3j1 --threads 2 --batch 100 > $SC/ref.txt
H0=$(sha256sum $SC/ref/*.cert | cut -c1-64)
say "reference (M120 lucert_auto.py, uninterrupted): $(grep -h '^CERTIFICATE OK' $SC/ref.txt | cut -c1-70)..; sha256 ${H0:0:16}.."
cp $SC/ref/cols_D15_p1.txt $SC/cols.txt

mc() {   # mc DIR NAME CKPT_EVERY BATCH: maccert.py of lane DIR (M122 or M135) on the reference's pivot columns
    echo "swarm/$1/lane/maccert.py 0:1 15 k^2*s^11*r2 $SC/$2/cert.cert --raw $RAW --zero t2j1,t3j1 --prime 2147483647 --threads 3 --solver abcd --batch $4 --ckpt-every $3 --work $SC/$2/work --cols $SC/cols.txt"
}
killrun() {   # killrun NAME PATTERN: wait for PATTERN in NAME's first log, then SIGKILL maccert.py and the C program
    timeout 120 bash -c "until grep -q '$2' $SC/$1/run1.txt 2>/dev/null; do sleep 0.02; done"
    PIDS=$(pgrep -f "maccert.py 0:1 15 k\^2\*s\^11\*r2 $SC/$1/cert.cert"; pgrep -f "$SC/$1/work/dixon_abcd")
    kill -9 $PIDS 2>/dev/null; wait
}

# S1: M135 maccert.py from scratch, block sizes 1, 7, 64, 512 (default): the certificate is the reference's
for B in 1 7 64 512; do
    mkdir -p $SC/s1_$B
    ABCD_KEEP_INPUT=1 ABCD_SWEEP_B=$B run $(mc M135 s1_$B 99999 50) > $SC/s1_$B/run.txt; rc=$?
    H=$(sha256sum $SC/s1_$B/cert.cert 2>/dev/null | cut -c1-64)
    say "S1 block $B: status $rc, blocked sweeps used $(check grep -q "sweeps blocked, block $B," $SC/s1_$B/run.txt), certificate identical $(check test "$H" = "$H0"), LU file kept $(check test -s $SC/s1_$B/work/abcd.out.lu), batch files removed $(check bash -c "! ls $SC/s1_$B/work/abcd.ckpt* 2>/dev/null | grep -q .")"
done

# S2: the digits themselves: M122's program, M135's program with M122's sweeps (ABCD_OLDSWEEP=1) and M135's blocked
# sweeps (block 7 and 512) on the same input, 60 steps in one batch, from the start and from a saved residual
say "S2 $(SW_MEM_GB=2 swarm/sw run M135 swarm/M135/tests/digits.py $SC/s1_7/work/abcd.in $SC/s2 3 2>&1 | grep -v '^\[sw\]' | tail -1)"

# S3: CERT21D's route: M122's maccert.py killed after its checkpoint of 8 steps, then M135's maccert.py in the same work
# directory (reads M122's checkpoint and LU file, continues, writes its own checkpoint format)
mkdir -p $SC/s3; C3=$(mc M122 s3 0 4)
( run $C3 > $SC/s3/run1.txt ) &
killrun s3 'checkpoint after 8 steps'
run $(mc M135 s3 0 4) > $SC/s3/run2.txt; rc=$?
H=$(sha256sum $SC/s3/cert.cert 2>/dev/null | cut -c1-64)
say "S3 M122 killed after its checkpoint, continued by M135 (status $rc): LU read $(check grep -q 'LU read' $SC/s3/run2.txt), M122 checkpoint read $(check grep -Eq 'checkpoint \(M122 format\) found: [0-9]+ lifting' $SC/s3/run2.txt) ($(grep -o 'found: [0-9]* lifting' $SC/s3/run2.txt)), certificate identical $(check test "$H" = "$H0")"

# S4: M135 killed (hard, by its test hook) right after its checkpoint at 12 steps (M135 format), restarted by M135
mkdir -p $SC/s4; C4=$(mc M135 s4 0 4)
ABCD_TEST_DIE_AFTER_CKPT=12 run $C4 > $SC/s4/run1.txt
nb=$(ls $SC/s4/work/abcd.ckpt.b* 2>/dev/null | wc -l)
run $C4 > $SC/s4/run2.txt; rc=$?
H=$(sha256sum $SC/s4/cert.cert 2>/dev/null | cut -c1-64)
say "S4 M135 killed after its checkpoint at 12 steps ($nb batch files), restarted (status $rc): resumed at 12 $(check grep -q 'checkpoint (M135 format, 3 batch files) found: 12 lifting' $SC/s4/run2.txt), certificate identical $(check test "$H" = "$H0")"

# S5: M122 killed after a checkpoint -> M135 killed after its checkpoint at 60 steps -> M135 to the end
mkdir -p $SC/s5; C5=$(mc M122 s5 0 4)
( run $C5 > $SC/s5/run0.txt ) &
timeout 120 bash -c "until grep -q 'checkpoint after 8 steps' $SC/s5/run0.txt 2>/dev/null; do sleep 0.02; done"
PIDS=$(pgrep -f "maccert.py 0:1 15 k\^2\*s\^11\*r2 $SC/s5/cert.cert"; pgrep -f "$SC/s5/work/dixon_abcd"); kill -9 $PIDS 2>/dev/null; wait
s0=$(grep -o 'found: [0-9]* lifting' $SC/s5/run0.txt; grep -o 'checkpoint after [0-9]*' $SC/s5/run0.txt | tail -1)
ABCD_TEST_DIE_AFTER_CKPT=60 run $(mc M135 s5 0 4) > $SC/s5/run1.txt
run $(mc M135 s5 0 4) > $SC/s5/run2.txt; rc=$?
H=$(sha256sum $SC/s5/cert.cert 2>/dev/null | cut -c1-64)
say "S5 M122 ($s0) -> kill -> M135 (read M122's $(check grep -q 'M122 format' $SC/s5/run1.txt)) -> kill at 60 -> M135 (status $rc): resumed at 60 $(check grep -q 'found: 60 lifting' $SC/s5/run2.txt), certificate identical $(check test "$H" = "$H0")"

# S6: ABCD_LUFILE: the program reads the LU from another path (S1's LU file), the work directory has none
mkdir -p $SC/s6
ABCD_LUFILE=$SC/s1_512/work/abcd.out.lu run $(mc M135 s6 99999 50) > $SC/s6/run.txt; rc=$?
H=$(sha256sum $SC/s6/cert.cert 2>/dev/null | cut -c1-64)
say "S6 LU from ABCD_LUFILE (status $rc): read $(check grep -q "LU read from $SC/s1_512" $SC/s6/run.txt), certificate identical $(check test "$H" = "$H0")"
grep -c FAIL "$RES" | sed 's/^/FAIL count: /' | tee -a "$RES"
