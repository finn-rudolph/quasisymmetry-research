#!/usr/bin/env bash
# M123: probe (and optionally solve, then check twice) one family with lane/affcert.py and lane/certcheck.py.
# usage (repository root): bash swarm/M123/lane/run_family.sh TAG D "PARAMS H G S EPS" [affcert options ...]
#   e.g. bash swarm/M123/lane/run_family.sh ray112 22 "e (-1) 2 (-1)/2 e" --weights 4,3,2,2,1,1 --solve
# Writes scratch/lane/cert/TAG_D<D>.{log,cert}; with --solve, runs certcheck.py on the certificate.
set -u
TAG=$1; D=$2; FAM=$3; shift 3
S=swarm/M123/scratch/lane/cert; mkdir -p $S
F=swarm/M123/scratch/brief/m119/full_residuals.txt
read -r PARAMS H G SS EPS <<< "$FAM"
SW_MEM_GB=${SW_MEM_GB:-4} SW_TIMEOUT=${SW_TIMEOUT:-3600} swarm/sw run M123 swarm/M123/lane/affcert.py $F "$PARAMS" "$H" "$G" "$SS" "$EPS" $D $S/${TAG}_D$D.cert --threads 8 "$@" 2>&1 | grep -v '^\[sw\]' > $S/${TAG}_D$D.log
grep -E "rows,|RESULT|EXACT|lifting: .*found" $S/${TAG}_D$D.log | sed 's/variables.*weights/weights/'
if [ -f $S/${TAG}_D$D.cert ]; then
  SW_MEM_GB=${SW_MEM_GB:-4} SW_TIMEOUT=3600 swarm/sw run M123 swarm/M123/lane/certcheck.py $S/${TAG}_D$D.cert $F 2>&1 | grep -v '^\[sw\]' | tee $S/${TAG}_D$D.check
  sha256sum $S/${TAG}_D$D.cert
fi
