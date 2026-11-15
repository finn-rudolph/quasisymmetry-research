#!/usr/bin/env bash
set -eu
MALLOC_ARENA_MAX=2 SW_TIMEOUT=900 swarm/sw run X8 swarm/X8/validate_saved.py swarm/X8/runs/term_lit_N3_nf17.pkl swarm/X8/runs/term_lit_N4_nf9.pkl > swarm/X8/runs/validate_controls.txt 2>&1
for nf in 5 7 13; do
MALLOC_ARENA_MAX=2 SW_TIMEOUT=1800 swarm/sw run X8 swarm/X8/vacuum_tower.py 4 "$nf" "swarm/X8/runs/term_lit_N4_nf${nf}.pkl" --input swarm/X8/runs/term_lit_N4_nf9.pkl --nfp 2 --amp .174495619564039 --terminal --iters 400 --seg 50 --solver trf > "swarm/X8/runs/term_lit_N4_nf${nf}.txt" 2>&1
done
