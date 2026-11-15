#!/usr/bin/env bash
set -eu
MALLOC_ARENA_MAX=2 SW_TIMEOUT=1800 swarm/sw run X8 swarm/X8/amplitude_scan.py swarm/X8/runs/scan5_up_a0p21.pkl swarm/X8/runs/scan5_upper .25,.27,.29 --step .01 --gradient-limit 1e-8 > swarm/X8/runs/scan5_upper.txt 2>&1
