#!/usr/bin/env bash
# M123: a batch of mod-p probes (lane/affcert.py, no solve) on the workstation, one after another.
# usage (repository root): bash swarm/M123/lane/probe_batch.sh TAG "PARAMS H G S EPS" "W1:D1 W2:D2 ..." [affcert options]
#   e.g. bash swarm/M123/lane/probe_batch.sh 1g1 "t 1 t 1 1" "4,3,2,2,1,1:24 8,6,4,4,2,1:46" --tvar t --tmax 16
# Output lines: the probe's RESULT lines, prefixed by the weights; full logs in scratch/lane/probes/.
set -u
TAG=$1; FAM=$2; SPECS=$3; shift 3
S=swarm/M123/scratch/lane/probes; mkdir -p $S
F=swarm/M123/scratch/brief/m119/full_residuals.txt
read -r PARAMS H G SS EPS <<< "$FAM"
for spec in $SPECS; do
  W=${spec%%:*}; D=${spec##*:}
  LOG=$S/${TAG}_w${W//,/}_D$D.log
  SW_MEM_GB=${SW_MEM_GB:-4} SW_TIMEOUT=${SW_TIMEOUT:-3000} swarm/sw run M123 swarm/M123/lane/affcert.py $F "$PARAMS" "$H" "$G" "$SS" "$EPS" $D $S/${TAG}_w${W//,/}_D$D.cert --weights $W --threads ${THREADS:-8} --s32 "$@" > $LOG 2>&1
  echo "== $TAG weights $W D $D (exit $?)"
  grep -E "rows,|probe:|RESULT" $LOG | sed 's/^.*variables.*weights/  weights/; s/^\[ *[0-9]* s\]/ /'
done
