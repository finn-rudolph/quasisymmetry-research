#!/usr/bin/env bash
# M22: exact-Q certificates for B(9) on a list of zero-strain second jets (Singular lift over Q, verified with flint).
# usage: swarm/M22/cert_batch_b.sh <timeout_seconds> pars1 pars2 ...     (pars = a,h,k,r,t with t = -r)
cd "$(dirname "$0")/../.." || exit 1
T=$1; shift
for P in "$@"; do
  tag=$(echo "$P" | tr '/,-' 'osm')
  stem=swarm/M22/runs/certb_${tag}_L9
  SW_TIMEOUT=600 SW_MEM_GB=2 swarm/sw run M22 swarm/M22/slice_cert.py export 9 "$P" $stem 2>&1 | grep written | cut -c1-200
  s=$(date +%s)
  taskset -c 12-15 timeout "$T" Singular -q $stem.sing > $stem.out 2>&1; rc=$?
  e=$(( $(date +%s) - s ))
  if grep -q CHECK $stem.out; then
    SW_TIMEOUT=1500 SW_MEM_GB=2 swarm/sw run M22 swarm/M22/slice_cert.py verify 9 "$P" $stem 2>&1 | grep -E "target|CERTIFICATE" | cut -c1-200 | sed "s|^|$P (lift ${e}s): |"
  else
    echo "$P: Singular lift did not finish in ${T}s (rc $rc): no certificate"
  fi
  rm -f $stem.out
done
