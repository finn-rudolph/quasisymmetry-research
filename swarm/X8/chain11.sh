#!/usr/bin/env bash
set -eu
MALLOC_ARENA_MAX=2 SW_TIMEOUT=3600 swarm/sw run X8 swarm/X8/vacuum_tower.py 5 25 swarm/X8/runs/term_lit_N5_nf25.pkl --input swarm/X8/runs/term_lit_N5_nf21.pkl --nfp 2 --amp .174495619564039 --terminal --iters 100 --seg 100 --checkpoint-every 10 --solver trf > swarm/X8/runs/term_lit_N5_nf25.txt 2>&1
cp swarm/X8/runs/term_lit_N5_nf25.pkl swarm/X8/runs/term_lit_N5_nf25_trf.pkl
MALLOC_ARENA_MAX=2 SW_TIMEOUT=3600 swarm/sw run X8 swarm/X8/newton_refine.py swarm/X8/runs/term_lit_N5_nf25.pkl swarm/X8/runs/term_lit_N5_nf25.pkl --steps 30 > swarm/X8/runs/term_lit_N5_nf25_newton.txt 2>&1
MALLOC_ARENA_MAX=2 SW_TIMEOUT=1800 swarm/sw run X8 swarm/X8/audit_stationary.py swarm/X8/runs/term_N4_profile_nf17.pkl --free-amplitude > swarm/X8/runs/audit_N4_profile_nf17.txt 2>&1
MALLOC_ARENA_MAX=2 SW_TIMEOUT=1800 swarm/sw run X8 swarm/X8/amplitude_scan.py swarm/X8/runs/term_lit_N5_nf9.pkl swarm/X8/runs/scan5_down .14 --step .01 --gradient-limit 1e-8 > swarm/X8/runs/scan5_down.txt 2>&1
MALLOC_ARENA_MAX=2 SW_TIMEOUT=1800 swarm/sw run X8 swarm/X8/amplitude_scan.py swarm/X8/runs/term_lit_N5_nf9.pkl swarm/X8/runs/scan5_up .21 --step .01 --gradient-limit 1e-8 > swarm/X8/runs/scan5_up.txt 2>&1
MALLOC_ARENA_MAX=2 SW_TIMEOUT=1800 swarm/sw run X8 swarm/X8/vacuum_tower.py 4 21 swarm/X8/runs/term_N4_profile_nf21.pkl --input swarm/X8/runs/term_N4_profile_nf17.pkl --nfp 2 --terminal --iters 100 --seg 100 --checkpoint-every 10 --solver trf > swarm/X8/runs/term_N4_profile_nf21.txt 2>&1
