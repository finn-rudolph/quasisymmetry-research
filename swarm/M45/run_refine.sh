#!/usr/bin/env bash
# M45: refine the k = 2 exceptional torus with a finer discretisation and re-verify (about 10 min).
cd "$(dirname "$0")/../.." || exit 1
SW_TIMEOUT=3000 swarm/sw run M45 swarm/M45/hp.py root 0.0469740736700255406716671833929188806778689732 2 2 48 28 240 \
  > swarm/M45/runs/hp_root_k2_a_fine.txt 2>&1
SW_TIMEOUT=3000 swarm/sw run M45 swarm/M45/verify.py swarm/M45/runs/root_k2_c2_s0.04697.json 181 22 240 \
  > swarm/M45/runs/verify_k2_a_NF181.txt 2>&1
