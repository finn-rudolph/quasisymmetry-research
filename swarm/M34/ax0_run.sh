#!/usr/bin/env bash
# one slice of (AX0): usage ax0_run.sh <stage> <h> <s> <gM> <prime> <tests> [kill] [M] [timeout] [maxMB]
cd "$(dirname "$0")/../.."
L=$1; h=$2; s=$3; g=$4; p=$5; tests=$6; kill=${7:-}; M=${8:-1}; to=${9:-600}; mb=${10:-2000}
tag="ax0_L${L}_h${h//\//o}_s${s//\//o}_g${g//\//o}_M${M}_k${kill//,/}"
out=$(SW_MEM_GB=2 swarm/sw run M34 swarm/M34/ax0_point.py --stage $L --h=$h --s=$s --gM=$g --M $M --prime $p --tests $tests --kill "$kill" --tag $tag 2>&1)
echo "$out" | grep -E '^BUILT' | sed -E 's/"active".*"degrees"/"degrees"/' | cut -c1-260
if echo "$out" | grep -q '"constant_equation": true'; then echo "   -> a non-zero constant among the equations: UNIT without solver"; fi
for f in $(echo "$out" | grep '^TESTFILE' | awk '{print $3}' | grep '\.ms$'); do
  r=$(swarm/M34/msrun.sh $f $to $mb)
  echo "   L=$L h=$h s=$s gM=$g M=$M p=$p kill=[$kill] :: $r"
  rm -f $f $f.out
done
echo "$out" | grep '^TESTFILE.*constant' | sed 's/^/   /'
