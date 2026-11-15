#!/usr/bin/env bash
set -eu
MALLOC_ARENA_MAX=2 SW_TIMEOUT=3600 swarm/sw run X8 swarm/X8/vacuum_tower.py 4 17 swarm/X8/runs/term_N4_free_nf17.pkl --input swarm/X8/runs/scan4_upper_a0p27.pkl --nfp 2 --terminal --iters 400 --seg 200 --checkpoint-every 10 --solver trf > swarm/X8/runs/term_N4_free_nf17.txt 2>&1
MALLOC_ARENA_MAX=2 SW_TIMEOUT=3600 swarm/sw run X8 swarm/X8/vacuum_tower.py 5 21 swarm/X8/runs/term_lit_N5_nf21.pkl --input swarm/X8/runs/term_lit_N5_nf17.pkl --nfp 2 --amp .174495619564039 --terminal --iters 400 --seg 200 --checkpoint-every 10 --solver trf > swarm/X8/runs/term_lit_N5_nf21.txt 2>&1
