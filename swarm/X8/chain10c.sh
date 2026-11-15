#!/usr/bin/env bash
set -eu
cp swarm/X8/runs/term_lit_N5_nf21.pkl swarm/X8/runs/term_lit_N5_nf21_exact.pkl
MALLOC_ARENA_MAX=2 SW_TIMEOUT=3600 swarm/sw run X8 swarm/X8/vacuum_tower.py 5 21 swarm/X8/runs/term_lit_N5_nf21.pkl --input swarm/X8/runs/term_lit_N5_nf21.pkl --nfp 2 --amp .174495619564039 --terminal --iters 300 --seg 150 --checkpoint-every 10 --solver trf > swarm/X8/runs/term_lit_N5_nf21_settle.txt 2>&1
bash swarm/X8/chain11.sh
