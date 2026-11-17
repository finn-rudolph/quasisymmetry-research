#!/usr/bin/env bash
# exact-Q certificate on one slice of (AX0): export (X29 exporter over Q), minimal generator subset mod p, Singular lift
# over Q, verification by python-flint.   usage: cert_run.sh <h> <s> <g1> <stem> [timeout=900]
cd "$(dirname "$0")/../.."
h=$1; s=$2; g=$3; stem=swarm/M34/runs/$4; to=${5:-900}
SW_MEM_GB=2 swarm/sw run M34 swarm/M34/ax0_cert.py export 9 $h $s $g $stem 2>&1 | grep written | cut -c1-200
SW_MEM_GB=2 swarm/sw run M34 swarm/M34/cert_subset.py $stem 2>&1 | grep generators
taskset -c 10-12 timeout $to Singular -q ${stem}_sub.sing > ${stem}_sub.out 2>&1
echo "lift output: $(wc -c < ${stem}_sub.out) bytes"
SW_TIMEOUT=1800 SW_MEM_GB=2 swarm/sw run M34 swarm/M34/ax0_cert.py verify 9 $h $s $g ${stem}_sub 2>&1 | grep -E "target|CERTIFICATE|using" | cut -c1-200
