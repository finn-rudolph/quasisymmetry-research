#!/bin/bash
# M120: stage-17 certificate on the line b = EXPR (a Singular expression in g, e.g. g/8, -g/2):
#   generation (exporter, M = 7), probe at degree 18 mod p (K_18 and the leading monomials), certificate, independent check.
# Usage: swarm/M120/lane/linechain.sh NAME EXPR [TARGET]     (output in swarm/M120/scratch/lane/line_NAME/)
cd "$(dirname "$0")/../../.." || exit 2
NAME=$1; EXPR=$2; TARGET=${3:-k^13*s^3*r2}
L=swarm/M120/scratch/lane/line_$NAME
mkdir -p $L
SW_TIMEOUT=900 SW_MEM_GB=4 swarm/sw run M120 swarm/M120/lane/sysgen7.py 7 b=$EXPR out=$L/raw_m7.json > $L/gen.log 2>&1 || exit 1
SW_TIMEOUT=3400 SW_MEM_GB=3 swarm/sw run M120 swarm/M120/lane/univ_probe.py 18 $L/forms18.txt --line 0:1 --raw $L/raw_m7.json --lm-out $L/lm18.txt --timeout 3300 --mem 2.8 > $L/probe18.log 2>&1 || exit 1
M=$(echo "$TARGET" | sed 's/\*r2$//')
grep "monomials mu" $L/probe18.log | grep -q -F "$M" || { echo "$M is not listed in K_18" >> $L/probe18.log; exit 1; }
SW_TIMEOUT=3400 SW_MEM_GB=6 swarm/sw run M120 swarm/M120/lane/maccert.py 0:1 18 "$TARGET" $L/cert.cert --raw $L/raw_m7.json --lm $L/lm18.txt --prime 2147483647 --threads 4 --solver abcd --batch 500 --work $L/work > $L/cert.log 2>&1 || exit 1
python3 swarm/M120/lane/certcheck.py $L/cert.cert $L/raw_m7.json > $L/check.log 2>&1
sha256sum $L/cert.cert $L/raw_m7.json >> $L/check.log
