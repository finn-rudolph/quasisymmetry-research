#!/usr/bin/env bash
# Referee of M124: the CERT21D -> CERT21E switch, variants the lane's T15/T16 do not cover, on the line b = 0 with
# t2 = t3 = 0 (raw29.json), degree 15 (as the lane's tests; chunks of 150 rows).
#  S1  M122's certificate step killed before its LU file + a partial abcd.out.lu.tmp left behind (a kill inside
#      M122's lu_save): M124 --reuse-probe --lu-chunk must ignore it and give the chunked certificate.
#  S2  the race the When-rule guards against: M122's LU file complete (abcd.out.lu), no lifting checkpoint yet;
#      M124 --lu-chunk must not read it, must give its own (chunked) certificate, and remove abcd.out.lu at the end.
#  S3  the reverse mistake: CERT21E's lifting checkpoint, then CERT21D's command (M122's code) in the same directory:
#      must refuse (another row selection), no certificate.
#  S4  CERT21E's own restart after a lifting checkpoint and a complete chunked LU, with another ABCD_CHUNK in the
#      environment: the same certificate (the lane's T14, rerun).
# Run from the repository root: bash swarm/M124/review/switch_test.sh  (summary: swarm/M124/review/switch_test.txt)
set -u
cd "$(dirname "$0")/../../.." || exit 2
SC=swarm/M124/scratch/review_switch
rm -rf "$SC"; mkdir -p "$SC"
RES=swarm/M124/review/switch_test.txt
: > "$RES"
RAW=swarm/M120/lane/raw29.json
Z="--zero t2j1,t3j1"
run() { SW_MEM_GB=2 SW_TIMEOUT=900 swarm/sw run M124 "$@" 2>&1 | grep --line-buffered -v '^\[sw\]'; return "${PIPESTATUS[0]}"; }
say() { echo "$*" | tee -a "$RES"; }
check() { if "$@" >/dev/null 2>&1; then echo PASS; else echo FAIL; fi; }
killrun() {   # killrun DIR PATTERN FILE: wait for PATTERN in FILE, then SIGKILL the Python processes and dixon_abcd
    timeout 300 bash -c "until grep -q '$2' $3 2>/dev/null; do sleep 0.02; done"
    PIDS=$(pgrep -f "$SC/$1[/ ]"; pgrep -f "$SC/$1/work_cert_.*/dixon_abcd"; pgrep -f "$SC/$1/work/dixon_abcd")
    kill -9 $PIDS 2>/dev/null; wait
}
say "M124 referee: switch tests, $(date -Iseconds), commit $(git rev-parse --short HEAD)"
# the chunked certificate of an uninterrupted run (the lane's T12; sha256 f372949c..)
run swarm/M120/lane/lucert_auto.py 0:1 15 $SC/u --raw $RAW $Z --threads 3 --probe-only > $SC/u_a.txt
ABCD_CHUNK=150 run swarm/M124/lane/lucert_auto.py 0:1 15 $SC/u --raw $RAW $Z --threads 3 --batch 100 --reuse-probe --lu-chunk > $SC/u_b.txt; ru=$?
HU=$(sha256sum $SC/u/*.cert 2>/dev/null | cut -c1-64)
say "U  uninterrupted M124 --lu-chunk: status $ru, $(grep -h '^CERTIFICATE OK' $SC/u_b.txt | cut -c1-40), sha256 ${HU:0:16}.."

# S1
run swarm/M120/lane/lucert_auto.py 0:1 15 $SC/s1 --raw $RAW $Z --threads 3 --probe-only > $SC/s1_a.txt
( run swarm/M122/lane/lucert_auto.py 0:1 15 $SC/s1 --raw $RAW $Z --threads 3 --batch 100 --reuse-probe > $SC/s1_b.txt ) &
killrun s1 'abcd: .* rows' $SC/s1_b.txt
W=$(ls -d $SC/s1/work_cert_* | head -1)
head -c 3000000 /dev/urandom > $W/abcd.out.lu.tmp
st="no LU file $(check bash -c "! ls $W/abcd.out.lu"), no lifting checkpoint $(check bash -c "! ls $W/abcd.ckpt"), partial .lu.tmp planted $(check test -s $W/abcd.out.lu.tmp)"
ABCD_CHUNK=150 run swarm/M124/lane/lucert_auto.py 0:1 15 $SC/s1 --raw $RAW $Z --threads 3 --batch 100 --reuse-probe --lu-chunk > $SC/s1_c.txt; r1=$?
H=$(sha256sum $SC/s1/*.cert 2>/dev/null | cut -c1-64)
say "S1 kill before M122's LU file + partial .lu.tmp ($st): M124 status $r1, $(grep -h '^CERTIFICATE OK' $SC/s1_c.txt | cut -c1-30), = U $(check test "$H" = "$HU"), .lu.tmp never read $(check bash -c "! grep -q 'LU read from' $SC/s1_c.txt"), .lu.tmp still there (delete by hand) $(check test -e $W/abcd.out.lu.tmp)"

# S2
run swarm/M120/lane/lucert_auto.py 0:1 15 $SC/s2 --raw $RAW $Z --threads 3 --probe-only > $SC/s2_a.txt
( run swarm/M122/lane/lucert_auto.py 0:1 15 $SC/s2 --raw $RAW $Z --threads 3 --batch 1 --reuse-probe > $SC/s2_b.txt ) &
killrun s2 'LU saved' $SC/s2_b.txt
W=$(ls -d $SC/s2/work_cert_* | head -1)
st="M122's LU file there $(check test -s $W/abcd.out.lu), no lifting checkpoint $(check bash -c "! ls $W/abcd.ckpt")"
ABCD_CHUNK=150 run swarm/M124/lane/lucert_auto.py 0:1 15 $SC/s2 --raw $RAW $Z --threads 3 --batch 100 --reuse-probe --lu-chunk > $SC/s2_c.txt; r2=$?
H=$(sha256sum $SC/s2/*.cert 2>/dev/null | cut -c1-64)
say "S2 M122's LU file complete, no lifting checkpoint ($st): M124 status $r2, $(grep -h '^CERTIFICATE OK' $SC/s2_c.txt | cut -c1-30), = U $(check test "$H" = "$HU"), M122's LU file not read $(check bash -c "! grep -q 'LU read from' $SC/s2_c.txt"), removed at the end $(check bash -c "! ls $W/abcd.out.lu")"

# S3
cp $SC/u/cols_D15_p1.txt $SC/cols.txt
mkdir -p $SC/s3
M124C="swarm/M124/lane/maccert.py 0:1 15 k^2*s^11*r2 $SC/s3/cert.cert --raw $RAW $Z --prime 2147483647 --threads 3 --solver abcd --batch 4 --ckpt-every 0 --work $SC/s3/work --cols $SC/cols.txt --lu-chunk"
( ABCD_CHUNK=150 run $M124C > $SC/s3/run1.txt ) &
killrun s3 'checkpoint after 8 steps' $SC/s3/run1.txt
M122C="swarm/M122/lane/maccert.py 0:1 15 k^2*s^11*r2 $SC/s3/cert.cert --raw $RAW $Z --prime 2147483647 --threads 3 --solver abcd --batch 4 --ckpt-every 0 --work $SC/s3/work --cols $SC/cols.txt"
run $M122C > $SC/s3/run2.txt; r3=$?
say "S3 CERT21E's lifting checkpoint (written $(check grep -q 'checkpoint after 8 steps' $SC/s3/run1.txt)), then M122's code: status $r3, refused $(check grep -q 'another row selection' $SC/s3/run2.txt), no certificate $(check test ! -e $SC/s3/cert.cert), CERT21E's checkpoint kept $(check test -e $SC/s3/work/abcd.ckpt), chunked LU kept $(check test -e $SC/s3/work/luck/LU.commit)"
# S4: CERT21E itself continues from there (another ABCD_CHUNK in the environment)
ABCD_CHUNK=999 run $M124C > $SC/s3/run3.txt; r4=$?
python3 swarm/M120/lane/certcheck.py $SC/s3/cert.cert $RAW > $SC/s3/check.txt 2>&1
say "S4 then CERT21E's command again: status $r4, complete LU read $(check grep -q 'RESUME LU checkpoint' $SC/s3/run3.txt), no chunk recomputed $(check bash -c "! grep -q LUCHUNK $SC/s3/run3.txt"), lifting checkpoint read $(check grep -q 'checkpoint found' $SC/s3/run3.txt), certcheck $(check grep -q '^CERTIFICATE OK' $SC/s3/check.txt)"
grep -c FAIL "$RES" | sed 's/^/FAIL count: /' | tee -a "$RES"
