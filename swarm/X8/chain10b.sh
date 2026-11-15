#!/usr/bin/env bash
set -eu
MALLOC_ARENA_MAX=2 SW_TIMEOUT=1800 swarm/sw run X8 swarm/X8/newton_refine.py swarm/X8/runs/term_lit_N5_nf13.pkl swarm/X8/runs/newton_control_nf13.pkl --steps 3 > swarm/X8/runs/newton_control_nf13.txt 2>&1
cp swarm/X8/runs/term_lit_N5_nf21.pkl swarm/X8/runs/term_lit_N5_nf21_trf.pkl
MALLOC_ARENA_MAX=2 SW_TIMEOUT=3600 swarm/sw run X8 swarm/X8/newton_refine.py swarm/X8/runs/term_lit_N5_nf21.pkl swarm/X8/runs/term_lit_N5_nf21.pkl --steps 30 > swarm/X8/runs/term_lit_N5_nf21_newton.txt 2>&1
