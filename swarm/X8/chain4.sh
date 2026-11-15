#!/usr/bin/env bash
set -eu
MALLOC_ARENA_MAX=2 SW_TIMEOUT=1800 swarm/sw run X8 swarm/X8/vacuum_tower.py 3 17 swarm/X8/runs/term_lit_N3_nf17.pkl --input swarm/X8/runs/term_lit_N3_nf13.pkl --nfp 2 --amp .174495619564039 --terminal --iters 300 --seg 50 --solver trf > swarm/X8/runs/term_lit_N3_nf17.txt 2>&1
MALLOC_ARENA_MAX=2 SW_TIMEOUT=900 swarm/sw run X8 swarm/X8/verify_terminal.py > swarm/X8/runs/verify_terminal_transform.txt 2>&1
MALLOC_ARENA_MAX=2 SW_TIMEOUT=900 swarm/sw run X8 swarm/X8/lift_terminal.py swarm/X8/runs/term_lit_N3_nf17.pkl swarm/X8/runs/lift_lit_N3_nf17.pkl > swarm/X8/runs/lift_lit_N3_nf17.txt 2>&1
MALLOC_ARENA_MAX=2 SW_TIMEOUT=3600 swarm/sw run X8 swarm/X8/vacuum_tower.py 4 9 swarm/X8/runs/term_lit_N4_nf9.pkl --input swarm/X8/runs/lift_lit_N3_nf17.pkl --nfp 2 --amp .174495619564039 --terminal --iters 1000 --seg 100 --solver trf > swarm/X8/runs/term_lit_N4_nf9.txt 2>&1
