#!/usr/bin/env bash
set -eu
MALLOC_ARENA_MAX=2 SW_TIMEOUT=1800 swarm/sw run X8 swarm/X8/amplitude_scan.py swarm/X8/runs/scan4_down_last.pkl swarm/X8/runs/scan4_down_resume .10 --step .002 > swarm/X8/runs/scan4_down_resume.txt 2>&1
MALLOC_ARENA_MAX=2 SW_TIMEOUT=1800 swarm/sw run X8 swarm/X8/amplitude_scan.py swarm/X8/runs/term_lit_N4_nf13.pkl swarm/X8/runs/scan4_up .21,.25 --step .005 > swarm/X8/runs/scan4_up.txt 2>&1
MALLOC_ARENA_MAX=2 SW_TIMEOUT=900 swarm/sw run X8 swarm/X8/lift_terminal.py swarm/X8/runs/term_lit_N4_nf13.pkl swarm/X8/runs/lift_lit_N4_nf13.pkl > swarm/X8/runs/lift_lit_N4_nf13.txt 2>&1
MALLOC_ARENA_MAX=2 SW_TIMEOUT=3600 swarm/sw run X8 swarm/X8/vacuum_tower.py 5 9 swarm/X8/runs/term_lit_N5_nf9.pkl --input swarm/X8/runs/lift_lit_N4_nf13.pkl --nfp 2 --amp .174495619564039 --terminal --iters 700 --seg 50 --solver trf > swarm/X8/runs/term_lit_N5_nf9.txt 2>&1
MALLOC_ARENA_MAX=2 SW_TIMEOUT=3600 swarm/sw run X8 swarm/X8/vacuum_tower.py 5 13 swarm/X8/runs/term_lit_N5_nf13.pkl --input swarm/X8/runs/term_lit_N5_nf9.pkl --nfp 2 --amp .174495619564039 --terminal --iters 700 --seg 50 --solver trf > swarm/X8/runs/term_lit_N5_nf13.txt 2>&1
