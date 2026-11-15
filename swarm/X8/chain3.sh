#!/usr/bin/env bash
set -eu
MALLOC_ARENA_MAX=2 SW_TIMEOUT=1800 swarm/sw run X8 swarm/X8/vacuum_tower.py 3 5 swarm/X8/runs/term_lit_N3_nf5.pkl --input swarm/X8/runs/term_lit_N3_nf9.pkl --nfp 2 --amp .174495619564039 --terminal --iters 500 --seg 100 --solver trf > swarm/X8/runs/term_lit_N3_nf5.txt 2>&1
MALLOC_ARENA_MAX=2 SW_TIMEOUT=1800 swarm/sw run X8 swarm/X8/vacuum_tower.py 3 7 swarm/X8/runs/term_lit_N3_nf7.pkl --input swarm/X8/runs/term_lit_N3_nf9.pkl --nfp 2 --amp .174495619564039 --terminal --iters 500 --seg 100 --solver trf > swarm/X8/runs/term_lit_N3_nf7.txt 2>&1
MALLOC_ARENA_MAX=2 SW_TIMEOUT=3600 swarm/sw run X8 swarm/X8/vacuum_tower.py 3 13 swarm/X8/runs/term_lit_N3_nf13.pkl --input swarm/X8/runs/term_lit_N3_nf9.pkl --nfp 2 --amp .174495619564039 --terminal --iters 1200 --seg 100 --solver trf > swarm/X8/runs/term_lit_N3_nf13.txt 2>&1
