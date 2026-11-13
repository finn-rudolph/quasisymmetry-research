#!/usr/bin/env bash
# batch of pinch_deform runs; output appended to swarm/P1/pinch_deform.txt
cd "$(dirname "$0")/../.."
for args in "8 0.0 0.1 400" "8 0.0 0.2 400" "8 0.0 0.025 400" "10 0.0 0.05 300" "10 0.0 0.1 300" "10 0.0 0.2 300"; do
  SW_TIMEOUT=3000 swarm/sw run P1 swarm/P1/pinch_deform.py $args 2>&1 | grep -v "^\[sw\]" | tail -3 >> swarm/P1/pinch_deform.txt
done
