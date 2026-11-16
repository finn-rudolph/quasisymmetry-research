#!/usr/bin/env bash
set -eu
# Run from the repository root. This replays saved certificates, no solver job.
for n in 3 4; do
  SW_MEM_GB=4 SW_TIMEOUT=60 swarm/sw run X34 swarm/X34/x30/source_audit.py "$n"
  SW_MEM_GB=4 SW_TIMEOUT=60 swarm/sw run X34 swarm/X34/x30/generic_verify.py "$n"
  for w in 0 1; do
    SW_MEM_GB=4 SW_TIMEOUT=60 swarm/sw run X34 swarm/X34/x30/boundary_source_audit.py "$n" "$w"
  done
done
SW_MEM_GB=4 SW_TIMEOUT=60 swarm/sw run X34 swarm/X34/x30/boundary_verify.py
