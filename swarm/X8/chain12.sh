#!/usr/bin/env bash
set -eu
MALLOC_ARENA_MAX=2 SW_TIMEOUT=1800 swarm/sw run X8 swarm/X8/audit_stationary.py swarm/X8/runs/term_N4_profile_nf21.pkl --free-amplitude > swarm/X8/runs/audit_N4_profile_nf21.txt 2>&1
MALLOC_ARENA_MAX=2 SW_TIMEOUT=1800 swarm/sw run X8 swarm/X8/audit_stationary.py swarm/X8/runs/term_lit_N5_nf21.pkl > swarm/X8/runs/audit_N5_nf21.txt 2>&1
MALLOC_ARENA_MAX=2 SW_TIMEOUT=1800 swarm/sw run X8 swarm/X8/audit_stationary.py swarm/X8/runs/term_lit_N5_nf25.pkl > swarm/X8/runs/audit_N5_nf25.txt 2>&1
MALLOC_ARENA_MAX=2 SW_TIMEOUT=1800 swarm/sw run X8 swarm/X8/verify_qs_completion.py > swarm/X8/runs/verify_qs_completion.txt 2>&1
MALLOC_ARENA_MAX=2 SW_TIMEOUT=1800 swarm/sw run X8 swarm/X8/verify_terminal.py > swarm/X8/runs/verify_terminal_final.txt 2>&1
MALLOC_ARENA_MAX=2 SW_TIMEOUT=1800 swarm/sw run X8 swarm/X8/validate_saved.py swarm/X8/runs/term_lit_N3_nf17.pkl swarm/X8/runs/term_lit_N4_nf17.pkl swarm/X8/runs/term_N4_profile_nf21.pkl swarm/X8/runs/term_lit_N5_nf21.pkl swarm/X8/runs/term_lit_N5_nf25.pkl > swarm/X8/runs/validate_final.txt 2>&1
swarm/sw run X8 swarm/X8/series_diagnostics.py swarm/X8/runs/term_lit_N5_nf5.pkl swarm/X8/runs/term_lit_N5_nf7.pkl swarm/X8/runs/term_lit_N5_nf9.pkl swarm/X8/runs/term_lit_N5_nf13.pkl swarm/X8/runs/term_lit_N5_nf17.pkl swarm/X8/runs/term_lit_N5_nf21.pkl swarm/X8/runs/term_lit_N5_nf25.pkl > swarm/X8/runs/regularity_final.jsonl
X8_PLOT=1 MPLCONFIGDIR=swarm/X8/runs/mplconfig swarm/sw run X8 swarm/X8/collect_results.py > swarm/X8/runs/summary_table.txt 2>&1
