#!/usr/bin/env bash
# Stationary-affine conic at several valuations (referee, 5 Dec). Args per case: N M K order wP wz profile
cd "$(dirname "$0")/../../../.."
for spec in "$@"; do
  echo "### $spec"
  s=$(date +%s)
  SW_TIMEOUT=3000 SW_MEM_GB=3 swarm/sw run X84 swarm/X84/review/c2/own_conic.py $spec 2>&1
  echo "### exit $? time $(( $(date +%s) - s )) s"
done
