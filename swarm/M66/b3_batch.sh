#!/usr/bin/env bash
# Last updated 2026-11-22 01:54 by M66 (Claude Fable 5.2)
# M66 b3 batch: homotopy to the symmetric type from M36's real jets of Y' (sequential; about 1 min per jet).
# usage (repository root): bash swarm/M66/b3_batch.sh > swarm/M66/runs/b3_batch.txt
for spec in "s9_seed2 1" "s9_seed2 2" "s9_seed2 3" "s9_seed2 4" "s9_seed2 5" "s9_seed2 6" "s9_seed2 7" "s9_seed2 8" \
            "s9_seed2 9" "s9_seed2 10" "s9_seed2 11" "s9_seed2 12" "s9_seed2 13" "s9_seed2 14" "s9_seed2 15" \
            "s9_seed2 16" "base_a 1" "base_a 2" "base_a 3" "ell 0" "ell 1"; do
  set -- $spec
  SW_TIMEOUT=900 SW_MODEL="Claude Fable 5.2" swarm/sw run M66 swarm/M66/b3_homotopy.py swarm/M36/runs/$1.npz $2 0.8 1e-3 2>&1 \
    | grep "^start\|^end\|VERDICT\|exhausted"
done
