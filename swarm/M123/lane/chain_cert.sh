#!/usr/bin/env bash
# M123: an exact certificate in several one-hour swarm/sw runs (the workstation's limit): the first run probes, builds
# the system and lifts until its time budget; each later run resumes the lifting (lane/affcert.py --resume: the LU is
# recomputed, the digits go to a new file) until the reconstruction succeeds; then certcheck.py.
# usage (repository root): bash swarm/M123/lane/chain_cert.sh TAG D "PARAMS H G S EPS" [affcert options ...]
#   e.g. bash swarm/M123/lane/chain_cert.sh 1m2s 46 "t 1 (-2) t 1" --weights 8,6,4,4,2,1 --tvar t --tmax 24 \
#        --guard-target t --divide-guards t
# Each run: SW_TIMEOUT=3600; the lifting stops at a 2700 s budget (status 4: resume) or when the sample reconstructs
# (status 5); then one --finish run does the reconstruction, the exact check and the certificate. Output: scratch/lane/cert/TAG_D<D>.{chain.log,cert,check}.
set -u
TAG=$1; D=$2; FAM=$3; shift 3
S=swarm/M123/scratch/lane/cert; mkdir -p $S
F=swarm/M123/scratch/brief/m119/full_residuals.txt
read -r PARAMS H G SS EPS <<< "$FAM"
LOG=$S/${TAG}_D$D.chain.log
OUT=$S/${TAG}_D$D.cert
RESUME=""
[ -f $OUT.work/state.json ] && RESUME=1                     # an earlier chain left a state: resume from it
for run in 1 2 3 4 5 6 7; do
  extra="--budget 2700 --stop-at-sample"
  [ $run -gt 1 ] || [ -n "$RESUME" ] && extra="--resume --budget 2700 --stop-at-sample"
  [ -n "${FINISH:-}" ] && extra="--finish"
  echo "== run $run ($extra) $(date +%H:%M)" >> $LOG
  SW_MEM_GB=${SW_MEM_GB:-5} SW_TIMEOUT=3600 swarm/sw run M123 swarm/M123/lane/affcert.py $F "$PARAMS" "$H" "$G" "$SS" "$EPS" $D $OUT \
      --threads 8 --solve --s32 --lean --batch 400 $extra "$@" >> $LOG 2>&1
  rc=$?
  echo "== run $run exit $rc $(date +%H:%M)" >> $LOG
  if [ $rc -eq 0 ] && [ -f $OUT ]; then
    SW_MEM_GB=${SW_MEM_GB:-5} SW_TIMEOUT=3600 swarm/sw run M123 swarm/M123/lane/certcheck.py $OUT $F 2>&1 | grep -v '^\[sw\]' > $S/${TAG}_D$D.check
    cat $S/${TAG}_D$D.check >> $LOG
    sha256sum $OUT >> $LOG
    exit 0
  fi
  if [ $rc -eq 5 ]; then FINISH=1; continue; fi
  [ $rc -eq 4 ] || exit 3
done
exit 3
