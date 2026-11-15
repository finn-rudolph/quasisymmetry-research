#!/usr/bin/env bash
set -eu
MALLOC_ARENA_MAX=2 SW_TIMEOUT=1800 swarm/sw run X8 swarm/X8/audit_stationary.py swarm/X8/runs/term_lit_N5_nf13.pkl > swarm/X8/runs/audit_N5_nf13.txt 2>&1
MALLOC_ARENA_MAX=2 SW_TIMEOUT=3600 swarm/sw run X8 swarm/X8/vacuum_tower.py 5 17 swarm/X8/runs/term_lit_N5_nf17.pkl --input swarm/X8/runs/term_lit_N5_nf13.pkl --nfp 2 --amp .174495619564039 --terminal --iters 500 --seg 50 --solver trf > swarm/X8/runs/term_lit_N5_nf17.txt 2>&1
for nf in 5 7; do
MALLOC_ARENA_MAX=2 SW_TIMEOUT=1800 swarm/sw run X8 swarm/X8/vacuum_tower.py 5 "$nf" "swarm/X8/runs/term_lit_N5_nf${nf}.pkl" --input swarm/X8/runs/term_lit_N5_nf13.pkl --nfp 2 --amp .174495619564039 --terminal --iters 400 --seg 50 --solver trf > "swarm/X8/runs/term_lit_N5_nf${nf}.txt" 2>&1
done
MALLOC_ARENA_MAX=2 SW_TIMEOUT=1800 swarm/sw run X8 swarm/X8/vacuum_tower.py 4 17 swarm/X8/runs/term_N4_a025_nf17.pkl --input swarm/X8/runs/scan4_up_a0p25.pkl --nfp 2 --amp .25 --terminal --iters 300 --seg 50 --solver trf > swarm/X8/runs/term_N4_a025_nf17.txt 2>&1
MALLOC_ARENA_MAX=2 SW_TIMEOUT=3600 swarm/sw run X8 swarm/X8/amplitude_scan.py swarm/X8/runs/term_N4_a025_nf17.pkl swarm/X8/runs/scan4_upper .27,.30 --step .005 > swarm/X8/runs/scan4_upper.txt 2>&1
